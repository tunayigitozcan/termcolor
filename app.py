"""Exercise the editable termcolor installation with and without ANSI output."""
from termcolor import colored
from termcolor.status import status_badge


def main() -> None:
    for status, color in (("ready", "green"), ("pending", "yellow"), ("error", "red")):
        expected = f"[{status.upper()}]"
        plain = status_badge(f" {status} ", no_color=True)
        styled = status_badge(status, force_color=True)
        assert plain == expected
        assert "\033[" in styled
        assert styled == colored(expected, color, attrs=["bold"], force_color=True)
        print(f"{plain}  plain OK | {color} + bold OK")

    try:
        status_badge("unknown")
    except ValueError:
        print("Unknown status rejected: OK")
    else:
        raise AssertionError("Unexpected status accepted")

    assert colored("original", "green", no_color=True) == "original"
    print("Original colored() behavior: OK")


if __name__ == "__main__":
    main()
