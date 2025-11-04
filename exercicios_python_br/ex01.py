"""
Faça um programa que peça dois números e imprima a soma:
"""

numero1 = input("Digite um número: ")
print('---' * 10)
numero2 = input("Digite outro número: ")
print("---" * 10)

num1_float = float(numero1)
num2_float = float(numero2)

soma = num1_float + num2_float

print(f"{num1_float:.2f} + {num2_float:.2f} = {soma:.2f}")
