
# Program Pengolahan Data Nilai Siswa Menggunakan Dictionary

# Membuat dictionary berisi nama dan nilai siswa
data_siswa = {
    "Andi": 85,
    "Budi": 90,
    "Citra": 78,
    "Dina": 88,
    "Eka": 95
}

# Menampilkan seluruh data siswa
print("Data Nilai Siswa:")
print(data_siswa)

# Menambahkan data siswa baru
data_siswa["Fani"] = 92

# Menampilkan data setelah penambahan
print("\nData Setelah Ditambahkan:")
print(data_siswa)

# Mengubah nilai Budi dari 90 menjadi 95
data_siswa["Budi"] = 95

# Menampilkan data setelah perubahan
print("\nData Setelah Nilai Diubah:")
print(data_siswa)

# Menghapus data siswa bernama Citra
data_siswa.pop("Citra")

# Menampilkan data setelah penghapusan
print("\nData Setelah Citra Dihapus:")
print(data_siswa)

# Mencari nilai siswa berdasarkan nama
nama_dicari = "Andi"

if nama_dicari in data_siswa:
    print("\nData Siswa yang Dicari:")
    print("Nama:", nama_dicari)
    print("Nilai:", data_siswa[nama_dicari])
else:
    print("\nData siswa tidak ditemukan.")

# Menampilkan seluruh data siswa menggunakan perulangan
print("\nDaftar Nilai Seluruh Siswa:")

for nama, nilai in data_siswa.items():
    print("Nama:", nama, "| Nilai:", nilai)
