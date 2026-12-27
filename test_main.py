"""Check the excuse fits the gate and stays a single line."""

from main import LINE


def test_line() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert 90 <= len(LINE) <= 150, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    assert LINE.startswith("Sorry I'm late")
    print(f"ok {len(LINE)} chars")


if __name__ == "__main__":
    test_line()
