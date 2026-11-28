"""The holdout must be fixed, about 20%, and never include a stress-test player."""

import pandas as pd

from hof import holdout

PINNED_COUNT = 43  # of atp ids 100001-100200
PINNED_FIRST = 0.07985141037717863


def test_assignment_never_changes():
    # Pinned values: if these fail, the holdout changed. That should never happen
    # (see docs/decisions/0001-holdout-set.md); don't update them, find out why.
    ids = [100001 + i for i in range(200)]
    df = pd.DataFrame({"tour": "atp", "player_id": ids})
    assert int(holdout.mark(df).sum()) == PINNED_COUNT
    assert holdout._uniform("atp", 100001) == PINNED_FIRST


def test_about_twenty_percent():
    df = pd.DataFrame({"tour": "wta", "player_id": range(200000, 220000)})
    share = holdout.mark(df).mean()
    assert abs(share - holdout.FRACTION) < 0.01  # 20,000 draws: sd is about 0.003


def test_stress_tests_are_never_held_out():
    st = holdout.stress_tests()
    assert len(st) == 16
    assert not holdout.mark(st).any()
    pairs = zip(st["tour"], st["player_id"], strict=True)
    assert not any(holdout.is_holdout(t, p) for t, p in pairs)


def test_same_id_on_two_tours_is_assigned_independently():
    # ATP and WTA reuse player ids, so the tour is part of the key.
    df = pd.DataFrame({"tour": ["atp"] * 1000 + ["wta"] * 1000, "player_id": list(range(1000)) * 2})
    m = holdout.mark(df)
    assert (m.iloc[:1000].to_numpy() != m.iloc[1000:].to_numpy()).any()


def test_is_holdout_agrees_with_mark():
    df = pd.DataFrame({"tour": "atp", "player_id": range(100000, 100300)})
    assert holdout.mark(df).tolist() == [holdout.is_holdout("atp", p) for p in df["player_id"]]
