import sys

n = int(sys.stdin.readline())
nums = list(map(int, sys.stdin.readline().split()))
ops = list(map(int, sys.stdin.readline().split()))

max_val = -10**9
min_val = 10**9

def recur(num_idx, val):
    global ops, max_val, min_val

    if num_idx == n - 1:
        max_val = max(max_val, val)
        min_val = min(min_val, val)
        return

    if ops[0] >= 1:
        ops[0] -= 1
        recur(num_idx + 1, val + nums[num_idx + 1])
        ops[0] += 1

    if ops[1] >= 1:
        ops[1] -= 1
        recur(num_idx + 1, val - nums[num_idx + 1])
        ops[1] += 1

    if ops[2] >= 1:
        ops[2] -= 1
        recur(num_idx + 1, val * nums[num_idx + 1])
        ops[2] += 1

    if ops[3] >= 1:
        ops[3] -= 1
        recur(num_idx + 1, int(val / nums[num_idx + 1]))
        ops[3] += 1

recur(0, nums[0])
print(max_val)
print(min_val)