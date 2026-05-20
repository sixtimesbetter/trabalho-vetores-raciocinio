# A = [1, 0, 5, -2, -5, 7]
# soma_indices = A[0] + A[1] + A[5]
# print(f"Soma: {soma_indices}")
# A[4] = 100
# print("\nVetor A:")
# for item in A:
#     print(item)

# # Exercício 2
# numeros = []
# for i in range(6):
#     numeros.append(int(input("Digite um inteiro: ")))
# print("Valores:", numeros)

# # Exercício 3
# orig = []
# quad = []
# for i in range(10):
#     n = float(input("Digite um real: "))
#     orig.append(n)
#     quad.append(n ** 2)
# print("Original:", orig)
# print("Quadrados:", quad)

# # Exercício 4
# v = []
# for i in range(8):
#     v.append(int(input(f"Valor {i}: ")))
# x = int(input("Posição X: "))
# y = int(input("Posição Y: "))
# print("Soma:", v[x] + v[y])

# # Exercício 5
# v = []
# pares = 0
# for i in range(10):
#     n = int(input("Digite um valor: "))
#     v.append(n)
#     if n % 2 == 0:
#         pares += 1
# print("Quantidade de pares:", pares)

# # Exercício 6
# v = []
# for i in range(10):
#     v.append(float(input("Digite um valor: ")))
# print("Maior:", max(v))
# print("Menor:", min(v))

# # Exercício 7
# v = []
# for i in range(10):
#     v.append(int(input("Digite um inteiro: ")))
# mai = max(v)
# print("Vetor:", v)
# print(f"Maior: {mai} na posição: {v.index(mai)}")

# # Exercício 8
# notas = []
# for i in range(15):
#     notas.append(float(input(f"Nota aluno {i+1}: ")))
# print(f"Média geral: {sum(notas) / 15:.2f}")

# # Exercício 9
# v = []
# neg = 0
# pos = 0
# for i in range(10):
#     n = float(input("Digite um real: "))
#     v.append(n)
#     if n < 0:
#         neg += 1
#     else:
#         pos += n
# print("Negativos:", neg)
# print("Soma dos positivos:", pos)

# # Exercício 10
# v = []
# for i in range(5):
#     v.append(float(input("Digite um valor: ")))
# print("Valores:", v)
# print("Maior:", max(v))
# print("Menor:", min(v))
# print(f"Média: {sum(v) / 5:.2f}")

# # Exercício 11
# v = []
# for i in range(5):
#     v.append(float(input("Digite um valor: ")))
# print("Posição do maior:", v.index(max(v)))
# print("Posição do menor:", v.index(min(v)))
