from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GRAPH_FOLDER = "graphs"


@app.get("/graphs")
def list_graphs():
    files = os.listdir(GRAPH_FOLDER)
    return files


@app.get("/graph/{name}")
def get_graph(name: str):
    with open(f"{GRAPH_FOLDER}/{name}") as f:
        return json.load(f)