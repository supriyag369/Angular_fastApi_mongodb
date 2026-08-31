from motor.motor_asyncio import AsyncIOMotorClient

MONOGO_URI = "mongodb://localhost:27017"
client = AsyncIOMotorClient(MONOGO_URI)
db = client.todo_db
todo_collection = db.todo_collection
