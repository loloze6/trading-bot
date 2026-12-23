"""A live record's rows, kept small in memory (live_preparation/06_live.md, the memory repair of 2026-12-23).

The bot's tracker (execution/portfolio_info.py, PortfolioStateTracker) keeps one dict per decided bar for the whole
session: about 1.9 KB each, 13 MB a day for v28's 864 records. Only the last row is read by a decision's bookkeeping; the
others only when record.csv is written. Here the older rows are kept packed (pickle + zlib, blocks of BLOCK rows), and given
back exactly as they were: record.csv is the same file, byte for byte.

The balances are kept as the record holds them, by reference (every row shows them as they are when the file is written:
portfolio_proof.p1_replay), so they are never packed.
Why this cannot leak: it stores rows already decided; nothing the bot decides reads it.
"""
import pickle
import zlib

BLOCK = 100                                               # rows packed at once; the last rows stay as they are
BY_REFERENCE = ("balances", "postRebalance_balances")


class CompactStates:
    """What the tracker needs of its list: append, len, [-1] read and replaced, iteration in order."""

    def __init__(self):
        self._packed, self._refs, self._last = [], [], []

    def append(self, state):
        if len(self._last) > BLOCK:                       # never the newest row: a stop may replace it
            block, self._last = self._last[:BLOCK], self._last[BLOCK:]
            self._refs.append([tuple(s.get(k) for k in BY_REFERENCE) for s in block])
            rows = [{k: (None if k in BY_REFERENCE else v) for k, v in s.items()} for s in block]
            self._packed.append(zlib.compress(pickle.dumps(rows, protocol=pickle.HIGHEST_PROTOCOL), 1))
        self._last.append(state)

    def __len__(self):
        return BLOCK * len(self._packed) + len(self._last)

    def __getitem__(self, i):
        if i != -1:
            raise IndexError("only the last row is read by itself")
        return self._last[-1]

    def __setitem__(self, i, state):
        if i != -1:
            raise IndexError("only the last row is replaced")
        self._last[-1] = state

    def __iter__(self):
        for packed, refs in zip(self._packed, self._refs):
            for s, kept in zip(pickle.loads(zlib.decompress(packed)), refs):
                s.update((k, v) for k, v in zip(BY_REFERENCE, kept) if k in s)
                yield s
        yield from self._last
