from controle import ControleGastos, Gasto, Categorias

def main():
    controle_gastos = ControleGastos()

    print("====================================")
    print("Bem vindo ao seu controle de gastos")
    print("====================================")
    
    while True:
        menu()
        opcao = input()

        if opcao == "1":
            menu_visualizacao()
            opcao_visualizacao = input()
            visualizar_por_opcao(opcao_visualizacao, controle_gastos)
        elif opcao == "2":
            print("Digite as informacoes")
            descricao = input("Descricao: ")
            valor = float(input("Valor: "))

            Categorias.listar()
            escolha = int(input("Digite o número da categoria: "))
            categoria_selecionada = Categorias.selecionar(escolha)

            print(f"Categoria selecionada: {categoria_selecionada}")

            controle_gastos.adicionar_gasto(categoria_selecionada, descricao, valor)
            print("Gasto registrado com sucesso!")
        elif opcao == "3":
            print(controle_gastos)
            indice = int(input("Digite o código do gasto que deseja editar: "))

            print("=========================================================")
            print("Editando gasto. Deixe em branco e aperte Enter para manter o valor atual.")
            print("=========================================================")

            Categorias.listar()
            nova_categoria_str = input("Nova categoria (número): ").strip()
            nova_categoria = Categorias.selecionar(int(nova_categoria_str)) if nova_categoria_str else None

            nova_descricao = input("Nova descricao: ").strip()

            novo_valor_str = input("Novo valor: ").strip()
            novo_valor = float(novo_valor_str) if novo_valor_str else None

            editado = controle_gastos.editar(
                indice,
                nv_categoria=nova_categoria,
                nv_descricao=nova_descricao or None,
                nv_valor=novo_valor,
            )

            if editado:
                print("Gasto atualizado com sucesso.")
            else:
                print("Gasto não encontrado.")

        elif opcao == "4":
            print(controle_gastos)

            indice = int(input("Digite o código do gasto que deseja remover: "))

            print("=========================================================")  
            print("Excluindo gasto")
            print("=========================================================")

            removido = controle_gastos.excluir(indice)

            if removido:
                    print("Gasto removido com sucesso.")    
            else:
                print("Gasto não encontrado.")

        elif opcao == "0":
            print("Saindo do programa...")
            break       
        else:
            print("Opcao invalida.")

    print("Obrigado por usar o controle de gastos!")

def menu():
    print("Escolha uma opcao: ")
    print("1 - Visualizar")
    print("2 - Registrar")
    print("3 - Editar")
    print("4 - Remover")
    print("0 - Sair")

def menu_visualizacao():
    print("Escolha uma opcao: ")
    print("1 - Visualizar por categoria")
    print("2 - Visualizar por descricao")
    print("3 - Visualizar por valor")
    print("4 - Visualizar todos")
    print("0 - Voltar")

def visualizar_por_opcao(opcao, controle_gastos):
    if opcao == "1":
        print("Escolha uma categoria: ")
        Categorias.listar()
        try:
            escolha = int(input("Digite o número da categoria: "))
            categoria_selecionada = Categorias.selecionar(escolha)
            controle_gastos.visualizar_por_categoria(categoria_selecionada)
        except ValueError:
            print("Opção inválida.")
    elif opcao == "2":
        descricao = input("Digite a descrição do gasto: ")
        controle_gastos.visualizar_por_descricao(descricao)
    elif opcao == "3":
        valor = float(input("Digite o valor do gasto: "))
        controle_gastos.visualizar_por_valor(valor)
    elif opcao == "4":
        print(controle_gastos)
    elif opcao == "0":
        return
    else:
        print("Opção inválida.")

if __name__ == "__main__":
    main()