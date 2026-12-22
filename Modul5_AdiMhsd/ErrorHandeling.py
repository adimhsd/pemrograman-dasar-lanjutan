x = "abc"
try:
    y = int(x)
except ValueError:
    print("Tidak dapat mengubah string non-numerik menjadi integer.")
