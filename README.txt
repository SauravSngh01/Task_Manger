<<<<<<< HEAD
Markdown
# 🚀 Task Manager Pro (Python Full-Stack Kanban)

Welcome to **Task Manager Pro**, a fully decoupled, full-stack desktop application built entirely in Python. 

This project demonstrates a modern software architecture by separating the "Brain" (a FastAPI backend database) from the "Face" (a CustomTkinter desktop GUI). It functions as a Kanban-style board, allowing users to organize tasks into "To Do," "In Progress," and "Done" categories seamlessly.

---

## ✨ Capabilities & Features

* **Decoupled Architecture:** The frontend and backend run independently, communicating via REST API endpoints.
* **Modern Desktop UI:** Built with CustomTkinter for a sleek, dark-mode, rounded-corner desktop experience.
* **Kanban Board Layout:** Automatically sorts tasks into three dynamic columns based on their status.
* **Detailed Task Inspector:** Clicking a task opens a floating layered window (TopLevel) to edit details, update status, or delete the task.
* **Persistent Storage:** Uses a local SQLite database and SQLAlchemy ORM to ensure no data is lost when the app is closed.
* **Real-time UI Updates:** The desktop app instantly refreshes to reflect database changes after every action.

---

## 📂 Project Structure & File Explanations

Here is a breakdown of what every file in this system does:

### 1. The Backend (FastAPI + SQLite)
* **`app/main.py`**: The entry point for the backend server. It wires all the routes together and enables CORS (allowing the frontend to talk to it).
* **`app/database.py`**: Sets up the SQLite database connection and the SQLAlchemy session.
* **`app/models.py`**: The Database Schema. It defines the actual tables and columns (Users, Projects, Tasks) saved on the hard drive.
* **`app/schemas.py`**: The Pydantic models. It acts as a strict bouncer, ensuring the data coming in and out of the API is formatted correctly.
* **`app/crud.py`**: Contains the CRUD operations (Create, Read, Update, Delete). This is the logic that actually writes to or reads from the database.
* **`app/routers/`**:
  * **`tasks.py`**: Handles API endpoints for tasks (e.g., `POST /tasks/`, `DELETE /tasks/{id}`).
  * **`projects.py`**: Handles API endpoints for projects.
  * **`users.py`**: Handles API endpoints for user creation.

### 2. The Frontend (CustomTkinter)
* **`desktop_app.py`**: The standalone desktop application. It contains the visual layout (the Kanban board, buttons, popups) and uses the `requests` library to fetch and send data to the FastAPI backend.

---

## 💻 Installation Guide

To run this project, you will need Python installed on your machine.

**1. Clone or Download the project**
Navigate to the project folder in your terminal.

**2. Create and Activate a Virtual Environment**
This keeps the project dependencies isolated.
```powershell
# Windows
python -m venv venv
.\venv\Scripts\Activate.ps1

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
Install the required libraries for both the backend and frontend:

PowerShell
pip install fastapi uvicorn sqlalchemy pydantic customtkinter requests
🏃‍♂️ How to Run the Software
Because this is a decoupled system, you need to run the backend server and the frontend app at the same time in two separate terminal windows.

Step 1: Start the Backend Server
Open your first terminal, ensure your virtual environment is activated, and run:

PowerShell
uvicorn app.main:app --reload
The API is now running locally at http://127.0.0.1:8000.
(Tip: You can view the automatic backend documentation by visiting http://127.0.0.1:8000/docs in your web browser).

Step 2: Launch the Desktop App
Open a second terminal, ensure your virtual environment is activated, and run:

PowerShell
python desktop_app.py
=======
Markdown
# 🚀 Task Manager Pro (Python Full-Stack Kanban)

Welcome to **Task Manager Pro**, a fully decoupled, full-stack desktop application built entirely in Python. 

This project demonstrates a modern software architecture by separating the "Brain" (a FastAPI backend database) from the "Face" (a CustomTkinter desktop GUI). It functions as a Kanban-style board, allowing users to organize tasks into "To Do," "In Progress," and "Done" categories seamlessly.

---

## ✨ Capabilities & Features

* **Decoupled Architecture:** The frontend and backend run independently, communicating via REST API endpoints.
* **Modern Desktop UI:** Built with CustomTkinter for a sleek, dark-mode, rounded-corner desktop experience.
* **Kanban Board Layout:** Automatically sorts tasks into three dynamic columns based on their status.
* **Detailed Task Inspector:** Clicking a task opens a floating layered window (TopLevel) to edit details, update status, or delete the task.
* **Persistent Storage:** Uses a local SQLite database and SQLAlchemy ORM to ensure no data is lost when the app is closed.
* **Real-time UI Updates:** The desktop app instantly refreshes to reflect database changes after every action.

---

## 📂 Project Structure & File Explanations

Here is a breakdown of what every file in this system does:

### 1. The Backend (FastAPI + SQLite)
* **`app/main.py`**: The entry point for the backend server. It wires all the routes together and enables CORS (allowing the frontend to talk to it).
* **`app/database.py`**: Sets up the SQLite database connection and the SQLAlchemy session.
* **`app/models.py`**: The Database Schema. It defines the actual tables and columns (Users, Projects, Tasks) saved on the hard drive.
* **`app/schemas.py`**: The Pydantic models. It acts as a strict bouncer, ensuring the data coming in and out of the API is formatted correctly.
* **`app/crud.py`**: Contains the CRUD operations (Create, Read, Update, Delete). This is the logic that actually writes to or reads from the database.
* **`app/routers/`**:
  * **`tasks.py`**: Handles API endpoints for tasks (e.g., `POST /tasks/`, `DELETE /tasks/{id}`).
  * **`projects.py`**: Handles API endpoints for projects.
  * **`users.py`**: Handles API endpoints for user creation.

### 2. The Frontend (CustomTkinter)
* **`desktop_app.py`**: The standalone desktop application. It contains the visual layout (the Kanban board, buttons, popups) and uses the `requests` library to fetch and send data to the FastAPI backend.

---

## 💻 Installation Guide

To run this project, you will need Python installed on your machine.

**1. Clone or Download the project**
Navigate to the project folder in your terminal.

**2. Create and Activate a Virtual Environment**
This keeps the project dependencies isolated.
```powershell
# Windows
python -m venv venv
.\venv\Scripts\Activate.ps1

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
Install the required libraries for both the backend and frontend:

PowerShell
pip install fastapi uvicorn sqlalchemy pydantic customtkinter requests
🏃‍♂️ How to Run the Software
Because this is a decoupled system, you need to run the backend server and the frontend app at the same time in two separate terminal windows.

Step 1: Start the Backend Server
Open your first terminal, ensure your virtual environment is activated, and run:

PowerShell
uvicorn app.main:app --reload
The API is now running locally at http://127.0.0.1:8000.
(Tip: You can view the automatic backend documentation by visiting http://127.0.0.1:8000/docs in your web browser).

Step 2: Launch the Desktop App
Open a second terminal, ensure your virtual environment is activated, and run:

PowerShell
python desktop_app.py
>>>>>>> 5452f9bfe08b2269816111abfb18eeaf564d985a
The Task Manager Pro window will open, connect to the backend, and load your Kanban board!