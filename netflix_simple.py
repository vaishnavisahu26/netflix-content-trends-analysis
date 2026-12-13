import pandas as pd                 
import sqlite3
from pathlib import Path     
folder = Path(__file__).parent
df = pd.read_excel(folder / 'netflix_titles.xlsx')   

print('Rows, columns:', df.shape)
print('\nMissing values per column:')
print(df.isna().sum())       

df = df.drop_duplicates()

for col in ['director', 'cast', 'country', 'rating']:
    df[col] = df[col].fillna('Unknown')

df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), format='%B %d, %Y', errors='coerce')
df['year_added'] = df['date_added'].dt.year.astype('Int64')
df['date_added'] = df['date_added'].dt.strftime('%Y-%m-%d')

df['primary_country'] = df['country'].str.split(',').str[0].str.strip()

df['duration_value'] = df['duration'].str.extract(r'(\d+)')[0].astype(float)

genres = df[['show_id', 'listed_in']].copy()
genres['genre'] = genres['listed_in'].str.split(',')
genres = genres.explode('genre')
genres['genre'] = genres['genre'].str.strip()
genres = genres[['show_id', 'genre']]

conn = sqlite3.connect(folder / 'netflix.db')
df.to_sql('titles', conn, if_exists='replace', index=False)
genres.to_sql('title_genres', conn, if_exists='replace', index=False)
df.to_csv(folder / 'netflix_clean.csv', index=False)
print('Done. Clean rows:', len(df))




def run(title, sql):
    print('\n' + title)
    print(pd.read_sql_query(sql, conn).to_string(index=False))

run('Movies vs TV Shows', '''
    SELECT type, COUNT(*) AS titles
    FROM titles
    GROUP BY type
''')

run('Titles added per year', '''
    SELECT year_added, COUNT(*) AS titles
    FROM titles
    WHERE year_added IS NOT NULL
    GROUP BY year_added
    ORDER BY year_added
''')

run('Top 10 countries', '''
    SELECT primary_country, COUNT(*) AS titles
    FROM titles
    WHERE primary_country <> 'Unknown'
    GROUP BY primary_country
    ORDER BY titles DESC
    LIMIT 10
''')

run('Top 10 genres', '''
    SELECT genre, COUNT(*) AS titles
    FROM title_genres
    GROUP BY genre
    ORDER BY titles DESC
    LIMIT 10
''')

conn.close()