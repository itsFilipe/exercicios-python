import json

def salvar_dados(tarefas):
    with open("tarefas.json", "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)

def main():
    opcao = 1
    
    try:
        with open("tarefas.json", "r", encoding="utf-8") as arquivo:
            tarefas = json.load(arquivo)
    except FileNotFoundError:
        tarefas = {}

    if tarefas:
        id_tarefa = max(int(k) for k in tarefas.keys()) + 1
    else:
        id_tarefa = 1

    while opcao != -1:
        print("\n--- Sistema de gerenciamento de Tarefas ---")
        print("1 - Criar tarefa")
        print("2 - Visualizar tarefas")
        print("3 - Editar tarefa")
        print("4 - Deletar tarefa")
        print("-1 - Sair")

        try:
            opcao = int(input("Digite uma opcao: "))
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
            continue

        match opcao:
            case 1:
                id_tarefa = criar_tarefa(tarefas, id_tarefa)
            case 2:
                listar_tarefas(tarefas)
            case 3:
                editar_tarefas(tarefas)
            case 4:
                deletar_tarefas(tarefas)
            case -1:
                print("Saindo do sistema...")
            case _:
                print("Opção inválida.")

def criar_tarefa(tarefas, id_tarefa):
    titulo = input("Qual a tarefa? ")
    obs = input("Uma obs: ")
    concluido = False

    tarefas[str(id_tarefa)] = {
        "titulo": titulo,
        "obs": obs,
        "concluido": concluido
    }

    salvar_dados(tarefas)
    id_tarefa += 1
    print("Tarefa salva com sucesso!")

    return id_tarefa

def listar_tarefas(tarefas):
    print("\n=== LISTA DE TAREFAS ===")
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
    else:
        for id_item, dados in tarefas.items():
            status = "Concluída" if dados["concluido"] else "Pendente"
            print(f"ID: {id_item} | {dados['titulo']} [{status}]")
            print(f"   Obs: {dados['obs']}")
            print("-" * 30)

def editar_tarefas(tarefas):
    id_editar = input("Digite o ID da tarefa para editar: ")
    if id_editar in tarefas:
        print("Deixe em branco para manter o valor atual.")
        novo_titulo = input(f"Novo título ({tarefas[id_editar]['titulo']}): ")
        nova_obs = input(f"Nova obs ({tarefas[id_editar]['obs']}): ")
        novo_status = input("Concluída? (s/n): ").strip().lower()

        if novo_titulo:
            tarefas[id_editar]["titulo"] = novo_titulo
        if nova_obs:
            tarefas[id_editar]["obs"] = nova_obs
        if novo_status == "s":
            tarefas[id_editar]["concluido"] = True
        elif novo_status == "n":
            tarefas[id_editar]["concluido"] = False

        salvar_dados(tarefas)
        print("Tarefa atualizada com sucesso!")
    else:
        print("ID não encontrado.")

def deletar_tarefas(tarefas):
    id_deletar = input("Digite o ID da tarefa para deletar: ")
    if id_deletar in tarefas:
        del tarefas[id_deletar]
        salvar_dados(tarefas)
        print("Tarefa deletada com sucesso!")
    else:
        print("ID não encontrado.")

if __name__ == "__main__":
    main()
