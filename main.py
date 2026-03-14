from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

class Note(BaseModel):
    title:str
    content:str

Notes={}
id_counter=1

app=FastAPI()

@app.get("/")
def root():
    return{"Message":"api is running"}

@app.post("/notes")
def create_note(note:Note):
    global id_counter
    global Notes
    title=note.title
    content=note.content
    note_store={
        "ID":id_counter,
        "Title":title,
        "Content":content
    }
    Notes[id_counter]=note_store
    id_counter+=1
    return note_store

@app.get("/notes")
def show_notes():
    global Notes
    return{"Notes":Notes}

@app.get("/notes/{note_id}")
def find_note(note_id:int):
    global Notes
    if note_id not in Notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return{"Note":Notes[note_id]}

@app.delete("/notes/{note_id}")
def delete_note(note_id:int):
    global Notes
    if note_id not in Notes:
        raise HTTPException(status_code=404, detail="Note not found")
    deleted_note = Notes.pop(note_id)
    return{"Message":"Note deleted","Note":deleted_note}