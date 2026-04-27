import sqlite3
import pandas as pd
conn = sqlite3.connect("ventes.db")
df = pd.read_sql_query("SELECT * FROM ventes", conn)
df.to_csv("ventes.csv", index=False)
print("Export terminé")