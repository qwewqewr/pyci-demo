import sys

from pyci_demo import classify


def main() -> int:
    for arg in sys.argv[1:]:
        print(classify(int(arg)))
    return 0
