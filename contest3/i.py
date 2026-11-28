import sys

def main():
    fib = [0, 1]
    for i in range(2, 5001):
        fib.append(fib[-1] + fib[-2])

    for linha in sys.stdin:
        linha = linha.strip()
        if not linha:
            continue
        n = int(linha)
        print(f"The Fibonacci number for {n} is {fib[n]}")

if __name__ == "__main__":
    main()