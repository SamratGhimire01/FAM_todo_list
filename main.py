from fastapi import FastAPI
from router.router import todo_router


app=FastAPI(description="Todo: App")

app.include_router(todo_router)
