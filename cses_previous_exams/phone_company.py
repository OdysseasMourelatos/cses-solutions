# Problem: E. Phone Company (SEERC 2025)
# Idea: Maximum n is 2k + 1. Place students in a circle; each picks the next k clockwise.
# Complexity: O(k^2) time and space.

import sys

k = int(sys.stdin.readline())
n = 2 * k + 1

out = [str(n)]
for i in range(1, n + 1):
    epiloges = []
    for j in range(1, k + 1):
        epomenos = i + j
        if epomenos > n:
            epomenos -= n
        epiloges.append(str(epomenos))
    out.append(" ".join(epiloges))

sys.stdout.write("\n".join(out) + "\n")