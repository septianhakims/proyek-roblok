import pandas as pd

df = pd.read_csv("data/daftar_game.csv")

brainrot = df[df["brainrot"] == True]
lainnya = df[df["brainrot"] == False]
tanpa_raja = brainrot[brainrot["nama"] != "Steal a Brainrot"]

print("Rata-rata brainrot:", brainrot["pemain"].mean())
print("Rata-rata tanpa raja:", tanpa_raja["pemain"].mean())
print("Rata-rata game lain:", lainnya["pemain"].mean())