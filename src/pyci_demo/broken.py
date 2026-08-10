import os
import sys


def untyped(x):
    return x.no_such_method()


def wrong_return(n: int) -> str:
    return n
