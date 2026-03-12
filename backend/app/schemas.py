from pydantic import BaseModel
from typing import List, Optional
from .models import TaskStatus

# --- TASKS ---
class TaskBase(BaseModel):
    title: str
    status: TaskStatus = TaskStatus.TODO

class TaskCreate(TaskBase):
    project_id: int
    assigned_to: Optional[int] = None

class TaskResponse(TaskBase):
    id: int
    project_id: int
    assigned_to: Optional[int]

    class Config:
        from_attributes = True

# --- USERS ---
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    tasks: List[TaskResponse] = []

    class Config:
        from_attributes = True

# Add this under the USERS section in schemas.py
class ProjectBase(BaseModel):
    name: str

class ProjectCreate(ProjectBase):
    pass

class ProjectResponse(ProjectBase):
    id: int
    owner_id: int
    tasks: List[TaskResponse] = []

    class Config:
        from_attributes = True