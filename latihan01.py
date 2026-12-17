import pandas as pd

df = pd.read_csv("data/daftar_game.csv")

steal_an_egg = df[df["nama"] == "Steal An Egg"]
total = df["pemain"].sum()
pemain_egg = steal_an_egg["pemain"].sum()

print(steal_an_egg[["nama", "pemain"]].head(3))
print("Total pemain steal an egg:", total)
print("Persen yang di nomor 1:", 100 * pemain_egg / total)