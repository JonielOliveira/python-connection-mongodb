import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Carregar variáveis do arquivo .env
load_dotenv()

# Buscar a URI do MongoDB da variável de ambiente
MONGODB_URI = os.getenv("MONGODB_URI")

client = MongoClient(MONGODB_URI)

databases = []
for db_name in client.list_database_names():
    databases.append(db_name)

print("Connected successfully.")
print("Databases:", databases)
