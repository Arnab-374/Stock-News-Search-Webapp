#Import all libraries
from sqlalchemy import create_engine, text
from pathlib import Path

#Current directory path
current_location = Path(__file__).parent.absolute()

#Target location path
target_location = current_location.parent / "Database"

#Create Database file path
db_path = target_location / "finn.db"

#Create Database URL
#Convert db_path to string for concatenation
database_URL = "sqlite:///" + str(db_path)

#Setting up the engine which will act as the central connection between the application and the database
#The create_engine function accepts a Database URL string
#sqlite - Database Type
#db_path - Database Path
engine = create_engine(database_URL, connect_args= {'timeout': 30}, echo=True)

print("database.py started")
