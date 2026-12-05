def main():
    numeros = [1, 2, 3, 4, 5]
    menor, maior, media = calcular_estatisticas(numeros)
    print(f"Menor: {menor}, maior {maior}, media {media}")

    media2 = media_livre(10, 20, 30, 4, 15)
    print(f"A media eh {media2}")

    criar_ficha(
        "Grok",
        idade=22,                 # int
        altura=1.70,              # float
        estudando=True,           # bool
        linguagens=["C", "C++"]   # list
    )

def calcular_estatisticas(numeros):
    return min(numeros), max(numeros), sum(numeros) / len(numeros)

def media_livre(*args):
    if len(args) == 0:
        return 0
    else:
        return sum(args) / len(args)

def criar_ficha(nome, **kwargs):
    print(f"--- Ficha de {nome} ---")
    for chave, valor in kwargs.items():
        print(f"{chave}: {valor}")

# Sempre por ultimo pois python é executado de cima para baixo
if __name__ == "__main__":
    main()
