# Função para calcular a média das notas
def calcular_media(notas):
    soma = sum(notas)  # Soma todas as notas através do sum
    quantidade = len(notas)  # Conta quantas notas existem através do len
    media = soma / quantidade  # Calcula a média
    return media


# Função para verificar se o aluno foi aprovado
def verificar_aprovacao(media):

    # Se a média for maior ou igual a 7 → aprovado
    # Caso contrário (média menor que 7) → reprovado
    # Utiliza-se a estrutura condicional if e else
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"


# Função para gerar um relatório do aluno
def gerar_relatorio(nome, media, status):

    # Coleta e exibe todas as variáveis necessárias para geração do relatório do aluno
    print("Aluno:", nome)

    # round(media,2) arredonda a média para 2 casas decimais
    print("Média:", round(media, 2))

    print("Situação:", status)

    # Separador visual
    print("------------------------")


# Função principal
def main():

    # Função criada para organizar o fluxo principal do sistema,
    # controlando o processamento dos alunos e chamando as funções necessárias

    # Lista de alunos
    alunos = [
        {"nome": "Eder", "notas": [7, 8, 6]},
        {"nome": "Gustavo", "notas": [5, 6, 4]},
        {"nome": "Joaquim", "notas": [9, 8, 10]}
    ]

    # Percorre cada aluno
    for aluno in alunos:

        nome = aluno["nome"]  # Pega o nome do aluno
        notas = aluno["notas"]  # Pega a lista de notas

        media = calcular_media(notas)  # Calcula média

        status = verificar_aprovacao(media)  # Verifica aprovação

        gerar_relatorio(nome, media, status)  # Mostra relatório


# Executa o programa
main()
