# LAPORAN DEBUGGING, TRACING, DAN TESTING PROGRAM

## 1. Identitas Program

Nama Program: Pengolahan Nilai Ulangan Matematika Siswa

Nama File Program: bagian01_list.py

Bahasa Pemrograman: Python

## 2. Tujuan Pengujian

Pengujian program dilakukan untuk memastikan bahwa program pengolahan nilai ulangan matematika siswa dapat berjalan sesuai dengan fungsi yang diharapkan. Pengujian ini mencakup kondisi normal, penambahan data, penghapusan data, batas data, dan input tidak valid.

Pengujian juga bertujuan untuk menemukan kesalahan pada program serta mengetahui cara memperbaikinya.

## 3. Tabel Hasil Pengujian

| No. | Jenis Pengujian | Input | Hasil yang Diharapkan | Hasil Aktual | Status |
|---|---|---|---|---|---|
| 1 | Kondisi normal | 10 data nilai | Jumlah 166 dan rata-rata 16,6 | Jumlah 166 dan rata-rata 16,6 | PASS |
| 2 | Penambahan data | Menambahkan nilai 20 | Jumlah data menjadi 11 | Jumlah data menjadi 11 | PASS |
| 3 | Penghapusan data | Menghapus nilai 6 | Jumlah data menjadi 9 | Jumlah data menjadi 9 | PASS |
| 4 | Batas data | Data [10, 20] | Median 15,0 | Median 15,0 | PASS |
| 5 | Input tidak valid | Data [10, 20, "abc", 30] | Menampilkan pesan kesalahan | Pesan kesalahan ditampilkan | PASS |

## 4. Tabel Tracing Program

Tracing dilakukan untuk mengetahui perubahan nilai variabel ketika program menambahkan data nilai baru ke dalam list.

Potongan program yang ditelusuri:

```python
nilai_uji = [29, 23, 9, 6, 26, 7, 25, 12, 11, 18]
nilai_uji.append(20)
jumlah_data = len(nilai_uji)
```

Tabel perubahan variabel:

| Langkah | Perintah | Nilai Variabel |
|---|---|---|
| 1 | Membuat list | nilai_uji = [29, 23, 9, 6, 26, 7, 25, 12, 11, 18] |
| 2 | Menjalankan append(20) | nilai_uji = [29, 23, 9, 6, 26, 7, 25, 12, 11, 18, 20] |
| 3 | Menghitung len(nilai_uji) | jumlah_data = 11 |

Berdasarkan tracing tersebut, fungsi append(20) berhasil menambahkan satu data baru ke dalam list. Jumlah data yang awalnya 10 berubah menjadi 11.

## 5. Debugging dan Perbaikan Bug

### 5.1 Kesalahan yang Ditemukan

Pada pengujian program, ditemukan kesalahan dalam perhitungan rata-rata nilai siswa. Kesalahan terjadi karena rumus pembagian menggunakan jumlah data dikurangi satu.

### 5.2 Penyebab Kesalahan

Kode yang salah:

```python
rata_rata = jumlah_nilai / (banyak_data - 1)
```

Penggunaan `banyak_data - 1` menyebabkan jumlah pembagi tidak sesuai dengan banyaknya data yang tersedia.

### 5.3 Perbaikan Kesalahan

Kode setelah diperbaiki:

```python
rata_rata = jumlah_nilai / banyak_data
```

### 5.4 Hasil Sebelum dan Sesudah Perbaikan

| Keterangan | Hasil |
|---|---:|
| Jumlah nilai | 60 |
| Banyak data | 3 |
| Rata-rata sebelum perbaikan | 30,0 |
| Rata-rata setelah perbaikan | 20,0 |

### 5.5 Kesimpulan Debugging

Setelah dilakukan perbaikan, perhitungan rata-rata menghasilkan nilai yang benar, yaitu 20,0. Dengan demikian, kesalahan pada rumus perhitungan rata-rata berhasil diperbaiki dan program dapat menghasilkan perhitungan yang sesuai.