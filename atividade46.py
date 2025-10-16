# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.
def sistema_avaliacao_continua():
    notas = []
    while True:
        try:
            nota = float(input("Digite uma nota: "))
            if nota < 0 or nota > 10:
                print("Nota inválida! Digite uma nota entre 0 e 10.")
                continue
            notas.append(nota)
        except ValueError:
            print("Entrada inválida! Por favor, digite um número.")
            continue
        continuar = input("Deseja inserir outra nota? (s/n): ").strip().lower()
        if continuar != 's':
            break
    if notas:
        media = sum(notas) / len(notas)
        print(f"\nQuantidade de notas informadas: {len(notas)}")
        print(f"Média geral: {media:.2f}")
    else:
        print("\nNenhuma nota foi informada.")
sistema_avaliacao_continua()
