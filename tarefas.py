tarefas = []

while True:
    try:
        print("\n1 - Adicionar tarefa")
        print("2 - Lista de tarefas")
        print("3 - Remover tarefa")
        print("4 - Sair")

        opcao = int(input("O que você quer fazer agora? "))

    except ValueError:
        print("Digite um número válido")
        continue


    if opcao == 1:

        while True:
            tarefa = input("Digite uma nova tarefa: ")
            tarefas.append(tarefa)

            with open("tarefas.txt", "a") as arquivo:
                arquivo.write(tarefa + "\n")

            print(f"Sua tarefa foi definida como: {tarefa}")

            resposta = input("Você quer continuar adicionando tarefas? (S/N) ").upper()

            if resposta == "S":
                continue

            elif resposta == "N":
                break

            else:
                print("Digite apenas S ou N")

    elif opcao == 2:

        print("\nEssas são suas tarefas:")

        for t in tarefas:
            print("-", t)


    elif opcao == 3:

        print("\nLista de tarefas:")

        for t in tarefas:
            print("-", t)

        remover_t = input("Qual tarefa deseja remover? ")

        if remover_t in tarefas:
            tarefas.remove(remover_t)
            print("Tarefa removida!")
        else:
            print("Tarefa não encontrada")


    elif opcao == 4:

        print("Obrigado por usar o gerenciador de tarefas!")
        break


    else:
        print("Opção incorreta")