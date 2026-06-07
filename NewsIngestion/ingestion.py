#Import All Libraries
import requests
import logging
from bs4 import BeautifulSoup
import pandas as pd

#Declare the RSS Feed Links
rss_links = ["https://economictimes.indiatimes.com/markets/stocks/rssfeeds/2146842.cms",
             "https://www.livemint.com/rss/markets"
             ]

#Create a function to fetch details from the RSS Feed
def fetch_rss_feed(rss_feed_links):
    print("fetch_rss_feed called")

    # Set the log level and message format
    logging.basicConfig(filename="../Logs/errors.log",
                        format='%(asctime)s %(levelname)s: %(message)s',
                        filemode='a',  # Append Instead Of Overwrite
                        level=logging.INFO
                        )

    # Create a logger object that can be used to write the log messages
    logger = logging.getLogger(__name__)

    # Declare a list variable to store the article details
    articles = []

    #For loop to iterate through the data
    for links in rss_links:
        #Fetch the response using the .get() method
        response = requests.get(links, timeout = 10)

        # Declare variables to see what the response status is
        # Track both the status code and the response description/reason
        status_code = response.status_code
        status_code_description = response.reason

        #Check the status code and execute accordingly
        if status_code == 200:
            logger.info(f"Request successful: Link: {links}, Status Code: {status_code}, Reason: {status_code_description}")

            #Check if the response is in json or format
            if "application/json" in response.headers.get("Content-Type"):
                # Store the entire json response
                rss_data = response.json() #---> Future Functionality
            else:
                # Store the entire text response
                rss_data = response.text

                #Parsing the RSS_Data
                soup = BeautifulSoup(rss_data, "lxml-xml")

                #For loop to iterate through the articles
                for item in soup.find_all("item"):
                    article = {
                        'ID': item.find("guid").text,
                        "Title": item.find("title").text,
                        "Link": item.find('link').text,
                        'Description': item.find("description").text,
                        "Timestamp": item.find("pubDate").text
                    }

                    #Append the results to the articles list
                    articles.append(article)

            #Convert the articles list into a dataframe
            articles_dataframe = pd.DataFrame(articles)

            #Extract the unique ID from the link that has been captured in the ID column and add a new column to the DataFrame with the unique IDs for each entry
            articles_dataframe['unique_id'] = articles_dataframe['ID'].str.extract(r'(\d+)\.[a-z]+$')

            #Drop the ID column as we now have a unique_id column
            articles_dataframe = articles_dataframe.drop('ID', axis = 1)

            #Rename the unique_id column to ID
            articles_dataframe.rename(columns = {'unique_id': 'ID'}, inplace = True)

            #Concatenate the Title and Description columns to create a new column called "Summary"
            articles_dataframe['Summary'] = articles_dataframe['Title'].astype(str) + " " + articles_dataframe['Description'].astype(str)

            #Convert the summary column values to lower case
            articles_dataframe['Summary'] = articles_dataframe['Summary'].str.lower()

            #Remove special characters in the summary column
            articles_dataframe['Summary'] = articles_dataframe['Summary'].str.replace(r'[^a-zA-Z0-9 ]', '', regex=True)
        else:
            logger.error(f"Request unsuccessful: Link: {links}, Status Code: {status_code}, Reason: {status_code_description}")

    #Return the articles list
    return articles_dataframe

