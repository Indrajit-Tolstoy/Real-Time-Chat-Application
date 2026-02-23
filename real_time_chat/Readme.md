# Real-Time Chat Application

A full-stack Real-Time Chat Application built using **FastAPI**, **WebSockets**, and **SQLAlchemy**.  
This project enables multiple users to connect and exchange messages instantly with persistent database storage.

---

## Features

- Real-time communication using WebSockets
- User registration and authentication
- Message storage using SQLAlchemy ORM
- SQLite database integration
- Multiple active connection handling
- Broadcast messaging support
- Clean backend architecture
- FastAPI-powered high-performance API

---

## Tech Stack

| Technology | Purpose |
|------------|----------|
| FastAPI | Backend framework |
| WebSockets | Real-time communication |
| SQLAlchemy | ORM for database |
| SQLite | Database |
| Uvicorn | ASGI server |
| HTML/CSS/JS | Frontend  |

---

## Installation & Setup

### 1️.Clone the repository

```bash
git clone https://github.com/Indrajit-Tolstoy/real-time-chat.git
cd real-time-chat
```

### 2. Create Virtual Environment
```
python -m venv venv
```

#### Activate environment:
-Windows
```
venv\Scripts\activate
```
- Mac/ Linux

```
source venv/bin/activate
```

### 3. Installing Dependencies

```
pip install -r requirements.txt
```

### 4. Running the application

Start a new server using : 

```
uvicorn app.main:app --reload
```

Now open: 

```
http://127.0.0.1:8000
```

API docs available at: 
```
http://127.0.0.1:8000/docs
```

WebSocket Endpoint

```
ws://127.0.0.1:8000/ws/{username}
```

Each connected user establishes a WebSocket connection and con send/receive messages in real-time.

---

### Database Models
---
#### User Model
- id
- username
- password 

#### Message Model
- id
- sender_id
- content
- timestamp

---
### How it Works
---
1. User connects via WebSocket.
2. Connection is stored in websocket_manager.py.
3. Messages are broadcast to all active users.
4. Messages are stored in the database.
5. When a user disconnects, connection is removed safely.
---

