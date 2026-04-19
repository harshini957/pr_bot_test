from fastapi  import FastAPI

app = FastAPI()

app.get("/")
async def root(items:str):
    return {"message": "Hello World", "items": items}