def ler_arquivo(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        for linha in f:
            print(linha.strip())


def main():
    nome_arquivo = input("Digite o nome do arquivo (ex: dados.txt): ").strip()
    if not nome_arquivo:
        nome_arquivo = "dados.txt"

    try:
        print(f"\nLendo '{nome_arquivo}':")
        ler_arquivo(nome_arquivo)
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado. Criando com conteúdo inicial...")

        with open(nome_arquivo, "w", encoding="utf-8") as f:
            f.write("Linha 1: Aprendendo Python\n")
            f.write("Linha 2: Manipulação de arquivos com 'with'\n")
            f.write("Linha 3: Tratamento de erros com try/except\n")

        print(f"\nConteúdo de '{nome_arquivo}':")
        ler_arquivo(nome_arquivo)


if __name__ == "__main__":
    main()
