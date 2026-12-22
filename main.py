import os
import sys


def solve(data: bytes) -> str:
    total = 0
    for token in data.split():
        value = int(token)
        if value % 2 == 0:
            total += value * value
    return str(total) + "\n"


def main() -> None:
    # make.fun grader: read the single /input/<id>.in, write /output/<id>.out.
    if os.path.isdir("/input"):
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
        if names:
            name = sorted(names)[0]
            with open(os.path.join("/input", name), "rb") as f:
                answer = solve(f.read())
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
                f.write(answer)
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
