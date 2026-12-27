import argparse
import secrets
import string


    lower = string.ascii_lowercase
def build_alphabet(no_upper: bool, no_digits: bool, no_symbols: bool) -> str:
    alphabet = string.ascii_lowercase
    if not no_upper:
        alphabet += string.ascii_uppercase
    if not no_digits:
        alphabet += string.digits
    if not no_symbols:
        alphabet += "!@#$%^&*()-_=+"
    return alphabet


def generate_password(length: int, alphabet: str) -> str:
    return "".join(secrets.choice(alphabet) for _ in range(length))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="password-gen",
        description="Generate a secure random password.",
    )
    parser.add_argument(
        "-l", "--length", type=int, default=None, help="Password length (default: 12)"
    )
    parser.add_argument(
        "-c", "--count", type=int, default=1, help="How many passwords to generate"
    )
    parser.add_argument(
        "--no-upper", action="store_true", help="Exclude uppercase letters"
    )
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument(
        "--no-symbols", action="store_true", help="Exclude symbols"
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.length is None:
        raw = input("Password length [12]: ").strip()
        length = int(raw) if raw else 12
    else:
        length = args.length

    if length < 1:
        raise SystemExit("Length must be at least 1.")
    if args.count < 1:
        raise SystemExit("Count must be at least 1.")

    alphabet = build_alphabet(args.no_upper, args.no_digits, args.no_symbols)
    if not alphabet:
        raise SystemExit("Character set is empty.")

    for _ in range(args.count):
        print(generate_password(length, alphabet))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


