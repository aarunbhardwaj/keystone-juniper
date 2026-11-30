from handoff.ext_juniper_1 import normalize_summary


def test_ext_juniper_1_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift ended"
