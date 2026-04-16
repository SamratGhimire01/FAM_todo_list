from motor.motor_asyncio import AsyncIOMotorClient

Mongo_detail = "mongodb://localhost:27017"
client = AsyncIOMotorClient(Mongo_detail)
db = client.todo_db
collection_form = db.get_collection('todos')