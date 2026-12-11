# Program Pengolahan Teks Pembelajaran Matematika

# Menyimpan teks ke dalam variabel
teks = "Saya senang belajar matematika karena matematika menyenangkan"

# Menampilkan teks asli
print("Teks Asli:")
print(teks)

# Menghitung jumlah karakter dalam teks
print("\nJumlah karakter:", len(teks))

# Mengubah seluruh huruf menjadi huruf kecil
teks_kecil = teks.lower()

# Mengubah seluruh huruf menjadi huruf kapital
teks_besar = teks.upper()

# Menampilkan hasil perubahan
print("\nTeks dalam Huruf Kecil:")
print(teks_kecil)

print("\nTeks dalam Huruf Kapital:")
print(teks_besar)

# Mengganti kata matematika menjadi pelajaran matematika
teks_ganti = teks.replace("matematika", "pelajaran matematika")

# Menampilkan hasil penggantian kata
print("\nTeks Setelah Mengganti Kata:")
print(teks_ganti)

# Memisahkan teks menjadi beberapa kata
daftar_kata = teks.split()

# Menampilkan hasil pemisahan teks
print("\nHasil Pemisahan Kata:")
print(daftar_kata)

# Menghitung jumlah kata
print("Jumlah kata:", len(daftar_kata))

# Mencari posisi kata matematika dalam teks
posisi_kata = teks.find("matematika")

# Menampilkan posisi kata
print("\nPosisi Kata Matematika:")
print("Kata matematika ditemukan pada indeks:", posisi_kata)