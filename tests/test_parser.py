import pytest

from src.parser import parse_set


# ---------- cardio: success ----------

@pytest.mark.parametrize("text, expected", [
    ("T20m", {"duration_sec": 1200}),
    ("T90s", {"duration_sec": 90}),
    ("T20m D2km", {"duration_sec": 1200, "distance_km": 2.0}),
    ("T20m D2.5KM", {"duration_sec": 1200, "distance_km": 2.5}),
    ("T15m LV6", {"duration_sec": 900, "level": 6.0}),
    ("T15m lv4.5", {"duration_sec": 900, "level": 4.5}),
    ("T15m LV0", {"duration_sec": 900, "level": 0.0}),
    ("T20m D2.5km LV4", {"duration_sec": 1200, "distance_km": 2.5, "level": 4.0}),
    ("LV4 D2.5km T20m", {"duration_sec": 1200, "distance_km": 2.5, "level": 4.0}),
    ("  T5m    LV4  ", {"duration_sec": 300, "level": 4.0}),
])
def test_cardio_valid(text, expected):
    assert parse_set(text, "cardio") == expected


# ---------- cardio: failure ----------

@pytest.mark.parametrize("text", [
    "",              # empty
    "   ",           # only spaces
    "D2.5km",        # no duration
    "LV4",           # no duration
    "20m",           # missing T
    "T20",           # missing unit
    "T20z",          # bad unit
    "T2.5m",         # decimal duration
    "T-5m",          # negative duration
    "T 20m",         # space after T
    "T20m D2.km",    # incomplete decimal
    "T20m D2",       # missing km
    "T20m LV",       # missing level
    "T20m X5",       # unknown token
    "T20m T30m",     # repeated duration
    "T20m D1km D2km",  # repeated distance
    "T20m LV1 LV2",  # repeated level
])
def test_cardio_invalid(text):
    with pytest.raises(ValueError):
        parse_set(text, "cardio")


# ---------- bodyweight: success ----------

@pytest.mark.parametrize("text, expected", [
    ("x20", {"reps": 20}),
    ("X6", {"reps": 6}),
    ("x0", {"reps": 0}),  # failed attempt
    ("+5 x6", {"load_kg": 5.0, "reps": 6}),
    ("+2.5 x8", {"load_kg": 2.5, "reps": 8}),
    ("-20 x8", {"load_kg": -20.0, "reps": 8}),
    ("-7.5 x10", {"load_kg": -7.5, "reps": 10}),
    ("x6 +5", {"load_kg": 5.0, "reps": 6}),
    ("  +5    x6  ", {"load_kg": 5.0, "reps": 6}),
])
def test_bodyweight_valid(text, expected):
    assert parse_set(text, "bodyweight") == expected


# ---------- bodyweight: failure ----------

@pytest.mark.parametrize("text", [
    "",            # empty
    "+5",          # no reps
    "20",          # missing x
    "5 x6",        # load without sign
    "x",           # missing number
    "x6.5",        # decimal reps
    "x-6",         # negative reps
    "+ 5 x6",      # space after sign
    "+5kg x6",     # unit not allowed
    "+0 x6",       # zero load is redundant
    "-0 x6",       # zero load is redundant
    "x6 x8",       # repeated reps
    "+5 -10 x6",   # two loads
    "T45s",        # time not supported
    "x6abc",       # trailing junk
])
def test_bodyweight_invalid(text):
    with pytest.raises(ValueError):
        parse_set(text, "bodyweight")


# ---------- dispatcher ----------

def test_unknown_exercise_type():
    with pytest.raises(ValueError):
        parse_set("x6", "swimming")