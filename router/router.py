from fastapi import APIRouter
from database.database import collection_form
from model.model import todo
from schema.schema import todos_helper,todos_serial_helper
from bson import ObjectId


todo_router = APIRouter()

@todo_router.get("/")
async def get_all():
    data = todos_serial_helper(await collection_form.find().to_list(100))
    return {"status":"Ok" ,"data":data}

@todo_router.get("/{id}")
async def get_todo(id:str):
    if not ObjectId.is_valid(id):
        return {"status": "Error", "info": "Invalid ID format"}
    data = todos_helper(await collection_form.find_one({"_id":ObjectId(id)}))
    return {"status":"Ok" ,"data":data}

@todo_router.post("/post")
async def add_todo(todos:todo):
    data = await collection_form.insert_one(dict(todos))
    created_user = todos_helper(await collection_form.find_one({"_id":data.inserted_id}))
    return created_user

@todo_router.put("/put/{id}")
async def update_todo(id:str,todos:todo):
    await collection_form.find_one_and_update({"_id":ObjectId(id)},{"$set": dict(todos)})
    data = todos_helper(await collection_form.find_one({"_id":ObjectId(id)}))
    return {"status":"Ok" ,"data":data}

@todo_router.delete("/del/{id}")
async def delete_todo(id:str):
    name = todos_helper(await collection_form.find_one({"_id":ObjectId(id)}))
    data = await collection_form.find_one_and_delete({"_id":ObjectId(id)})
    if not data:
        return {"status":"Error","info": "Not executed in database."}
    return {"status":"Ok" ,"info":f"Successfully deleted '{name['name']}' TODO task."}