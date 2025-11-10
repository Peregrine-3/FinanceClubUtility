from fastapi import FastAPI
import sqlite3
import os
from database import init_db, fetch_users



app = FastAPI()

@app.on_event('startup')
def on_startup():
    init_db()

@app.get('/')
def root():
    results = fetch_users()
    if results == {}:
        results = {"nunya": "business"}
    return {"Message": "Welcome to FastAPI app", "Results": results}