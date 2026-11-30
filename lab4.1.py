import numpy as np

n = int(input("Enter n (2 <= n <= 100): "))
if not 2 <= n <= 100:
    raise SystemExit("n must be between 2 and 100.")

arr = np.array(list(map(int, input(f"Enter {n} space-separated integers: ").split())))
if arr.size != n:
    raise SystemExit(f"Expected {n} integers but got {arr.size}.")

print("Maximum:", arr.max())
print("Minimum:", arr.min())
print("Mean:", arr.mean())

print("Elements at indices 1, 3, 5, ...:", arr[1::2])

arr_plus_5 = arr + 5
print("Array after adding 5:", arr_plus_5)

print(f"Mean (2 decimal places): {arr.mean():.2f}")