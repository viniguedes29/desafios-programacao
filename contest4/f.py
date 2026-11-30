
def main():
    m, n = map(int, input().split())
    #Soma de abel
    total = 0
    for i in range(1, m):
        total -= i**n
    total = total/m**n + m

    print(total)

if __name__ == "__main__":
    main()