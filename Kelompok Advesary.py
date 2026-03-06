
# Kelompok Avesary:
# 2802393434	Affan Hammam Amany 
# 2802395225	Aurelio Ferdinand Salim
# 2802421141	Evan Jonathan
# 2802392375	Richard Wijaya
# 2802394235	Vincent Christian Boen

def tambah(x, y):
    return x + y

def kurang(x, y):
    return x - y

def kali(x, y):
    return x * y

def bagi(x, y):
    if y == 0:
        return "Math Error!!!"
    return x / y

print("=== Kalkulator Sederhana ===")
print("1. Tambah (+)")
print("2. Kurang (-)")
print("3. Perkalian (*)")
print("4. Pembagian (/)")

while True:
    pilihan = input("\nInput operasi(1/2/3/4): ")

    if pilihan in ('1', '2', '3', '4'):
        try:
            angka1 = float(input("Input angka pertama: "))
            angka2 = float(input("Input angka kedua: "))
        except ValueError:
            print("Input tidak valid!")
            continue

        if pilihan == '1':
            print(f"Hasil: {angka1} + {angka2} = {tambah(angka1, angka2)}")
        elif pilihan == '2':
            print(f"Hasil: {angka1} - {angka2} = {kurang(angka1, angka2)}")
        elif pilihan == '3':
            print(f"Hasil: {angka1} * {angka2} = {kali(angka1, angka2)}")
        elif pilihan == '4':
            print(f"Hasil: {angka1} / {angka2} = {bagi(angka1, angka2)}")
        
        ulang = input("\nIngin menghitung lagi? (ya/tidak): ")
        if ulang.lower() != 'ya':
            break
    else:
        print("Invalid input! Input angka (1/2/3/4)")