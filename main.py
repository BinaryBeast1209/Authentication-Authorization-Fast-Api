from database import Base,engine
from fastapi import FastAPI
from controllers.auth_controller import router as auth_router
from controllers.user_controller import router as user_router
Base.metadata.create_all(engine)

app=FastAPI(title="User Authentication / Authorization API")
app.include_router(auth_router)
app.include_router(user_router)

@app.get("/")
def home():
    return {"message":"Welcome to Fast API"}