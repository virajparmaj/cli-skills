"""Check solid sRGB foreground/background pairs against the design kit thresholds."""

import argparse
import re


def luminance(value: str) -> float:
    if not re.fullmatch(r"#?(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", value):
        raise argparse.ArgumentTypeError(f"Expected RGB or RRGGBB, got {value!r}")
    value = value.lstrip("#")
    if len(value) == 3:
        value = "".join(char * 2 for char in value)
    channels = [byte / 255 for byte in bytes.fromhex(value)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return sum(weight * c for weight, c in zip((0.2126, 0.7152, 0.0722), linear))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("colors", nargs="+", metavar="HEX", help="RGB or RRGGBB in pairs")
    colors = parser.parse_args().colors
    if len(colors) % 2:
        parser.error("Provide foreground and background for every pair.")
    for fg, bg in zip(colors[::2], colors[1::2]):
        try:
            low, high = sorted((luminance(fg), luminance(bg)))
        except argparse.ArgumentTypeError as exc:
            parser.error(str(exc))
        ratio = (high + 0.05) / (low + 0.05)
        checks = [f"{limit}:1 {'pass' if ratio >= limit else 'fail'}" for limit in (4.5, 3)]
        print(f"{fg} on {bg}  {ratio:.4f}:1  {', '.join(checks)}")


if __name__ == "__main__":
    main()
