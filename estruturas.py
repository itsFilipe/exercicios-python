def main()
    # Criando uma lista
    lista_nomes = ['Filipe', 'Filipe', 'Scott', 'Hannah']

    print(f"Quantidade {len(lista_nomes)} | Nomes:")
    for name in lista_nomes:
        print(f"{name}")

    # Criando um set
    nomes_unicos = set(lista_nomes)
    print(nomes_unicos)

    # Criando um dict
    notas = {}

    for nome in nomes_unicos:
        notas[nome] = float(input(f"Digite a nota de {nome}: "))

    for nome, nota in notas.items():
        print(f"{nome} -> {nota:.1f}")

    # Criando uma tuple com a maior nota
    melhor = ("", -1.0)

    for nome, nota in notas.items():
        if nota > melhor[1]:
            melhor = (nome, nota)

    # Unpacking da tupla
    melhor_nome, maior_nota = melhor
    print(f"Maior nota: {melhor_nome} com {maior_nota:.1f}")

if __name__ == "__main__":
    main()