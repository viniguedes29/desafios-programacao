def main():
    n  = int(input())

    if n%2 == 1:
        print(n//2)
    elif n%4 == 0:
        print(n//2 - 1)
    else:
        print((n-2)//2 - 1)

if __name__ == "__main__":
    main()