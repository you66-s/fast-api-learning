from fastapi import APIRouter
from schemes.task_model import Task, TaskResponse


task_route = APIRouter(prefix='/api/v1/task')