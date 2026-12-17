# Game Brainrot di Roblox: Beneran Laku, atau Cuma Satu yang Meledak?

Analisis 8.240 game Roblox pakai Python dan SQL, buat ngecek apakah game berjudul "brainrot" memang ramai atau cuma terangkat oleh satu game.

**Jawabannya: cuma satu yang meledak.** Dari 240 game brainrot, 79,2% pemainnya ada di Steal a Brainrot. Game brainrot pada umumnya malah lebih sepi dari game lain.

## Temuan

### 1. Game brainrot umumnya lebih sepi dari game lain

Median pemain game brainrot cuma 9 orang, sedangkan game lain 34. Game brainrot yang punya 1.000 pemain atau lebih cuma 2,9%, sedangkan game lain 11,6%.

![Median pemain dan porsi game ramai, brainrot dibanding game lain](grafik/2_brainrot_vs_lain.png)

### 2. Hampir semua pemain brainrot ada di satu game

Steal a Brainrot punya 103.747 pemain, sekitar 24 kali lipat game brainrot di urutan kedua. Tanpa game ini, rata-rata pemain game brainrot turun dari 545 ke 114.

![Porsi pemain Steal a Brainrot](grafik/4_steal_a_brainrot.png)

### 3. Simulation jadi genre dengan pemain paling banyak

Simulation punya 2,5 juta pemain, sekitar 32% dari pemain di 461 game teratas yang dicek. RPG ada di urutan kedua, tapi 74% pemainnya berasal dari satu game, Anime Pixel Legends.

![Pemain aktif per genre](grafik/1_genre.png)

### 4. Game ramai belum tentu lebih disukai

Hubungan antara jumlah pemain dan persen like lemah (korelasi Spearman 0,10). Game dengan 50.000 pemain ke atas rata-rata dapat 91,0% like, dan yang di bawah 5.000 pemain dapat 86,9%.

![Jumlah pemain dibanding persen like](grafik/3_rame_vs_like.png)

## Data

| File | Isi | Sumber |
|---|---|---|
| `data/daftar_game.csv` | 8.240 game: nama dan jumlah pemain aktif | API Rolimons |
| `data/detail_game.csv` | 694 game: genre, like, dan dislike | API Roblox |

Game dihitung sebagai "brainrot" kalau judulnya mengandung kata itu.

## Batasan

- **Data cuma dari satu waktu**, 16 Desember 2026. Jumlah pemain bisa beda di jam atau hari lain.
- **Daftar Rolimons bukan semua game Roblox.**
- **44 dari 738 game nggak punya detail**, karena Roblox nggak memberikannya. Di 500 game teratas yang hilang 39 game, sekitar 4,9% dari pemainnya.
- **Genre dan like cuma dianalisis di game teratas**, jadi hasilnya belum tentu berlaku buat game yang sepi.

## Cara menjalankan

```
pip install pandas matplotlib requests
python grafik.py
```

`grafik.py` memakai data yang sudah ada di folder `data/`. Script `01_ambil_daftar.py` dan `02_ambil_detail.py` mengambil data baru dan menimpa data lama, jadi hasilnya akan berbeda dari angka di halaman ini.

## Isi folder

| File | Isi |
|---|---|
| `01_ambil_daftar.py`, `02_ambil_detail.py` | Ambil data dari API |
| `grafik.py` | Query SQL dan grafik |
| `latihan*.py` | Latihan pandas dan SQL selama ngerjain proyek ini |

**Alat:** Python, pandas, SQL (SQLite), matplotlib
