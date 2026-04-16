#GOLD LAYER
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, OperationFailure

MONGO_HOST = "localhost"
MONGO_PORT = 27018
MONGO_USERNAME = "suny"
MONGO_PASSWORD = "suny123"

DATABASE_NAME = "starwars_api_db"
COLLECTION_NAME_BRONZE = "characters_bronze"
COLLECTION_NAME_GOLD = "characters_gold"

def get_mongo_connection():

    try:
        #BUILDING CONNECTION
        connection_uri = f"mongodb://suny:suny123@localhost:27018"
        #CREATING MONGO CLIENT
        client = MongoClient(connection_uri, serverSelectionTimeoutMS=5000)
        #TESTING CONNECTION
        client.admin.command("ping")
        print("[LOAD] Connected successfully to MongoDB")
        return client
    except ConnectionFailure as e:
        print(f"[LOAD Error: Could not connect to MongoDB - {e}")
        print("[LOAD] Make sure Docker is running: docker compose up -d ")
        
def load_raw_characters(raw_data):
    #VALIDATE EXTRACT ISN'T EMPTY
    if not raw_data :
        print("[LOAD] No data to load")
        return 0
    #CONENCT TO MONGODB
    client = get_mongo_connection()
    if client is None:
        return 0
    
    try:
        #SELECT DATABASE AND COLLECTION
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME_BRONZE]
        loaded_count = 0

        #LOAD RAW DATA
        for doc in raw_data:
            collection.update_one(
                {"name": doc["name"]},
                {"$set": doc},
                upsert=True)
            loaded_count += 1
        print(f"[LOAD] {collection.count_documents({})} documents in collection")

    
    except OperationFailure as e:
        print(f"[LOAD Error during load {e}")
        return 0
    finally:
        #CLOSING THE CLIENT
        client.close()
    return loaded_count

    

def load_transformed_characters(transformed_data):
        #VALIDATE EXTRACT ISN'T EMPTY
    if not transformed_data:
        print("[LOAD] No data to load")
        return 0
    #CONENCT TO MONGODB
    client = get_mongo_connection()
    if client is None:
        return 0
    
    
    try:
        #SELECT DATABASE AND COLLECTION
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME_GOLD]
        loaded_count = 0

        #LOAD TRANSFORMED DATA
        for doc in transformed_data:
            collection.update_one(
                {"name": doc["name"]},
                {"$set": doc},
                upsert=True)
            loaded_count += 1
        
        print(f"[LOAD] {collection.count_documents({})} documents in collection")

    
    except OperationFailure as e:
        print(f"[LOAD Error during load {e}")
        return 0
    finally:
        #CLOSING THE CLIENT
        client.close()
    return loaded_count


        