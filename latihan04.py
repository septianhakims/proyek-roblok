import pandas as pd
df = pd.read_csv("data/daftar_game.csv")

hasil = df.groupby("brainrot")["pemain"].median()

print("median brainrot:", hasil)