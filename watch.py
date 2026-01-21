import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    match = re.search(r"embed\/([a-zA-Z0-9_-]{11})",s)

    if match:
        return "https://youtu.be/" + match.group(1)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
