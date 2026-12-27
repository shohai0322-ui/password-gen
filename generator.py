
import argparse
import secrets
import string


def generate_password(
    length: int = 12,
    use_upper: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    if length < 4:
        raise ValueError("Length must be at least 4 characters.")

    lower = string.ascii_lowercase
    pools = [lower]

    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append("!@#$%^&*()-_=+")

    alphabet = "".join(pools)

    password_chars = [secrets.choice(pool) for pool in pools]
    password_chars.extend(secrets.choice(alphabet) for _ in range(length - len(pools)))

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a secure random password.")
    parser.add_argument("-l", "--length", type=int, help="Password length (default: 12)")
    parser.add_argument("-c", "--count", type=int, default=1, help="How many passwords to generate")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude symbols")
    args = parser.parse_args()

    length = args.length
    if length is None:
        raw = input("Password length [12]: ").strip()
        length = int(raw) if raw else 12

    for _ in range(args.count):
        print(
            generate_password(
                length=length,
                use_upper=not args.no_upper,
                use_digits=not args.no_digits,
                use_symbols=not args.no_symbols,
            )
        )


if __name__ == "__main__":
    main()

