import pandas as pd
df = pd.read_csv("data/daftar_game.csv")

hasil = df.groupby("brainrot")["pemain"].agg(["min", "max","count", "mean", "median"])
print(hasil)