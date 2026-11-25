def main():
    n = int(input())
    a = list(map(int, input().split()))
    m = int(input())
    q = list(map(int, input().split()))

    limits = [0]
    acumulado = 0
    for i in range(n):
        acumulado += a[i]
        limits.append(acumulado)

    #print(limits)

    for i in q:
        print(primeiro_maior(limits, i))


def primeiro_maior(lista, x):
    #Usando busca binária pra achar o primeiro maior
    esquerda = 0
    direita = len(lista) - 1
    resultado = None

    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        
        if lista[meio] >= x:
            resultado = meio
            direita = meio - 1
        else:
            esquerda = meio + 1

    return resultado


if __name__ == "__main__":
    main()