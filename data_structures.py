historico = []

def inserir_dados():
    temperatura = float(input("Digite a temperatura da nave: "))
    energia = float(input("Digite o nível de energia (%): "))
    comunicacao = int(input("Comunicação (1 = OK / 0 = Falha): "))

    historico.append([temperatura, energia, comunicacao])

    print("Dados cadastrados com sucesso!")

def visualizar_status():
    if len(historico) == 0:
        print("Nenhuma leitura cadastrada.")
    else:
        ultima = historico[len(historico) - 1]

        print("STATUS ATUAL")
        print("Temperatura:", ultima[0], "°C")
        print("Energia:", ultima[1], "%")

        if ultima[2] == 1:
            print("Comunicação: OK")
        else:
            print("Comunicação: FALHA")

def executar_analise():
    if len(historico) == 0:
        print("Nenhuma leitura cadastrada.")
    else:
        ultima = historico[len(historico) - 1]  

        print("ANÁLISE DA MISSÃO")

        if ultima[0] > 80:
            print("ALERTA: Superaquecimento")

        if ultima[1] < 20:
            print("ALERTA: Economia de energia")

        if ultima[2] == 0:
            print("ALERTA: Falha de comunicação")

        if ultima[0] <= 80 and ultima[1] >= 20 and ultima[2] == 1:
            print("Missão operando normalmente")

def mostrar_historico():
    if len(historico) == 0:
        print("Nenhuma leitura registrada.")
    else:
        print("HISTÓRICO DAS LEITURAS")

        for i in range(len(historico)):
            print("Leitura", i + 1)
            print("Temperatura:", historico[i][0], "°C")
            print("Energia:", historico[i][1], "%")
            print("Comunicação:", historico[i][2])

while True:
    print("----------- MENU ------------")
    print("1 - Inserir dados")
    print("2 - Visualizar status")
    print("3 - Executar análise")
    print("4 - Histórico das leituras")
    print("5 - Encerrar sistema")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        inserir_dados()

    elif opcao == "2":
        visualizar_status()

    elif opcao == "3":
        executar_analise()

    elif opcao == "4":
        mostrar_historico()

    elif opcao == "5":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")