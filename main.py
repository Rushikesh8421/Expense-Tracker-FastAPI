from fastapi import FastAPI
from routers import auth, expense

app = FastAPI()

app.include_router(auth.router)
app.include_router(expense.router)

@app.get('/')
def root():
    return {"message": "It\'s the Home Page!"}