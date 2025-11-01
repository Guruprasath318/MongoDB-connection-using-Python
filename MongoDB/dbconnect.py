from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["student"]

collection = db["cse"]

print("connected to mongodb successfully")

cse = {"name":"guruprasath","age":22,"role":"python"}
collection.insert_one(cse)

print(collection.find_one())

collection.update_one({"name":"guruprasath"},{"$set":{"age":23}})
print(collection.find_one())


client.close()
