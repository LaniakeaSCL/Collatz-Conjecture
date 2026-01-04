angka = int(input("angka berapa? "))
while angka != 1:
    print(angka)
    if (angka % 2) == 1:
        angka = angka * 3 + 1
    else:
        angka //= 2
print(angka)