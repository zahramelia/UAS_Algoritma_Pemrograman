
# Program Pengolahan Nilai Ulangan Matematika Siswa

# Menyimpan 10 data nilai siswa ke dalam list
nilai_siswa = [29, 23, 9, 6, 26, 7, 25, 5, 12, 11]

# Menampilkan seluruh data nilai
print("Daftar Nilai Siswa:")
print(nilai_siswa)

# Menambahkan satu nilai siswa baru
nilai_siswa.append(18)

# Menampilkan daftar nilai setelah penambahan
print("\nDaftar Nilai Setelah Ditambahkan:")
print(nilai_siswa)

# Menghapus nilai 5 dari daftar
nilai_siswa.remove(5)

# Menampilkan daftar nilai setelah penghapusan
print("\nDaftar Nilai Setelah Dihapus:")
print(nilai_siswa)

# Mengurutkan nilai dari yang terkecil ke terbesar
nilai_siswa.sort()

# Menampilkan daftar nilai setelah diurutkan
print("\nDaftar Nilai Setelah Diurutkan:")
print(nilai_siswa)

# Mengakses nilai berdasarkan indeks
print("\nNilai pada indeks ke-0:", nilai_siswa[0])

# Menghitung jumlah seluruh nilai
jumlah_nilai = sum(nilai_siswa)

# Menghitung banyaknya data
banyak_siswa = len(nilai_siswa)

# Menghitung rata-rata nilai
rata_rata = jumlah_nilai / banyak_siswa

# Menghitung nilai tertinggi dan terendah
nilai_tertinggi = max(nilai_siswa)
nilai_terendah = min(nilai_siswa)

# Menghitung median
import statistics
median_nilai = statistics.median(nilai_siswa)

# Menampilkan hasil statistik
print("\nStatistik Nilai Siswa:")
print("Jumlah seluruh nilai:", jumlah_nilai)
print("Banyak siswa:", banyak_siswa)
print("Rata-rata nilai:", rata_rata)
print("Nilai tertinggi:", nilai_tertinggi)
print("Nilai terendah:", nilai_terendah)
print("Median:", median_nilai)
