print("load_into_database.py started")

#Import all libraries
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from Database import database
from NewsIngestion.ingestion import fetch_rss_feed,rss_links

# Fetch ingestion.py script call the function to fetch the data
article_data = fetch_rss_feed(rss_links)

try:
    #Connect the engine to the database with a connection object
    with database.engine.connect() as connection:
        with connection.begin():
            #Create a table with three columns Title, Link and Timestamp if it does not exist already
            connection.execute(database.text("CREATE TABLE IF NOT EXISTS articles (ID TEXT, Title VARCHAR(255), Link TEXT, Description TEXT, Timestamp DATETIME, Summary TEXT)"))

            #Use the to_sql method to insert the entire dataframe into the database table
            article_data.to_sql('articles', con=connection, if_exists='append', index=False)

            #Remove the duplicates using the ID column and identifying the oldest entry into the table based on the rowid
            connection.execute(database.text("""DELETE FROM articles WHERE rowid NOT IN (SELECT MIN(rowid) FROM articles GROUP BY ID)"""))
finally:
    #Dispose of all connections held by the engine
    print("Database connection closed")



