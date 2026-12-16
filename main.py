# -*- coding: utf-8 -*-
"""Exact 0/1 Knapsack - Meet in the middle, fast."""
import sys, bisect

def solve_one(N, W, items):
    n1 = N // 2
    n2 = N - n1

    # 枚举前半段所有子集
    left = [(0, 0)]
    for i in range(n1):
        w, v = items[i]
        left += [(lw + w, lv + v) for lw, lv in left]

    # 枚举后半段所有子集
    right = [(0, 0)]
    for i in range(n1, N):
        w, v = items[i]
        right += [(rw + w, rv + v) for rw, rv in right]

    # 按重量排序 right，去掉 dominated（w 更大但 v 更小）
    right.sort()
    opt_v = []
    best = 0
    for w, v in right:
        if v > best:
            opt_v.append((w, v))
            best = v
    ws = [x[0] for x in opt_v]
    vs = [x[1] for x in opt_v]

    # 对每个 left，二分找 right 最佳匹配
    ans = 0
    for lw, lv in left:
        if lw > W:
            continue
        rem = W - lw
        j = bisect.bisect_right(ws, rem) - 1
        if j >= 0:
            s = lv + vs[j]
            if s > ans:
                ans = s
    return ans

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for _ in range(T):
        N = int(data[idx]); W = int(data[idx+1]); idx += 2
        items = []
        for _ in range(N):
            w = int(data[idx]); v = int(data[idx+1]); idx += 2
            items.append((w, v))
        out.append(str(solve_one(N, W, items)))
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
