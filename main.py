import re
import sys


def main() -> None:
    data = sys.stdin.read()
    total = 0
    for token in re.findall(r"-?\d+", data):
        value = int(token)
        if value % 2 == 0:
            total += value * value
    sys.stdout.write(str(total))


if __name__ == "__main__":
    main()
