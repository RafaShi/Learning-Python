while True:
    nome = input("Digite seu nome (ou 'sair' para encerrar): ")
    
    if nome.lower() == "sair":
        print("Encerrando o programa...")
        break

    idade = int(input("Digite a sua idade: "))

    if idade >= 18:
        situacao = "Maior de idade"
    else:
        situacao = "Menor de idade"

    print(f"\nNome: {nome}")
    print(f"Idade: {idade}")
    print(f"Situação: {situacao}\n")
