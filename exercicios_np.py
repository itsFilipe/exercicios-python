import numpy as np

# exercicio 1
# Crie um array com os números inteiros de 0 até 9 usando np.arange() e imprima o resultado
a = np.arange(0, 10) # 10 exclusive [ start, stop, step , dtype = None ]
print(a)
print("---" * 15)

# exercicio 2
# Crie um array com 5 números igualmente espaçados entre 0 e 10 (incluindo o 0 e o 10) usando np.linspace()
b = np.linspace(0, 10, num = 5)
print(b)
print("---" * 15)

# exercicio 3
# Crie um array de tamanho 5 preenchido inteiramente com o valor 20.0 usando np.full().
c = np.full([5], 20.0) # melhor >> np.full(5, 20.0)
print(c)
print("---" * 15)

# exercicio 4
# Dado o array celsius = np.array([0, 10, 20, 30]), converta todos os valores para Fahrenheit 
# usando a fórmula C * 1.8 + 32, sem usar loop for.
celsius = np.array([0, 10, 20, 30])
fahrenheit = celsius * 1.8 + 32
print(fahrenheit)
print("---" * 15)

# exercicio 5 
# Dado sinal = np.array([10, 20, 30, 40]) e ruido = np.array([0.5, -0.2, 0.1, -0.5]), 
# some os dois arrays elemento por elemento.
sinal = np.array([10, 20, 30, 40])
ruido = np.array([0.5, -0.2, 0.1, -0.5])
print(sinal + ruido)
print("---" * 15)

# exercicio 6
# Crie um array de 0 a 9 com np.arange(10) e imprima, usando fatiamento (slicing)
# Os 3 primeiros elementos
# Os 3 últimos elementos
# Os elementos nas posições pares
d = np.arange(10)
print(d)
print(d[:3:]) ## melhor sem o segundo : ':3'
print(d[7:10]) ## melhor utilizando '-3:', nao precisa saber tamanho array
print(d[::2])
print("---" * 15)

# exercicio 7
# Dado leituras = np.array([10, 20, 30, 40, 50]), calcule e imprima
# a média (np.mean), o valor máximo (np.max) e o valor mínimo (np.min).
leituras = np.array([10, 20, 30, 40, 50])
print(leituras)
print(f"Media: {np.mean(leituras)}")
print(f"Max: {np.max(leituras)}")
print(f"Min: {np.min(leituras)}")
print("---" * 15)

# exercicio 8 
# Dado temperaturas = np.array([18, 25, 31, 22, 35, 29]), use uma máscara booleana
# para criar e imprimir um novo array apenas com os valores maiores que 28
temperaturas = np.array([18, 25, 31, 22, 35, 29])
print(temperaturas)
mask = temperaturas > 28
temperaturas_filtradas = temperaturas[mask]
print(temperaturas_filtradas)
print("---" * 15)

# exercicio 9 
# Usando o mesmo array temperaturas do exercício 8, descubra e imprima quantos valores são maiores que 28
print(np.sum(temperaturas > 28))
##or 
print((temperaturas > 28).sum())
print("---" * 15)

# exercicio 10
# Um sensor só consegue medir valores entre 0 e 50. Dado sensor = np.array([-5, 10, 25, 60, 42])
# use np.clip() para travar os valores dentro desse limite.
sensor = np.array([-5, 10, 25, 60, 42])
print(sensor)
sensor_clipped = np.clip(sensor, 0, 50)
print(sensor_clipped)
print("---" * 15)

## exercicio 11
# Crie um array de 5 pontos entre 0 e 2 * np.pi usando np.linspace(0, 2 * np.pi, 5)
# Aplique np.sin() nesse array e imprima o resultado arredondado para 2 casas decimais.
x = np.linspace(0, 2 * np.pi, 5)
y = np.sin(x)
print(np.round(y, 2))
print("---" * 15)

# exercicio 12
# Pegue a onda do exercício 11 e transforme-a para simular uma temperatura que oscila
# em torno de 25 °C com amplitude de 5 °C (ou seja, indo de 20 °C até 30 °C).
# Fórmula: 25 + 5 * np.sin(...). Arredonde para 2 casas decimais.
z = 25 + 5 * np.sin(x) # o sin retorna valores entre -1 e 1, multiplicando por 5, temos valores entre -5 e 5, somando 25, temos valores entre 20 e 30.
print(np.round(z, 2))
print("---" * 15)

# exercicio 13
# Crie uma linha do tempo t = np.linspace(0, 1, 5) (de 0 a 1 segundo).
# Calcule uma onda cosseno de frequência f = 1 Hz usando np.cos(2 * np.pi * f * t)
# e imprima arredondado para 2 casas decimais.
t = np.linspace(0, 1, 5)
f = 1
cos_wave = np.cos(2 * np.pi * f * t)
print(np.round(cos_wave, 2))
print("---" * 15)

# exercicio 14
# Crie um gerador aleatório com rng = np.random.default_rng()
# e gere um array com 5 números inteiros aleatórios entre 10 e 20 (20 exclusivo)
# usando rng.integers(10, 20, size=5).
rng = np.random.default_rng()
numeros_aleatorios = rng.integers(10, 20, size=5)
print(numeros_aleatorios)
print("---" * 15)

# exercicio 15
# Crie dois geradores com a mesma semente: rng1 = np.random.default_rng(42) e rng2 = np.random.default_rng(42)
# Gere 4 números decimais entre 0 e 1 em cada um usando .random(4)
# e verifique se os dois arrays são idênticos com np.array_equal(a, b).
rng1 = np.random.default_rng(42)
rng2 = np.random.default_rng(42)
array1 = rng1.random(4)
array2 = rng2.random(4)
print(array1)
print(array2)
print(np.array_equal(array1, array2))   
print("---" * 15)

# exercicio 16
# Usando rng = np.random.default_rng(42), gere 1000 valores de ruído com média 0
# e desvio padrão 2 usando rng.normal(loc=0, scale=2, size=1000)
# Imprima a média (np.mean) e o desvio padrão (np.std) desse array, arredondados para 1 casa decimal.
rng = np.random.default_rng(42)
ruido = rng.normal(loc=0, scale=2, size=1000)
media = np.mean(ruido)
desvio_padrao = np.std(ruido)
print(f"Média: {media:.1f}")
print(f"Desvio padrão: {desvio_padrao:.1f}")
print("---" * 15)

# exercicio 17
# Crie um array leituras = np.full(10, 25.0). Usando rng.choice(10, size=2, replace=False),
# sorteie 2 índices aleatórios sem repetição e some +50.0 apenas nessas duas posições do array leituras.
rng = np.random.default_rng(42)
leituras = np.full(10, 25.0)
indices_sorteados = rng.choice(10, size=2, replace=False)
leituras[indices_sorteados] += 50.0
print(leituras)
print("---" * 15)

# exercicio 18
# junte os conceitos anteriores
# Crie tempo = np.linspace(0, 10, 100)
# Crie sinal = 20 + 5 * np.sin(tempo)
# Crie ruido = rng.normal(0, 0.5, size=len(tempo))
# Some sinal + ruido em uma variável sensor
# Imprima o tamanho (sensor.size), o mínimo e o máximo arredondados para 2 casas decimais.
rng = np.random.default_rng(42) # definindo a semente para resultados reproduzíveis
tempo = np.linspace(0, 10, 100) # criando um array de tempo de 0 a 10 segundos com 100 pontos
sinal = 20 + 5 * np.sin(tempo) # criando um sinal senoidal com amplitude de 5 e deslocamento de 20
ruido = rng.normal(0, 0.5, size=len(tempo)) # criando um array de ruído com média 0 e desvio padrão 0.5, com o mesmo tamanho do array de tempo
sensor = sinal + ruido
print(sensor)
print(f"Tamanho: {sensor.size}")
print(f"Mínimo: {np.round(np.min(sensor), 2)}")
print(f"Máximo: {np.round(np.max(sensor), 2)}")
print("---" * 15)

# exercicio 19 - np.pad() - Espelha/preenche os valores nas bordas do array. Útil para suavização de sinais.
# Dado arr = np.array([10, 20, 30, 40]), aplique np.pad(arr, pad_width=1, mode="reflect")
arr = np.array([10, 20, 30, 40])
arr_padded = np.pad(arr, pad_width=1, mode="reflect")
print(arr_padded)   
print("---" * 15)

# exercicio 20 - sliding_window_view() - Cria uma visão deslizante do array, útil para operações de suavização e filtragem.
# Dado arr = np.array([1, 2, 3, 4, 5]), crie janelas de tamanho 3 
# usando sliding_window_view(arr, window_shape=3) e imprima o resultado.
from numpy.lib.stride_tricks import sliding_window_view
arr = np.array([1, 2, 3, 4, 5])
janelas = sliding_window_view(arr, window_shape=3)
print(janelas)
print("---" * 15)

# exercicio 21 - np.median() - Calcula a mediana de um array. Útil para detectar valores atípicos.
# Dada a matriz janelas = np.array([[10, 50, 12], [20, 21, 22]]), 
# calcule a mediana de cada linha usando np.median(janelas, axis=1).
janelas = np.array([[10, 50, 12], [20, 21, 22]])
medianas = np.median(janelas, axis=1)
print(medianas)
print("---" * 15)

# exercicio 22 - np.abs() - Calcula o valor absoluto de cada elemento do array. Útil para medir a diferença entre valores.
# Dado diff = np.array([-6.0, 2.5, -12.0, 0.5]), 
# calcule o valor absoluto com np.abs(diff) e imprima o resultado.
diff = np.array([-6.0, 2.5, -12.0, 0.5])
abs_diff = np.abs(diff)
print(abs_diff)
print("---" * 15)

# exercicio 23 - np.any() - Verifica se algum elemento do array é True. Útil para detectar a presença de falhas.
# Dado flags = np.array([False, False, True, False]), 
# verifique com np.any(flags) se há alguma falha e imprima o resultado.
flags = np.array([False, False, True, False])
tem_falha = np.any(flags)
print(tem_falha)
print("---" * 15)

# exercicio 24 - np.all() - Verifica se todos os elementos do array são True. Útil para validar condições.
# Dado flags = np.array([True, True, True]), 
# verifique com np.all(flags) se todas as condições são atendidas e imprima o resultado.
flags = np.array([True, True, True])
todas_condicoes = np.all(flags)
print(todas_condicoes)
print("---" * 15)

# exercicio 25 - '~' - Operador NOT bit a bit. Inverte os valores booleanos do array. Útil para criar máscaras.
# falhas = np.array([False, True, False, True]) e valores = np.array([100, 999, 200, 999]), 
# use ~falhas para imprimir apenas os valores válidos.
falhas = np.array([False, True, False, True])
valores = np.array([100, 999, 200, 999])
valores_validos = valores[~falhas]
print(valores_validos)
print("---" * 15)

# exercicio 26 - np.interp() - Interpolação linear. Útil para preencher valores faltantes ou corrigir falhas.
# Dado xp = np.array([0, 2]), fp = np.array([10.0, 20.0]) e x = np.array([1.0]), 
# estime o valor em x usando np.interp(x, xp, fp).
xp = np.array([0, 2])
fp = np.array([10.0, 20.0])
x = np.array([1.0])
valor_estimado = np.interp(x, xp, fp)
print(valor_estimado)
print("---" * 15)

# exercicio 27 - np..column_stack() - Empilha arrays 1D como colunas em uma matriz 2D. Útil para organizar dados.
# Dados tempo = np.array([0, 1, 2]) e temp = np.array([20.0, 21.5, 23.0]), 
# junte-os em uma matriz 2D de 2 colunas com np.column_stack((tempo, temp)).
tempo = np.array([0, 1, 2])
temp = np.array([20.0, 21.5, 23.0])
matriz_2d = np.column_stack((tempo, temp))
print(matriz_2d)
print("---" * 15)

# exercicio 28 - np.savetxt() - Salva uma matriz em um arquivo de texto. Útil para exportar dados.
# Usando a tabela do exercício 27, salve em "teste_sensor.csv" com delimiter=",", header="tempo,temp", comments="" e fmt=["%d", "%.1f"]. 
# Depois, leia e imprima o conteúdo do arquivo com open("teste_sensor.csv", encoding="utf-8").
np.savetxt("teste_sensor.csv", matriz_2d, delimiter=",", header="tempo,temp", comments="", fmt=["%d", "%.1f"])
with open("teste_sensor.csv", encoding="utf-8") as f:
    conteudo = f.read()
print(conteudo)
print("---" * 15)