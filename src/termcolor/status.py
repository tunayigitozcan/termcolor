"""Short status labels for terminal output and plain-text logs."""
from __future__ import annotations

from termcolor import colored


def status_badge(
    status: str, *, no_color: bool | None = None, force_color: bool | None = None
) -> str:
    """Format a ready, pending or error label using termcolor's colour policy."""
    label = status.strip().upper()
    if label == "READY":
        color = "green"
    elif label == "PENDING":
        color = "yellow"
    elif label == "ERROR":
        color = "red"
    else:
        raise ValueError("Expected ready, pending or error")

    return colored(
        f"[{label}]", color, attrs=["bold"], no_color=no_color, force_color=force_color
    )
