#!/usr/bin/env python3
"""15 Puzzle Blitz solver: weighted A* (Manhattan + linear conflict).
Input: file path as argv[1] (or stdin): N then N lines of N ints, 0 = blank.
Output: blank moves as U/D/L/R, no spaces.
"""
import sys, heapq

def solve(n, start):
    goal = tuple(list(range(1, n * n)) + [0])
    if start == goal: return ''
    gr = [0] * (n * n); gc = [0] * (n * n)
    for i in range(1, n * n):
        gr[i] = (i - 1) // n; gc[i] = (i - 1) % n
    def h(state):
        s = 0
        for i, v in enumerate(state):
            if v:
                s += abs(i // n - gr[v]) + abs(i % n - gc[v])
        # linear conflicts, rows and columns
        for r in range(n):
            tiles = [state[r * n + c] for c in range(n) if state[r * n + c] and gr[state[r * n + c]] == r]
            for a in range(len(tiles)):
                for b in range(a + 1, len(tiles)):
                    if gc[tiles[a]] > gc[tiles[b]]: s += 2
        for c in range(n):
            tiles = [state[r * n + c] for r in range(n) if state[r * n + c] and gc[state[r * n + c]] == c]
            for a in range(len(tiles)):
                for b in range(a + 1, len(tiles)):
                    if gr[tiles[a]] > gr[tiles[b]]: s += 2
        return s
    weight = 3
    open_heap = [(weight * h(start), 0, start, '')]
    best = {start: 0}
    while open_heap:
        f, g, state, path = heapq.heappop(open_heap)
        if state == goal: return path
        if g > best.get(state, 1 << 60): continue
        z = state.index(0); r, c = divmod(z, n)
        for dr, dc, mv in ((-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                nz = nr * n + nc
                lst = list(state); lst[z], lst[nz] = lst[nz], lst[z]
                ns = tuple(lst); ng = g + 1
                if ng < best.get(ns, 1 << 60):
                    best[ns] = ng
                    heapq.heappush(open_heap, (ng + weight * h(ns), ng, ns, path + mv))
    return ''

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as fh: data = fh.read()
    else:
        data = sys.stdin.read()
    nums = [int(x) for x in data.split()]
    if not nums: return
    n = nums[0]; board = tuple(nums[1:1 + n * n])
    sys.stdout.write(solve(n, board) + '\n')

if __name__ == '__main__':
    main()
