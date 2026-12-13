# Netflix Content Trends Analysis

In this project I cleaned the Netflix Movies and TV Shows dataset and used SQL to look at how Netflix content has changed over the years. I used Python and SQL.

## Data
The dataset is from Kaggle (netflix_titles.csv). It has 8,807 titles and 12 columns. Some columns had a lot of missing values: director (2,634), country (831), cast (825), date added (10), rating (4) and duration (3).

## What I did
I read the file with pandas and cleaned it. I removed duplicates and filled the empty director, cast, country and rating cells with "Unknown". The date_added column was plain text, so I changed it to a real date and took out the year. A title can have many countries, so I kept only the first one. I also pulled the number out of the duration column (for example, 90 min became 90).

Each title can also have many genres, so I made a separate table where every genre gets its own row. Then I saved everything in a SQLite database and used SQL to answer some questions about type, year, country and genre.

## Dashboard
I made an interactive dashboard in Tableau Public: https://public.tableau.com/views/NetflixContentTrends_17971717822180/NetflixContentTrends?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

## What I found
- Out of 8,807 titles, 6,131 are movies (about 70%) and 2,676 are TV shows (about 30%).
- Not many titles were added before 2015. The most were added in 2019 (2,016 titles), then 2020 (1,879). The number for 2021 looks lower (1,498), but I think the data stops in the middle of that year.
- The United States has the most titles (3,211), then India (1,008) and the United Kingdom (628).
- The biggest genres are International Movies (2,752), Dramas (2,427) and Comedies (1,674).

## Things to note
- I counted each title only under its first country. 831 titles have no country, so I marked them as Unknown.
- A title with more than one genre is counted in each of its genres, so the genre numbers add up to more than 8,807.

## Problems I faced
Python could not find the csv file at first because my script and the file were in different folders. I moved them into one folder and it worked.

## Tools
Python, pandas, SQLite, SQL (GROUP BY, ORDER BY, LIMIT)

## How to run
1. Download netflix_titles.csv from Kaggle and keep it in the same folder as the script.
2. Install pandas with `pip install pandas`.
3. Run `python netflix_simple.py`.

## What I want to do next
I want to make a dashboard from the clean csv file and also look at ratings and movie length over time.
