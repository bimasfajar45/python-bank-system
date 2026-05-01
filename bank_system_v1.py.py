# Sistem Tabungan BANK Sederhana

jumblah_tabungan = 0
ktp_nik = 12098766

while True:
    nama = str(input("Masukan Nama: ")).capitalize()
    no_nik = int(input("Masukan No Nik: "))

    # No Nik harus benar agar terditek
    if no_nik == ktp_nik:
        input_nominal = int(input("Masukan Nominal: "))
        jumblah_tabungan += input_nominal
        print(" ")
        print(f"Uang Nominal sebesar Rp.{input_nominal:,} berhasil masuk rekening")
        break
    else:
        print("Maaf no nik anda tidak terdaftar")
        break