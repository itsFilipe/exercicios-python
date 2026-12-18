from controle import ControleGastos, Gasto, Categorias

def main():
    controle_gastos = ControleGastos()

    print("====================================")
    print("Bem vindo ao seu controle de gastos")
    print("====================================")
    
    while True:
        print("Escolha uma opcao: ")
        print("1 - Visualizar")
        print("2 - Registrar")
        print("3 - Editar")
        print("4 - Remover")
        print("0 - Sair")
        opcao = input()

        if opcao == "1":
            print(controle_gastos)
        elif opcao == "2":
            print("Digite as informacoes")
            descricao = input("Descricao: ")
            valor = float(input("Valor: "))

            print("Escolha uma categoria: ")
            for categoria in Categorias:
                print(f"{categoria.value} - {categoria.name}")
            categoria = input()
            print(f"Categoria selecionada: {categoria}")

            controle_gastos.adicionar_gasto(categoria, descricao, valor)
            print("Gasto registrado com sucesso!")
        elif opcao == "3":
            print("Funcao de editar ainda nao implementada.")
        elif opcao == "4":
            print("Funcao de remover ainda nao implementada.")   
        elif opcao == "0":
            print("Saindo do programa...")
            break       
        else:
            print("Opcao invalida.")

    print("Obrigado por usar o controle de gastos!")

if __name__ == "__main__":
    main()