"""
Faça um programa que peça as 4 notas bimestrais e mostre a média.
"""
notas = []
i = 1

while i <= 4:
    valor_digitado = input(f"Digite a {i}ª nota: ")

    try:
        nota = float(valor_digitado)
    except:
        print('Você não digitou um número.')
        print("---" * 10)
        continue

    notas.append(nota)
    i += 1
    print("---" * 10)

i = 0
soma = 0

for i in range(len(notas)):
    soma += notas[i]

print(f'A média foi {soma/len(notas)}')