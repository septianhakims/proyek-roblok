import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
WITH data_like AS (
    SELECT
        d.pemain,
        100.0 * e.suka / (e.suka + e.nggak_suka) AS persen_like
    FROM daftar_game d
    JOIN detail_game e ON d.place_id = e.place_id
    WHERE e.top_500 = 1
)
SELECT
    CASE
        WHEN pemain >= 50000 THEN '1. 50.000 ke atas'
        WHEN pemain >= 10000 THEN '2. 10.000 - 49.999'
        WHEN pemain >= 5000 THEN '3. 5.000 - 9.999'
        ELSE '4. di bawah 5.000'
    END AS kelompok,
    COUNT(*) AS jumlah_game,
    ROUND(AVG(persen_like), 1) AS rata_rata_like,
    ROUND(MIN(persen_like), 1) AS like_terendah,
    ROUND(MAX(persen_like), 1) AS like_tertinggi
FROM data_like
GROUP BY kelompok
ORDER BY kelompok
"""

print(pd.read_sql(query, koneksi).to_string(index=False))
koneksi.close()
