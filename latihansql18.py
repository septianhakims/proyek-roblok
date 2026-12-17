import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT genre, COUNT(*) AS jumlah_game
FROM detail_game
WHERE top_500 = 1
GROUP BY genre
ORDER BY jumlah_game DESC
LIMIT 5
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
