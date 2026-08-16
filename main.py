from fastapi import FastAPI
from base import Base
from database import engine

import models.classroom 
import models.student

Base.metadata.create_all(bind = engine)

app = FastAPI()

@app.get('/')
def welcome():
    return {"message": "Welcome my website!"}