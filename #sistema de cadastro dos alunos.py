import json
import time

# ALUNOS

try:
    with open("alunos.json", "r") as arquivo:
        turma = json.load(arquivo)
except FileNotFoundError:
    turma = {}

# USUÁRIOs

supervisor_1 = ['caua', '1234']

try:
    with open("usuarios.json", "r") as arquivo:
        usuario_1 = json.load(arquivo)

except FileNotFoundError:
    usuario_1 = [
        ["maria", "2"],
        ["joao", "3"],
        ["ana", "4"],
        ["pedro", "5"],
        ["luisa", "6"]
    ]

    with open("usuarios.json", "w") as arquivo:
        json.dump(usuario_1, arquivo)

tentativas_restantes = 3
is_supervisor = False

# LOGIN

usuarios = usuario_1

while True:

    nome = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")

    if [nome, senha] in usuarios or [nome, senha] == supervisor_1:
        print("Login bem-sucedido! Bem-vindo", nome, "!")

        if [nome, senha] == supervisor_1:
            print("Você entrou como supervisor!")
            is_supervisor = True

        break

    tentativas_restantes -= 1

    if tentativas_restantes > 0:

        if nome == supervisor_1[0] or nome in [usuario[0] for usuario in usuarios]:
            print("Nome de usuário correto, mas senha incorreta.")

        elif senha == supervisor_1[1] or senha in [usuario[1] for usuario in usuarios]:
            print("Senha correta, mas nome de usuário incorreto.")

        else:
            print("Nome de usuário e senha incorretos.")

        print(f"Você ainda tem {tentativas_restantes} tentativa(s).\n")

    else:
        for tempo in range(10, -1, -1):
            print(f"\rAcesso bloqueado! Aguarde {tempo}s", end="")
            time.sleep(1)

        print("\nVocê pode tentar novamente!\n")
        tentativas_restantes = 3



    with open("alunos.json", "w") as arquivo:
        json.dump(turma, arquivo)

    print("\nCadastro finalizado!")

# MENU

while True:

    print("\nVocê pode acessar as seguintes opções:")
    print('1 - ver alunos')
    print('2 - cadastrar aluno')
    print('3 - deletar aluno')
    print('4 - procurar por aluno')
    print('5 - sair')

    opcao_1 = input('Digite a opção desejada: ')

    # VER ALUNOS
    if opcao_1 == '1':

        if len(turma) == 0:
            print("Nenhum aluno cadastrado.")

        else:
            print("\nLista de alunos:\n")

            for nome_aluno, info in turma.items():

                print(f"Aluno: {nome_aluno}")
                print(f"Nota 1: {info['nota1']}")
                print(f"Nota 2: {info['nota2']}")
                print(f"Média: {info['media']:.1f}")
                print("-" * 20)

        input("\nPressione ENTER para voltar...")

    # CADASTRAR ALUNO
    elif opcao_1 == '2':

        novo_aluno = input("Digite o nome do novo aluno: ")

        nota1 = float(input("Digite a nota 1: "))
        nota2 = float(input("Digite a nota 2: "))

        media = (nota1 + nota2) / 2

        turma[novo_aluno] = {
            "nota1": nota1,
            "nota2": nota2,
            "media": media
        }

        with open("alunos.json", "w") as arquivo:
            json.dump(turma, arquivo)

            print('média: ', media)

        print(f"Aluno '{novo_aluno}' cadastrado com sucesso!")

        input("\nPressione ENTER para voltar...")

    # DELETAR ALUNO
    elif opcao_1 == '3':

        if not is_supervisor:

            print("Você não tem permissão para deletar alunos.")
            input("\nPressione ENTER para voltar...")

        else:

            aluno_deletar = input("Digite o nome do aluno a ser deletado: ")

            if aluno_deletar in turma:

                del turma[aluno_deletar]

                with open("alunos.json", "w") as arquivo:
                    json.dump(turma, arquivo)

                print(f"Aluno '{aluno_deletar}' deletado com sucesso!")

            else:
                print(f"Aluno '{aluno_deletar}' não encontrado.")

            input("\nPressione ENTER para voltar...")
    #procurar por aluno
    elif opcao_1 == '4':
     procurar1 = input('nome do aluno ' )
     if procurar1 in turma:
         print(f'detalhes do aluno', procurar1)
         
         input("\nPressione ENTER para voltar...")
    # SAIR
    elif opcao_1 == '5':

        print("Saindo do sistema...")
        break

    else:

        print("Opção inválida. Por favor, escolha uma opção válida.")
        input("\nPressione ENTER para voltar...")

# buscar por aluno
