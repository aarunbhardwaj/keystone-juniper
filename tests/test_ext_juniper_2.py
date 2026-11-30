from handoff.ext_juniper_2 import normalize_summary


def test_ext_juniper_2_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift ended"
