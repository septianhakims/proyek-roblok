import pandas as pd
df = pd.read_csv("data/daftar_game.csv")

brainrot = df[df["brainrot"] == 1]
lainnya = df[df["brainrot"] == 0]

print ("median brainrot:", brainrot["pemain"].median())
print ("median game lain:", lainnya["pemain"].median())