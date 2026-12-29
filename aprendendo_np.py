import numpy as np

array = np.array([1, 2, 3, 4, 5])
array = array * 2
print(array)  # Saída: [ 2  4  6  8 10]

print("=" * 30) 

# array de tres dimensoes
array_3d = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                     [['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R']], 
                     [['S', 'T', 'U'], ['V', 'W', 'X'], ['Y', 'Z', '_']]])

print(array_3d.shape)  # Saída: (3, 3, 3)

# chain indexing
meu_nome = array_3d[0, 1, 2] + array_3d[0, 2, 2] + array_3d[1, 0, 2] 
meu_nome += array_3d[0, 2, 2] + array_3d[1, 2, 0] + array_3d[0, 1, 1] 

print(meu_nome)

print("=" * 30) 

# slicing
array = np.array([[1, 2, 3, 4],
                          [5, 6, 7, 8], 
                          [9, 10, 11, 12],
                          [13, 14, 15, 16]])

# array[start:stop:step]
print(array[::2])
print("-" * 15) 
print(array[1:3:])
print("-" * 15) 
print(array[0:3:])
print("-" * 15) 
print(array[0:4:])
print("-" * 15) 
print(array[::-1]) # invertido
print("-" * 30) 
print(array[1:3, 1:3]) 
print("-" * 30) 
print(array[:, 1:3]) 
print("-" * 30) 
print(array[:, 3]) 

print("=" * 30) 

# scalar arithmetic
array = np.array([1, 2, 3, 4, 5])
print(array + 10)  # Saída: [11 12 13 14 15]
print(array - 2)   # Saída: [-1  0  1  2  3]
print(array * 3)   # Saída: [ 3  6  9 12 15]
print(array / 2)   # Saída: [0.5 1.  1.5 2.  2.5]
print(array ** 2)  # Saída: [ 1  4  9 16 25]

print("=" * 30) 

# vectorized math operations
array = np.array([1, 2, 3, 4, 5])
print(np.sqrt(array))  # Saída: [1.         1.41421356 1.73205081 2.         2.23606798]
print(np.sin(array))   # Saída: [0.84147098 0.90929743 0.14112001 -0.7568025 -0.95892427]
print(np.log(array))   # Saída: [0.         0.69314718 1.09861229 1.38629436 1.60943791]   

print("=" * 30) 

# exercise
radii = np.array([1, 2, 3, 4, 5])
areas = np.pi * radii ** 2
print(areas)  # Saída: [ 3.14159265 12.56637061 28.27433388 50.26548246 78.53981634]

print("=" * 30) 

# element wise operations
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.array([10, 20, 30, 40, 50])
print(array1 + array2)  # Saída: [11 22 33 44 55]
print(array1 * array2)  # Saída: [ 10   50  90 160 250] 
print(array1 ** array2)  # Saída: [         1 1048576 205891132094649 1152921504606846976 88817841970012523233890533447265625]  

print("=" * 30) 

# comparison operations
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.array([3, 2, 1, 5, 4])
print(array1 > array2)  # Saída: [False False  True False  True]
print(array1 == array2)  # Saída: [False  True False False False]
print(array1 < array2)  # Saída: [ True False False  True False]

scores = np.array([90, 85, 70, 95, 80])
# create a boolean mask for scores greater than or equal to 80
mask = scores >= 80
print(mask)  # Saída: [ True  True False  True  True]

print("=" * 30)  

# broadcasting, so é possivel caso as dimensoes sejam compativeis (mesma quantidade ou 1)
array1 = np.array([[1, 2, 3], [4, 5, 6]])
array2 = np.array([10, 20, 30])
print(array1.shape)  # Saída: (2, 3)
print(array2.shape)  # Saída: (3,)  -- 1 invisivel, mas é possivel fazer broadcast
result = array1 + array2
print(result)  # Saída: [[11 22 33] [14 25 36]]

print("=" * 30)  

# aggregate functions
array = np.array([[1, 2, 3], [4, 5, 6]])
print(np.sum(array))  # Saída: 21
print(np.mean(array))  # Saída: 3.5     
print(np.max(array))  # Saída: 6
print(np.min(array))  # Saída: 1
print(np.std(array))  # Saída: 1.707825127659933 standard deviation
print(np.var(array))  # Saída: 2.9166666666666665 variance

print(np.sum(array, axis=0))  # Saída: [5 7 9]  -- soma por coluna
print(np.sum(array, axis=1))  # Saída: [ 6 15]  -- soma por linha

print("=" * 30)  

# filtering
array = np.array([1, 2, 3, 4, 5])
# create a boolean mask for even numbers
mask = array % 2 == 0
filtered_array = array[mask]
print(filtered_array)  # Saída: [2 4]

print("=" * 30)

ages = np.array([25, 30, 35, 40, 45])
# create a boolean mask for ages greater than or equal to 35
mask = ages < 18
teenagers = ages[mask]
## or
teenagers = ages[ages >= 35]
adults = ages[ages >= 18 & (ages < 65)]
senior_citizens = ages[ages >= 65]
evens = ages[ages % 2 == 0]
print(teenagers)  # Saída: [35 40 45]
print(adults)  # Saída: [25 30 35 40 45]
print(senior_citizens)  # Saída: []
print(evens)  # Saída: [30 40]

print("=" * 30)

# random number generation
rng = np.random.default_rng(seed=1) # if u need a seed the results will be the same every time
print(rng.integers(low=1, high=101, size=(3, 2)))  # Saída: [3 7 2 9 1] (exemplo de saída aleatória)
# uniform distribution

np.random.seed(1)  # Definindo a semente para resultados reproduzíveis
print(np.random.uniform(low=0.0, high=1.0, size=(3, 2)))  # Saída: [[0.5488135  0.71518937] [0.60276338 0.54488318] [0.4236548  0.64589411]] (exemplo de saída aleatória)

rng = np.random.default_rng()
array = np.array([1, 2, 3, 4, 5])
rng.shuffle(array)
print(array)  # Saída: [3 5 1 4 2] (exemplo de saída aleatória)

print("=" * 30)