
def main():
    bill = 0
    while True:
        bill += 1
        n, f =  map(int,input().split())
        if n == 0 and f == 0:
            break

        total = 0
        for _ in range(n):
            v = int(input())
            total += v

        print(f"Bill #{bill} costs {total}: each friend should pay {total//f}\n")


if __name__ == "__main__":
    main()