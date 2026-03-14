# FastAPI Notes API

A simple REST API built with **FastAPI** that allows users to create, read, and delete notes.
This project stores notes **in memory using a Python dictionary** and demonstrates basic backend API development.

## Features

* Create a note
* Retrieve all notes
* Retrieve a note by ID
* Delete a note
* Auto-generated note IDs
* Proper HTTP status codes and error handling

## Tech Stack

* Python
* FastAPI
* Uvicorn
* Pydantic

## Installation

Clone the repository:

```bash
git clone https://github.com/Arik-code98/Notes-api.git
cd notes-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the server:

```bash
uvicorn main:app --reload
```

The API will start at:

```
http://127.0.0.1:8000
```

## API Endpoints

### Create a Note

**POST /notes**

Request body:

```json
{
  "title": "Sample Note",
  "content": "This is a note"
}
```

Response:

```json
{
  "id": 1,
  "title": "Sample Note",
  "content": "This is a note"
}
```

---

### Get All Notes

**GET /notes**

Response:

```json
{
  "1": {
    "id": 1,
    "title": "Sample Note",
    "content": "This is a note"
  }
}
```

---

### Get Note by ID

**GET /notes/{note_id}**

Example:

```
GET /notes/1
```

---

### Delete Note

**DELETE /notes/{note_id}**

Example:

```
DELETE /notes/1
```

Response:

```json
{
  "message": "Note deleted",
  "note": {
    "id": 1,
    "title": "Sample Note",
    "content": "This is a note"
  }
}
```

## API Documentation

FastAPI automatically generates interactive documentation.

Swagger UI:

```
http://127.0.0.1:8000/docs
```

Alternative Docs:

```
http://127.0.0.1:8000/redoc
```

## Notes

* This project stores data **in memory**, so all notes will reset when the server restarts.
* It is intended for **learning backend development with FastAPI**.

## Future Improvements

* Add persistent storage (SQLite / PostgreSQL)
* Add update note endpoint
* Add authentication
* Add timestamps for notes

## Author

Built while learning backend development with **FastAPI**.
