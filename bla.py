import time

alunos = {
    "Ana": {
        "Matemática": 8.5,
        "Programação": 9.0
    },
    "Bruno": {
        "Matemática": 7.0,
        "Programação": 6.5
    }
}

def adicionar_nota(alunos, nome, disciplina, nota):
    """Adiciona ou substitui a nota de uma disciplina para um aluno."""
    if not 0 <= nota <= 10:
        print("A nota deve estar entre 0 e 10. Nenhuma nota foi registrada.")
        return

    if nome not in alunos:
        alunos[nome] = {}

    alunos[nome][disciplina] = nota
    print(f"Nota de {disciplina} registrada para {nome}.")


def calcular_media(alunos, nome):
    """Calcula e retorna a média das notas; retorna None se não houver notas."""
    if nome not in alunos:
        print(f"O aluno {nome} não está cadastrado.")
        return None

    notas = alunos[nome].values()
    if not notas:
        print(f"O aluno {nome} ainda não possui notas.")
        return None

    media = sum(notas) / len(alunos[nome])
    print(f"Média de {nome}: {media:.2f}")
    return media


def exibir_notas(alunos, nome):
    """Exibe as disciplinas e notas de um aluno."""
    if nome not in alunos:
        print(f"O aluno {nome} não está cadastrado.")
        return

    if not alunos[nome]:
        print(f"O aluno {nome} ainda não possui notas.")
        return

    print(f"Notas de {nome}:")
    for disciplina, nota in alunos[nome].items():
        print(f"- {disciplina}: {nota:.2f}")


def remover_nota(alunos, nome, disciplina):
    """Remove a nota informada sem alterar as demais notas."""
    if nome not in alunos:
        print(f"O aluno {nome} não está cadastrado.")
        return

    if disciplina not in alunos[nome]:
        print(f"{nome} não possui nota cadastrada em {disciplina}.")
        return

    del alunos[nome][disciplina]
    print(f"Nota de {disciplina} removida para {nome}.")


def ler_nota():
    """Lê uma nota numérica dentro da faixa permitida."""
    while True:
        try:
            nota = float(input("Digite a nota (0 a 10): "))
        except ValueError:
            print("Digite um valor numérico válido.")
            continue

        if 0 <= nota <= 10:
            return nota
        else:
            print("A nota deve estar entre 0 e 10. Tente novamente.")


def principal():
    while True:
        print("\n--- Menu ---")
        print("1. Adicionar uma nota")
        print("2. Calcular a média")
        print("3. Exibir as notas")
        print("4. Remover uma nota")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Digite o nome do aluno: ").strip()
            disciplina = input("Digite a disciplina: ").strip()
            nota = ler_nota()
            adicionar_nota(alunos, nome, disciplina, nota)
        elif opcao == "2":
            nome = input("Digite o nome do aluno: ").strip()
            calcular_media(alunos, nome)
        elif opcao == "3":
            nome = input("Digite o nome do aluno: ").strip()
            exibir_notas(alunos, nome)
        elif opcao == "4":
            nome = input("Digite o nome do aluno: ").strip()
            disciplina = input("Digite a disciplina: ").strip()
            remover_nota(alunos, nome, disciplina)
        elif opcao == "5":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida. Escolha uma opção de 1 a 5.")

        time.sleep(5)


principal()