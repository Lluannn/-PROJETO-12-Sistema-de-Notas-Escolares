# PROJETO 12 : Sistema de Notas Escolares
# Professor: Godin
# Materia: Bagunça

def calcular_media(notas):
    """Calcula a média de uma lista de notas"""
    return sum(notas) / len(notas)

def situacao(media):
    """Retorna a situação do aluno"""
    return "Aprovado ✅" if media >= 7 else "Reprovado ❌"

def linha():
    print("-" * 60)

def main():
    print("=" * 60)
    print("🎓 SISTEMA DE NOTAS ESCOLARES")
    print("=" * 60)

    alunos = []

    while True:
        nome = input("\nDigite o nome do aluno (ou 'sair' para encerrar): ").strip()
        if nome.lower() == "sair":
            break

        notas = []
        for i in range(1, 4):
            while True:
                try:
                    nota = float(input(f"Digite a nota {i} de {nome}: "))
                    if 0 <= nota <= 10:
                        notas.append(nota)
                        break
                    else:
                        print("⚠️ Digite uma nota entre 0 e 10.")
                except ValueError:
                    print("❌ Valor inválido. Digite um número.")

        media = calcular_media(notas)
        status = situacao(media)

        alunos.append({
            "Nome": nome,
            "Notas": notas,
            "Média": round(media, 2),
            "Situação": status
        })

        print(f"\n📊 Média de {nome}: {media:.2f} → {status}")

    linha()
    print("📋 RELATÓRIO FINAL")
    linha()

    if not alunos:
        print("Nenhum aluno cadastrado.")
    else:
        print(f"{'NOME':<20}{'MÉDIA':<10}{'SITUAÇÃO':<15}")
        linha()
        for aluno in alunos:
            print(f"{aluno['Nome']:<20}{aluno['Média']:<10}{aluno['Situação']:<15}")

    linha()
    print("✅ Fim do programa. Até a próxima!")

if __name__ == "__main__":
    main()