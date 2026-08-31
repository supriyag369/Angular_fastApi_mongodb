from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from bson import ObjectId
from database import todo_collection
from models import TodoCreate

app = FastAPI()

#Cors - REQUIRED or Angular's request get blocked by browser 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"]
)

def todo_helper(todo)->dict:
    return {"id":str(todo["_id"]),"title":todo["title"],"completed":todo["completed"]}

@app.get('/todos')
async def get_todos():
    todos = []
    async for todo in todo_collection.find():
        todos.append(todo_helper(todo))
    return todos

@app.post("/todos")
async def create_todo(todo: TodoCreate):
    result = await todo_collection.insert_one(todo.model_dump())
    new_todo = await todo_collection.find_one({"_id":result.inserted_id})
    return todo_helper(new_todo)

@app.put("/todos/{todo_id}")
async def update_todo(todo_id:str, todo:TodoCreate):
    await todo_collection.update_one({"_id":ObjectId(todo_id)}, {"$set":todo.model_dump()})
    updated = await todo_collection.find_one({"_id":ObjectId(todo_id)})
    if not updated:
        raise HTTPException(
            status_code=404,
            detail="TOdo not found"
        )
    return todo_helper(updated)

@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id:str):
    result = await todo_collection.delete_one({"_id":ObjectId(todo_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404,detail="Todo not found")
    return {"message":"Deleted"}