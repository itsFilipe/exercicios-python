from agendas import Agenda

def mostrar_menu():
    print("\n--- AGENDA DE CONTATOS ---")
    print("1. Cadastrar contato")
    print("2. Listar todos os contatos")
    print("3. Buscar contato por nome")
    print("4. Editar contato")
    print("5. Excluir contato")
    print("6. Carregar dados ficticios")
    print("0. Sair")

def main():
    try:
        agenda = Agenda()
    except ValueError as erro:
        print(f"Erro ao iniciar: {erro}")
        return

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Nome: ").strip()
            telefone = input("Telefone: ").strip()
            email = input("E-mail: ").strip()

            if not nome:
                print("O nome não pode ficar vazio.")
                continue

            contato = agenda.adicionar(nome, telefone, email)
            print(f"Contato cadastrado: {contato}")

        elif opcao == "2":
            print("Deseja ordernar?")
            print("1. Ordenado pelo nome em ordem crescente")
            print("2. Ordenado pelo nome em ordem decrescente")
            print("3. Normal")
            op_ordenar = input()

            print("\n--- CONTATOS ---")

            if op_ordenar == "1":
                ordenados = agenda.ordenar(False)

                if ordenados:
                    for contato in ordenados:
                        print(contato)
                else:
                     print("Nenhum contato cadastrado.")

            elif op_ordenar == "2":
                ordenados = agenda.ordenar(True)

                if ordenados: 
                    for contato in ordenados:
                        print(contato)
                else:
                    print("Nenhum contato cadastrado.")

            else:
                print(agenda)
                
        elif opcao == "3":
            termo = input("Digite o nome (ou parte dele) para buscar: ").strip()
            resultados = agenda.buscar(termo)

            if resultados:
                print(f"\nEncontrados ({len(resultados)}):")
                for contato in resultados:
                    print(contato)
            else:
                print("Nenhum contato encontrado.")

        elif opcao == "4":
            nome = input("Nome exato do contato que deseja editar: ").strip()
            print("Deixe em branco e aperte Enter para manter o valor atual.")
            novo_telefone = input("Novo telefone: ").strip()
            novo_email = input("Novo e-mail: ").strip()

            editado = agenda.editar(
                nome,
                novo_telefone=novo_telefone or None,
                novo_email=novo_email or None,
            )

            if editado:
                print("Contato atualizado com sucesso.")
            else:
                print("Contato não encontrado.")

        elif opcao == "5":
            nome = input("Nome exato do contato que deseja excluir: ").strip()
            if agenda.excluir(nome):
                print("Contato excluído com sucesso.")
            else:
                print("Contato não encontrado.")

        elif opcao == "6":
            nome_arquivo = "dados.json"
            op = input("Os dados serao sobrescritos, confirma? (S) (N)").strip().lower()

            if op == "s":
                carregou = agenda.carregar_dados(nome_arquivo)
                if carregou:
                    print("Dados carregados.")
                else:
                    print("Nada alterado.")
            else:
                print("Nada alterado.")

        elif opcao == "0":
            print("Saindo da agenda...")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
