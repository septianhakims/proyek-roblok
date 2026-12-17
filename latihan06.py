import pandas as pd

df = pd.read_csv("data/daftar_game.csv")

brainrot = df[df["brainrot"] == 1]
urut = brainrot.sort_values("pemain", ascending=False)
print(urut[["nama", "pemain"]].head(5))
