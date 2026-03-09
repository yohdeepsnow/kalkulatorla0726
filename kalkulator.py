#please add your calculator function here
def kalkulator_sederhana():
    while True:
        print("\n=== KALKULATOR SEDERHANA ===")
        print("1. Penjumlahan (+)")
        print("2. Pengurangan (-)")
        print("3. Perkalian (*)")
        print("4. Pembagian (/)")
        print("0. Keluar")
        
        pilihan = input("Pilih menu (0-4): ")

        if pilihan == '0':
            print("Terima kasih!")
            break

        if pilihan in ['1', '2', '3', '4']:

            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            if pilihan == '1':
                hasil = angka1 + angka2
                print(f"Hasil: {angka1} + {angka2} = {hasil}")
            elif pilihan == '2':
                hasil = angka1 - angka2
                print(f"Hasil: {angka1} - {angka2} = {hasil}")
            elif pilihan == '3':
                hasil = angka1 * angka2
                print(f"Hasil: {angka1} * {angka2} = {hasil}")
            elif pilihan == '4':
                if angka2 != 0:
                    hasil = angka1 / angka2
                    print(f"Hasil: {angka1} / {angka2} = {hasil}")
                else:
                    print("Error: Ga bisa dibagi nol kocak!")
        else:
            print("Pilihan tidak valid, silakan pilih 0-4.")

        input("\nTekan Enter untuk lanjut...")
kalkulator_sederhana()