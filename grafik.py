# Bikin 4 grafik, satu buat tiap pertanyaan. Hasilnya masuk ke folder grafik/

import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# 1. Siapin folder, warna, dan database sementara
folder = Path(__file__).parent
tujuan = folder / "grafik"
tujuan.mkdir(exist_ok=True)

BIRU, ABU, TINTA, PUDAR = "#2a78d6", "#b8b7b2", "#1f1f1d", "#6b6a66"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": TINTA,
    "axes.edgecolor": ABU, "axes.labelcolor": PUDAR,
    "xtick.color": PUDAR, "ytick.color": TINTA,
    "axes.spines.top": False, "axes.spines.right": False,
})

koneksi = sqlite3.connect(":memory:")
for tabel in ["daftar_game", "detail_game"]:
    pd.read_csv(folder / "data" / f"{tabel}.csv").to_sql(tabel, koneksi, index=False)


def angka(x, desimal=0):
    """1234.5 jadi 1.234,5 (format Indonesia)."""
    return f"{x:,.{desimal}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def batang(ax, label, nilai, warna, teks):
    """Grafik batang tidur, angkanya ditulis di ujung batang."""
    ax.barh(label, nilai, color=warna, height=0.62)
    for posisi, (n, t) in enumerate(zip(nilai, teks)):
        ax.annotate(t, (n, posisi), xytext=(6, 0), textcoords="offset points", va="center")
    ax.invert_yaxis()
    ax.set_xlim(0, max(nilai) * 1.22)
    ax.xaxis.set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0)


def simpan(fig, nama, judul, catatan):
    fig.suptitle(judul, x=0.02, ha="left", fontsize=14, fontweight="bold")
    fig.text(0.02, 0.02, catatan, fontsize=9, color=PUDAR)
    fig.tight_layout(rect=(0, 0.06, 1, 0.97))
    fig.savefig(tujuan / nama, dpi=150, facecolor="white")
    plt.close(fig)


SUMBER = "Sumber: Rolimons dan Roblox, 16 Desember 2026."

# 2. Pertanyaan 1: pemain per genre
genre = pd.read_sql("""
    SELECT e.genre, SUM(d.pemain) AS total_pemain
    FROM daftar_game d
    JOIN detail_game e ON d.place_id = e.place_id
    WHERE e.top_500 = 1
    GROUP BY e.genre
    ORDER BY total_pemain DESC
    LIMIT 8
""", koneksi)
fig, ax = plt.subplots(figsize=(9, 5))
batang(ax, genre["genre"], genre["total_pemain"], [BIRU] + [ABU] * 7,
       [angka(n) for n in genre["total_pemain"]])
simpan(fig, "1_genre.png", "Simulation punya pemain paling banyak",
       f"Pemain aktif per genre, 8 genre teratas dari 461 game. {SUMBER}")

# 3. Pertanyaan 2: brainrot lawan game lain
df = pd.read_sql("SELECT brainrot, pemain FROM daftar_game", koneksi)
median = df.groupby("brainrot")["pemain"].median()
persen = df.groupby("brainrot")["pemain"].agg(lambda p: 100 * (p >= 1000).mean())
nama = ["Brainrot", "Game lain"]
fig, (kiri, kanan) = plt.subplots(1, 2, figsize=(9, 3.4))
batang(kiri, nama, [median[1], median[0]], [BIRU, ABU], [angka(median[1]), angka(median[0])])
kiri.set_title("Median pemain per game", loc="left", fontsize=11, color=PUDAR)
batang(kanan, nama, [persen[1], persen[0]], [BIRU, ABU],
       [angka(persen[1], 1) + "%", angka(persen[0], 1) + "%"])
kanan.set_title("Game dengan 1.000+ pemain", loc="left", fontsize=11, color=PUDAR)
simpan(fig, "2_brainrot_vs_lain.png", "Game brainrot umumnya lebih sepi dari game lain",
       f"240 game brainrot dan 8.000 game lain. {SUMBER}")

# 4. Pertanyaan 3: jumlah pemain lawan persen like
like = pd.read_sql("""
    SELECT d.pemain, 100.0 * e.suka / (e.suka + e.nggak_suka) AS persen_like
    FROM daftar_game d
    JOIN detail_game e ON d.place_id = e.place_id
    WHERE e.top_500 = 1
""", koneksi)
fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(like["pemain"], like["persen_like"], s=34, color=BIRU, alpha=0.55,
           edgecolor="white", linewidth=0.6)
ax.set_xscale("log")
ax.set_xticks([3000, 10000, 100000, 1000000], ["3 ribu", "10 ribu", "100 ribu", "1 juta"])
ax.minorticks_off()
ax.set_ylim(35, 102)
ax.set_yticks([40, 60, 80, 100], ["40%", "60%", "80%", "100%"])
ax.grid(axis="y", color="#e8e7e3", linewidth=0.8)
ax.set_axisbelow(True)
ax.set_xlabel("Pemain aktif (skala log)")
ax.set_ylabel("Persen like")
korelasi = like["pemain"].rank().corr(like["persen_like"].rank())
simpan(fig, "3_rame_vs_like.png", "Game rame belum tentu lebih disukai",
       f"461 game teratas, satu titik satu game. Korelasi Spearman {angka(korelasi, 2)}. {SUMBER}")

# 5. Pertanyaan 4: pemain brainrot numpuk di mana
br = df[df["brainrot"] == 1]["pemain"].sort_values(ascending=False)
bagian = [100 * br.iloc[0] / br.sum(), 100 * br.iloc[1:].sum() / br.sum()]
fig, ax = plt.subplots(figsize=(9, 3.2))
batang(ax, ["Steal a Brainrot", "239 game brainrot lain"], bagian, [BIRU, ABU],
       [angka(b, 1) + "%" for b in bagian])
simpan(fig, "4_steal_a_brainrot.png", "4 dari 5 pemain brainrot main Steal a Brainrot",
       f"Porsi dari {angka(br.sum())} pemain game brainrot. {SUMBER}")

print("Selesai, grafiknya ada di folder grafik/")
print("Korelasi Spearman:", round(korelasi, 3))
