"""The holdout: players locked away until the final evaluation.

See docs/decisions/0001-holdout-set.md for why and how. In short: about 20% of
players are held out at random, so the finished method can be tested on players
nobody looked at while building it. The choice is made by a hash of each
player's id, not by a person, so

- nobody can pick (even unconsciously) which players are held out,
- it never changes: the same player always lands on the same side,
- it works for any population the team defines later, and players added to the
  data later are assigned automatically.

The pre-specified stress-test players (data/stress_tests.csv) are never held
out: we look at them on purpose while designing.

Never change SALT or FRACTION to get a "nicer" holdout. Re-rolling until the
split looks good would defeat the purpose (it is a forking path).
"""

import hashlib

import pandas as pd

from hof.data import ROOT

SALT = "tennis-hof holdout v1, 2026-11-28"
FRACTION = 0.20
STRESS_TESTS = ROOT / "data" / "stress_tests.csv"


def _uniform(tour: str, player_id: int) -> float:
    """A number in [0, 1) that looks random but is fixed for each player."""
    digest = hashlib.sha256(f"{SALT}|{tour}|{player_id}".encode()).hexdigest()
    return int(digest[:16], 16) / 16**16


def stress_tests() -> pd.DataFrame:
    return pd.read_csv(STRESS_TESTS, encoding="utf-8")


def is_holdout(tour: str, player_id: int) -> bool:
    """True if this player is locked away until the final evaluation."""
    st = stress_tests()
    if ((st["tour"] == tour) & (st["player_id"] == int(player_id))).any():
        return False
    return _uniform(tour, int(player_id)) < FRACTION


def mark(df: pd.DataFrame, tour: str = "tour", player_id: str = "player_id") -> pd.Series:
    """A True/False Series: which rows of `df` belong to holdout players.

    Compute player-level features on all matches, then drop holdout players
    from the output: `features[~holdout.mark(features)]`. A match against a
    held-out player stays in the opponent's record (decision 0003). To tell
    which side of a match is held out, pass `player_id="winner_id"` or
    `player_id="loser_id"`.
    """
    st = stress_tests()
    stress = set(zip(st["tour"], st["player_id"], strict=True))
    return pd.Series(
        [
            (t, int(p)) not in stress and _uniform(t, int(p)) < FRACTION
            for t, p in zip(df[tour], df[player_id], strict=True)
        ],
        index=df.index,
        dtype=bool,
    )
