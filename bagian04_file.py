# Program Membaca dan Mengolah File Nilai Siswa

# Membuka dan membaca file teks
try:
    with open("nilai_siswa.txt", "r") as file:
        data = file.readlines()

    # Menampilkan isi file
    print("Data Nilai Siswa:")
    for nilai in data:
        print(nilai.strip())

            # Mengubah data teks menjadi angka
    nilai_siswa = []

    for nilai in data:
        try:
            angka = int(nilai.strip())
            nilai_siswa.append(angka)
        except ValueError:
            print("Data tidak valid:", nilai)

    # Menghitung jumlah dan rata-rata
    jumlah_nilai = sum(nilai_siswa)
    rata_rata = jumlah_nilai / len(nilai_siswa)

    # Menampilkan hasil pengolahan
    print("\nHasil Pengolahan Nilai:")
    print("Jumlah seluruh nilai:", jumlah_nilai)
    print("Rata-rata nilai:", rata_rata)

        # Menyimpan hasil pengolahan ke file baru
    with open("hasil_nilai.txt", "w") as file:
        file.write("HASIL PENGOLAHAN NILAI SISWA\n")
        file.write("============================\n")
        file.write(f"Jumlah seluruh nilai: {jumlah_nilai}\n")
        file.write(f"Rata-rata nilai: {rata_rata}\n")

    print("\nHasil pengolahan berhasil disimpan ke hasil_nilai.txt")

except FileNotFoundError:
    print("File nilai_siswa.txt tidak ditemukan.")