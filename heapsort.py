#!/usr/bin/env python3
import argparse

def _siftdown(a, start, end):
    # move node at 'start' down to restore heap in a[:end]
    root = start
    while True:
        child = 2*root + 1
        if child >= end: break
        if child + 1 < end and a[child] < a[child+1]:
            child += 1
        if a[root] < a[child]:
            a[root], a[child] = a[child], a[root]
            root = child
        else:
            break

def heapsort(a):
    n = len(a)
    # build heap
    for i in range((n//2)-1, -1, -1):
        _siftdown(a, i, n)
    # sort
    for end in range(n-1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _siftdown(a, 0, end)
    return a

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("nums", nargs="*", type=int)
    ns = ap.parse_args().nums or [4, 10, 3, 5, 1]
    print(heapsort(ns))
