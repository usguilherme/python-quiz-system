# quiz.py

def cadastrar_pergunta_nova(perguntas):
    print("\n=== Cadastro de nova pergunta ===")
    pergunta = input("Digite a pergunta: ")

    opcoes = []
    for i in range(4):
        opcao = input(f"Digite a opção {i}: ")
        opcoes.append(opcao)

    while True:
        resposta = input("Digite a resposta correta (igual a uma das opções): ")
        if resposta in opcoes:
            break
        else:
            print("A resposta deve estar entre as opções!")

    nova_pergunta = {
        'pergunta': pergunta,
        'opcoes': opcoes,
        'resposta': resposta
    }

    perguntas.append(nova_pergunta)
    print("✅ Pergunta cadastrada com sucesso!")


def fazer_quiz(perguntas):
    print("\n=== Iniciando Quiz ===")
    pontuacao = 0

    for ind in perguntas:
        print(f"\nPergunta: {ind['pergunta']}")

        for i, opcao in enumerate(ind['opcoes']):
            print(f"{i} - {opcao}")

        resposta = input("Digite o número da resposta: ")

        # validação
        while not resposta.isdigit() or int(resposta) >= len(ind['opcoes']):
            print("Digite um número válido!")
            resposta = input("Digite novamente: ")

        if ind['opcoes'][int(resposta)] == ind['resposta']:
            pontuacao += 1
            print("✅ Você acertou!")
        else:
            print(f"❌ Errou! Resposta correta: {ind['resposta']}")

    print(f"\n🎯 Você terminou! Pontuação: {pontuacao}/{len(perguntas)}")


def menu(perguntas):
    while True:
        print("\n===== MENU =====")
        print("1 - Jogar Quiz")
        print("2 - Cadastrar nova pergunta")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            fazer_quiz(perguntas)

        elif opcao == "2":
            cadastrar_pergunta_nova(perguntas)

        elif opcao == "3":
            print("Saindo do programa...")
            break

        else:
            print("Opção inválida! Tente novamente.")


# DADOS INICIAIS

perguntas = [
    {
        "pergunta": "Quanto é 5 + 7?",
        "opcoes": ["10", "11", "12", "13"],
        "resposta": "12"
    },
    {
        "pergunta": "Qual é a capital do Brasil?",
        "opcoes": ["Rio de Janeiro", "Brasília", "São Paulo", "Salvador"],
        "resposta": "Brasília"
    },
    {
        "pergunta": "Qual linguagem estamos aprendendo?",
        "opcoes": ["Java", "Python", "C++", "JavaScript"],
        "resposta": "Python"
    },
    {
        "pergunta": "Quanto é 9 * 3?",
        "opcoes": ["27", "21", "24", "30"],
        "resposta": "27"
    },
    {
        "pergunta": "Qual desses é um tipo de dado em Python?",
        "opcoes": ["loop", "int", "print", "input"],
        "resposta": "int"
    }
]

# =========================
# EXECUÇÃO
# =========================

if __name__ == "__main__":
    menu(perguntas)