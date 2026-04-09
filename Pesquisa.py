excelente = 0
ruim = 0

for i in range(1, 11):
    print(f"\nEntrevistado {i}")

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    print("Opinião sobre o atendimento:")
    print("1 - EXCELENTE")
    print("2 - BOM")
    print("3 - RUIM")

    opiniao = int(input("Digite sua opção: "))
    if opiniao == 1:
        excelente += 1      
    elif opiniao == 3:
        ruim += 1

print("\nRESULTADO DA PESQUISA")
print(f"Quantidade de EXCELENTE: {excelente}")
print(f"Quantidade de RUIM: {ruim}")