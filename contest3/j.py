import sys

def main():
    nums = sys.stdin.read().split()
    out = []
    for i in range(0, len(nums) - 1, 2):
        out.append(str(int(nums[i]) * int(nums[i + 1])))
    print("\n".join(out))

if __name__ == "__main__":
    main()

