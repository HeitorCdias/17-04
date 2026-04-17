
import numpy as np

#1
"""
a = np.arange(1, 11)
print(a) # Printa os numeros de 1 a 10, excluindo o 11 (11 atua como um limite)
print(a.shape)
print(a[::2]) # Printa todos os numeros não pares
print(a[::-1]) # Printa todos os numeros de trás para frente (provavelmente negativos)
print(a.sum()) # Soma todos os numeros de 1 a 10, excluindo o 11 (11 atua como um limite)
print(a.mean()) # Faz a média de todos os numeros do range
print(a[a > 5]) # Printa todos os numeros maiores que 5
print(a[a % 3 == 0]) #Printa todos os numeros divisiveis por 3
"""
#2

"""
notas = np.array([ 7.5, 6.0, 8.5, 7.0])

Média=notas.mean()
print(notas.mean()) # Média anual
print(notas.min())  # Menor nota
print(notas.max())  # Maior nota

# Quantos bimestres o aluno tirou nota acima da média anual
print(sum(notas > Média))
"""
#3
"""
preços=np.array([19.90, 35.50, 42.00, 8.90, 120.00, 55.00])

novos_precos = preços * 1.15
print(novos_precos)
m30=(sum(novos_precos > 30))
print(m30)
valor=(sum(novos_precos))
print(valor)
"""
#4
"""
import numpy as np

# ERRO 1: O array tem um elemento como string ("28") em vez de número
# Isso faz com que todo o array seja convertido para string (dtype='<U2')
temperaturas = np.array([22, 25, 19, 30, 28, 21])  # Removido as aspas do 28

media = temperaturas.sum() / len(temperaturas)
print("Média:", media)

# ERRO 2: Antes, a comparação temperaturas > media não funcionava porque
# o array era de strings, não de números. Agora com array numérico funciona.
acima_media = temperaturas[temperaturas > media]
print("Acima da média:", acima_media)

# ERRO 3: Antes, multiplicar array de strings por número causava erro
# ou resultado inesperado. Agora com array numérico funciona.
fahrenheit = temperaturas * 9/5 + 32
print("Em Fahrenheit:", fahrenheit)

"""
#6
print("SIMULAÇÃO COM 1000 LANÇAMENTOS")
lancamentos = np.random.randint(1, 7, size=1000)

# a)
media = lancamentos.mean()
print(f"a) Média dos resultados: {media:.4f}")
print(f"   A média está próxima de 3.5? {'Sim' if abs(media - 3.5) < 0.1 else 'Não'}")
print(f"   Por quê? A média teórica de um dado justo de 6 faces é (1+2+3+4+5+6)/6 = 3.5.")
print(f"   Pela Lei dos Grandes Números, quanto mais lançamentos, mais a média se aproxima de 3.5.\n")

# b)
valores, contagens = np.unique(lancamentos, return_counts=True)
print("b) Frequência de cada face:")
for face, count in zip(valores, contagens):
    print(f"   Face {face}: {count} vezes")

# c)
porcentagem_6 = (contagens[5] / 1000) * 100  # contagens[5] corresponde à face 6
print(f"\nc) Porcentagem de vezes que saiu 6: {porcentagem_6:.2f}%\n")

# d)
print("=== SIMULAÇÃO COM DIFERENTES QUANTIDADES DE LANÇAMENTOS ===")
tamanhos = [10, 100, 1000, 100000]

for tamanho in tamanhos:
    sim = np.random.randint(1, 7, size=tamanho)
    media_sim = sim.mean()
    print(f"Lançamentos: {tamanho:6d} - Média: {media_sim:.4f}")

print("\nO que acontece com a média conforme aumenta o número de lançamentos?")
print("Conforme o número de lançamentos aumenta, a média se aproxima do valor de (3.5).")
