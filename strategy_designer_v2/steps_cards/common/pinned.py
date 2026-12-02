"""The pinned environment (pinned_environment.md): a helper's code runs only on an interpreter whose packages are at the
versions trading-bot/requirements.txt pins. Called first in every helper's `if __name__ == "__main__":` block.

  pinned.ensure()

On the pinned environment it returns. Elsewhere, when the command gives `--python X` (the venv every orchestrator is
given), it starts the same command again under X (os.execv: same process id, same arguments), so every step it starts
with sys.executable runs on X too; with no --python, or when X is not the pinned environment either, it refuses (exit
code 1) and names the packages that differ. One rule for every helper; nothing is written before the check.
"""
import os, re, shutil, sys
from importlib import metadata
from pathlib import Path

REQUIREMENTS = Path(__file__).resolve().parents[3] / "trading-bot" / "requirements.txt"
PIN = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*==\s*([^\s;#]+)")


def pins(path=None):
    """{package: version} for every `name==version` line of the requirements file (the pinned environment)."""
    return {m.group(1): m.group(2) for m in map(PIN.match, Path(path or REQUIREMENTS).read_text().splitlines()) if m}


def differences(pinned):
    """The packages of this interpreter that are not at their pinned version: ["pandas 3.0.5 (pinned 2.3.3)", ...]."""
    out = []
    for name, version in pinned.items():
        try:
            have = metadata.version(name)
        except metadata.PackageNotFoundError:
            have = "not installed"
        if have != version:
            out.append(f"{name} {have} (pinned {version})")
    return out


def given_python(argv):
    """The interpreter the command gives with --python (or --python=X), else None."""
    for i, a in enumerate(argv):
        if a == "--python" and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith("--python="):
            return a.split("=", 1)[1]
    return None


def ensure(argv=None, requirements=None):
    """Return on the pinned environment; else start this command again under --python, or refuse (exit 1)."""
    argv = sys.argv if argv is None else argv
    diff = differences(pins(requirements))
    if not diff:
        return
    py = given_python(argv[1:])
    target = (shutil.which(py) or py) if py else None
    here = os.path.abspath(sys.executable)
    if target and os.path.abspath(target) != here:
        sys.stdout.flush(); sys.stderr.flush()
        try:
            os.execv(target, [target] + list(argv))
        except OSError as e:
            sys.exit(f"pinned environment: cannot start {target} ({e}); {Path(argv[0]).name} not run")
    sys.exit(f"pinned environment (common/pinned_environment.md): {Path(argv[0]).name} not run under {here}: "
             f"{'; '.join(diff)}. Start it with the pinned venv's python"
             + (" (--python names an interpreter that is not the pinned environment either)" if target else
                ", or give --python VENV_PYTHON where the helper takes one") + ".")
