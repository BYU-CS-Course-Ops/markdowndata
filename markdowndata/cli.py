import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(prog="markdowndata")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("skilldir", help="print the installed skills directory")

    args = parser.parse_args()
    if args.command == "skilldir":
        print(Path(__file__).resolve().parent / "skills")


if __name__ == "__main__":
    main()
