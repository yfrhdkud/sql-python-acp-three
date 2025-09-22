import sqlite3 as sql
import pandas as pd

database = "database.sqlite"

conn =  sql.connect(database)

tables = pd.read_sql(
    """SELECT * FROM sqlite_master WHERE type = 'table';""",
    conn
)

matchs = pd.read_sql(
    """SELECT * FROM Match;""",conn
)

Countries = pd.read_sql(
    """
    SELECT Country_Name, COUNT(Player_Id) AS Total_Players
    FROM Player
    GROUP BY Country_Name
    ORDER BY Total_Players DESC;
    """,conn
)

print(Countries)

avarage_sum = pd.read_sql(
    """
    SELECT AVG(Extra_Runs) AS Average_Extra
    FROM Extra_Runs
    """,conn
)

print(avarage_sum)