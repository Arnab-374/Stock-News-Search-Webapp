#Import all libraries
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from Database import database
import pandas as pd

def search_keyword(search_parameter):
    try:
        #Connect the engine to the database with a connection object
        with database.engine.connect() as connection:
            with connection.begin():
                #Use pandas read_sql() method to fetch the articles from the database
                connection_result = pd.read_sql("SELECT * FROM articles", connection)
    finally:
        #Dispose of all connections held by the engine
        database.engine.dispose()

    #Convert the search parameter to lowercase for better comparison
    search_parameter = search_parameter.lower()

    #Initiatize the TF-IDF Vectorizer
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 1), analyzer='word')

    #Create a TF-IDF Matrix
    tfidf_matrix = vectorizer.fit_transform(connection_result['Summary'])

    #Create the vector for the search parameter
    search_parameter_vector = vectorizer.transform([search_parameter])

    #Calculate cosine similarity scores
    cosine_similarity_scores = cosine_similarity(search_parameter_vector, tfidf_matrix)

    #Add the similarity scores to the dataframe after converting the result of cosine similarity function into a 1D array
    connection_result['similarity_scores'] = cosine_similarity_scores.flatten()

    #Convert the timestamp to datetime format
    connection_result['Timestamp'] = pd.to_datetime(connection_result['Timestamp'])

    #Sort the articles - newest to oldest using the timestamp column
    connection_result.sort_values('Timestamp', ascending=False, inplace=True)

    #Reset the index
    connection_result.reset_index(drop=True, inplace=True)

    #Filter for the rows which have > 0.0 cosine similarity score
    search_result = connection_result[connection_result['similarity_scores'] > 0.0]

    return search_result







