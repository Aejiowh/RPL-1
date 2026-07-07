Berikut adalah file `README.md` yang disusun secara terstruktur, informatif, dan mudah dibaca untuk merepresentasikan kode program Algoritma Genetika Anda.

# Pencarian Kata Kamus Bahasa Bugis - Indonesia Menggunakan Algoritma Genetika

Program ini merupakan implementasi **Algoritma Genetika (Genetic Algorithm - GA)** untuk mensimulasikan pencarian atau pencocokan kata berbasis karakter (string matching). Studi kasus yang digunakan adalah pencarian kosakata dari **Bahasa Bugis** ke **Bahasa Indonesia**.

Program ini dibuat untuk memenuhi tugas mata kuliah **Implementasi Algoritma Evolusioner**, dengan keunggulan fitur *step-by-step execution* yang memudahkan proses pembuatan laporan atau pengambilan tangkapan layar (*screenshot*) perhitungan manual.

## 📌 Komponen & Parameter Algoritma Genetika

Program dirancang menggunakan pemodelan GA standar sebagai berikut:

### 1. Desain Komponen GA

* **Kromosom / Individu**: Berupa string acak dengan susunan karakter alfabet huruf kecil (`a-z`) sepanjang kata target.
* **Fungsi Fitness**: Dihitung berdasarkan rasio kecocokan karakter pada posisi posisi yang sama antara kromosom dan kata target.

$$Fitness = \frac{\text{Jumlah Karakter Cocok}}{\text{Panjang Kata}}$$

*Nilai fitness berkisar antara 0.0000 (tidak ada kecocokan) hingga 1.0000 (solusi sempurna/identik).*
* **Seleksi**: Menggunakan metode **Roulette Wheel Selection** (proporsional berdasarkan nilai fitness).
* **Crossover**: Menggunakan metode **Single-Point Crossover** (persilangan satu titik acak).
* **Mutasi**: Menggunakan metode **Random Character Mutation** (mengganti gen/karakter acak dengan karakter `a-z` lainnya).

### 2. Parameter Nilai (Hyperparameters)

| Parameter | Nilai Default | Keterangan |
| --- | --- | --- |
| **Genes** | `a-z` | Himpunan karakter yang mungkin terbentuk |
| **Population Size ($N$)** | `20` | Jumlah individu dalam satu generasi (Diatur `20` agar cepat konvergen, direkomendasikan `4` untuk hitungan manual laporan) |
| **Crossover Rate ($P_c$)** | `0.7` | Probabilitas terjadinya persilangan ($70\%$) |
| **Mutation Rate ($P_m$)** | `0.1` | Probabilitas terjadinya mutasi pada setiap gen ($10\%$) |
| **Max Generation** | `300` | Batas maksimum perulangan generasi |

## 📂 Dataset Kamus Internal

Program ini membawa contoh dataset lokal Bahasa Bugis yang menjadi target pencarian:

| No | Kata (Bugis) | Arti (Indonesia) |
| --- | --- | --- |
| 1 | aga | apa |
| 2 | kareba | kabar |
| 3 | macca | pintar |
| 4 | magello | bagus/cantik |
| 5 | pada | sama |
| 6 | maega | banyak |
| 7 | melau | minta |
| 8 | nasaba | sebab |
| 9 | sulesana | bijaksana |
| 10 | sipatokkong | saling mendukung |

## 🚀 Cara Menjalankan Program

### Prasyarat

* Pastikan Anda sudah menginstal **Python 3.x** di komputer Anda.
* Program ini hanya menggunakan pustaka bawaan (*built-in libraries*) seperti `random` dan `string`, sehingga **tidak memerlukan instalasi `pip` tambahan**.

### Langkah Eksekusi

1. Simpan kode program ke dalam file dengan nama `main.py` (atau nama lain pilihan Anda).
2. Buka terminal/command prompt di direktori tempat file tersebut disimpan.
3. Jalankan perintah berikut:
```bash
python main.py

```

## 🕹️ Panduan Penggunaan Menu Aplikasi

Ketika program dijalankan, Anda akan dihadapkan pada menu interaktif (1-10). Alur eksekusi dibagi menjadi dua mode utama:

### Mode 1: Eksekusi Otomatis (Full Run)

Sangat cocok jika Anda hanya ingin melihat apakah algoritma berhasil menemukan kata target dan pada generasi ke berapa kata itu ditemukan.

* **Langkah**: Pilih **Menu 2** (Tentukan kata target) $\rightarrow$ Pilih **Menu 3** (Jalankan GA secara Full).

### Mode 2: Eksekusi Bertahap (Step-by-Step / Laporan Manual)

Sangat cocok untuk kebutuhan akademis seperti melihat detail perhitungan probabilitas roulette, titik potong crossover, posisi mutasi gen, dan untuk kebutuhan *screenshot* laporan.

* **Langkah Berurutan**:
1. **Menu 2**: Pilih Kata Target (Menginisialisasi Generasi ke-0 secara acak).
2. **Menu 4**: Tampilkan Populasi Saat Ini.
3. **Menu 5**: Hitung & Tampilkan detail perbandingan bit/karakter Fitness.
4. **Menu 6**: Jalankan Seleksi Roulette Wheel (Menampilkan tabel kumulatif dan hasil undian bilangan acak $r$).
5. **Menu 7**: Jalankan Crossover (Menampilkan titik potong indeks dan hasil penggabungan anak).
6. **Menu 8**: Jalankan Mutasi (Menampilkan karakter apa saja yang berubah berdasarkan nilai $r < P_m$).
7. **Menu 9**: Evaluasi Generasi Baru (Mengunci hasil mutasi menjadi populasi utama generasi berikutnya).
8. Ulangi kembali ke **Menu 4 atau 5** untuk naik ke generasi selanjutnya secara manual.

## 💻 Contoh Tampilan Log Struktur Output

**Log Seleksi Roulette (Menu 6):**

--- PROSES SELEKSI ROULETTE WHEEL ---
Individu       Fitness   Probabilitas   Kumulatif   
abcde          0.2000    0.4000         0.4000      
axgze          0.4000    0.6000         1.0000      

Hasil undian bilangan acak (r) dan induk yang terpilih:
  Undian ke-1: r = 0.3120  ->  Terpilih = 'abcde'

Log Crossover (Menu 7):**

Pasangan Induk 1: 'abcde' & 'axgze'  (r = 0.4520)
  -> Crossover TERJADI pada titik potong indeks ke-2
     Induk1 : ab | cde
     Induk2 : ax | gze
     Anak1  = 'ab' + 'gze' = 'abgze'
     Anak2  = 'ax' + 'cde' = 'axcde'
