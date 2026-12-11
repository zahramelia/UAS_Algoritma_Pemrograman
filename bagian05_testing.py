# Pengujian Program Pengolahan Nilai Siswa

# Pengujian 1: Kondisi Normal
nilai_siswa = [29, 23, 9, 6, 26, 7, 25, 12, 11, 18]

print("PENGUJIAN 1: KONDISI NORMAL")
print("Daftar Nilai:", nilai_siswa)

jumlah_nilai = sum(nilai_siswa)
banyak_siswa = len(nilai_siswa)
rata_rata = jumlah_nilai / banyak_siswa

print("Jumlah Nilai:", jumlah_nilai)
print("Banyak Siswa:", banyak_siswa)
print("Rata-rata:", rata_rata)
print("Nilai Tertinggi:", max(nilai_siswa))
print("Nilai Terendah:", min(nilai_siswa))

# Pengujian 2: Penambahan Data
print("\nPENGUJIAN 2: PENAMBAHAN DATA")

nilai_uji = [29, 23, 9, 6, 26, 7, 25, 12, 11, 18]

nilai_uji.append(20)

print("Daftar Nilai Setelah Ditambahkan:", nilai_uji)
print("Jumlah Data:", len(nilai_uji))

# Pengujian 3: Penghapusan Data
print("\nPENGUJIAN 3: PENGHAPUSAN DATA")

nilai_uji = [29, 23, 9, 6, 26, 7, 25, 12, 11, 18]

nilai_uji.remove(6)

print("Daftar Nilai Setelah Dihapus:", nilai_uji)
print("Jumlah Data:", len(nilai_uji))

# Pengujian 4: Batas Data
print("\nPENGUJIAN 4: BATAS DATA")

import statistics

nilai_uji = [10, 20]

print("Daftar Nilai:", nilai_uji)
print("Jumlah Data:", len(nilai_uji))
print("Median:", statistics.median(nilai_uji))

# Pengujian 5: Input Tidak Valid
print("\nPENGUJIAN 5: INPUT TIDAK VALID")

nilai_uji = [10, 20, "abc", 30]

print("Daftar Nilai:", nilai_uji)

try:
    jumlah_nilai = sum(nilai_uji)
    print("Jumlah Nilai:", jumlah_nilai)

except TypeError:
    print("Terjadi kesalahan: Data nilai harus berupa angka.")

    # Contoh Bug: Perbaikan Kesalahan Menghitung Rata-rata

nilai_uji = [10, 20, 30]

jumlah_nilai = sum(nilai_uji)
banyak_data = len(nilai_uji)

# Kode yang sudah diperbaiki
rata_rata = jumlah_nilai / banyak_data

print("\nPENGUJIAN BUG SETELAH PERBAIKAN")
print("Jumlah Nilai:", jumlah_nilai)
print("Banyak Data:", banyak_data)
print("Rata-rata:", rata_rata)