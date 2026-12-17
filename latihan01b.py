import pandas as pd

df = pd.read_csv("data/daftar_game.csv")

brainrot = df[df["brainrot"] == True]
total = brainrot["pemain"].max()
total_terbanyak = brainrot["pemain"].sum()

print(brainrot[["nama", "pemain"]].head(3))
print("Total pemain brainrot:", total_terbanyak)
print("Persen yang di nomor 1:", 100 * total / total_terbanyak)