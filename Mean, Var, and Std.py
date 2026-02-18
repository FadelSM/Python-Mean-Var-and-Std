import numpy

# Baca input
n, m = map(int, input().split())
data = [list(map(int, input().split())) for _ in range(n)]
my_array = numpy.array(data, float)

# 1. Mean (Rata-rata per baris)
print(numpy.mean(my_array, axis=1))

# 2. Var (Variansi per kolom)
print(numpy.var(my_array, axis=0))

# 3. Std (Standar Deviasi Total)
# Kita bulatkan ke 11 atau 12 angka di belakang koma agar hasilnya 1.11803398875
result_std = numpy.std(my_array)
print(round(result_std, 11))
