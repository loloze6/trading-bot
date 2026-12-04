"""One-off (runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md): the components file of the working branch's head with
LowerWickComponent taken from loop20261203b_r01_run (the combined class: r01's class reads both runs' settings).

  VENV_PYTHON runs/night_merge_r01_lowerwick/combined_class.py OUT_FILE      (from the repository root)
"""
import subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "orchestration" / "night_merge" / "helper"))
import night_merge as nm  # noqa: E402

CLS = "LowerWickComponent"


def combined(ours, theirs):
    """ours with its LowerWickComponent block replaced by theirs'."""
    return ours.replace(dict(nm.units(ours))[CLS], dict(nm.units(theirs))[CLS])


if __name__ == "__main__":
    show = lambda ref: subprocess.run(["git", "show", f"{ref}:{nm.COMPONENTS}"], capture_output=True, text=True,
                                      check=True).stdout
    Path(sys.argv[1]).write_text(combined(show("HEAD"), show("origin/loop20261203b_r01_run")))
