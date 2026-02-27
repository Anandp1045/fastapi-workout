from pydantic import BaseModel, Field
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db_connection import get_db
from app.models import Task, User
from typing import List, Optional
from app.utils import get_current_user

from app.response_handlers import success_response, ApiResponseModel

class TaskCreate(BaseModel):
    
    name : str
    description: str

class TaskResponse(BaseModel):
    id: str
    name : str
    description: str
    
    class Config:
        from_attributes = True

class TaskPatch(BaseModel):
    
    name: Optional[str] = None
    description: Optional[str] = None

class QueryParams(BaseModel):
    
    page: int=Field(1, ge=1)
    limit: int=Field(10, ge=10, le=100)
    search: str = ''

router = APIRouter(prefix="/tasks", tags=["tasks"], dependencies=[Depends(get_current_user)])

@router.post('/', response_model=ApiResponseModel)
async def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    
    task_obj = Task(name=task.name, description=task.description)
    db.add(task_obj)
    db.commit()
    db.refresh(task_obj)
    
    return success_response(data=task_obj)

@router.get('/', response_model=ApiResponseModel)
async def get_task_list(query_params: QueryParams=Depends(),db: Session = Depends(get_db)):
    page = query_params.page - 1
    limit = query_params.limit
    offset = page * limit
    task_obj = db.query(Task).offset(offset).limit(limit).all()
    return success_response(data=task_obj)

@router.get('/{task_id}/', response_model=TaskResponse)
async def get_task(task_id:str, db: Session = Depends(get_db)):
    task_obj = db.query(Task).filter(Task.id==task_id).first()
    if not task_obj:
        raise HTTPException(404, "task not found")
    return success_response(data=task_obj)

@router.put('/{task_id}/', response_model=TaskResponse)
async def update_task(task_id : str, task :TaskCreate, db: Session = Depends(get_db)):
    task_obj = db.query(Task).filter(Task.id==task_id).first()
    if not task_obj:
        raise HTTPException(404, "task not found")
    task_obj.name = task.name
    task_obj.description = task.description
    db.commit()
    db.refresh(task_obj)
    return task_obj

@router.patch('/{task_id}/', response_model=TaskResponse)
async def patch_task(task_id: str, task: TaskPatch, db: Session= Depends(get_db)):
    
    task_obj = db.query(Task).filter(Task.id==task_id).first()
    
    if not task_obj:
        raise HTTPException(404, "task not found")
    
    updated_data = task.dict(exclude_unset=True)
    
    for key, value in updated_data.items():
        setattr(task_obj, key, value)
        
    db.commit()
    db.refresh(task_obj)
    return task_obj

@router.delete('/{task_id}/')
async def delete_task(task_id: str, db: Session=Depends(get_db)):
    task_obj = db.query(Task).filter(Task.id==task_id).first()
    if not task_obj:
        raise HTTPException(404, 'Task does not exists')
    
    db.delete(task_obj)
    db.commit()
    return {"detail": "task deleted successfully"}

@router.get('/search', response_model=List[TaskResponse])
async def search_task(query: QueryParams=Depends(), db:Session=Depends(get_db)):
    
    page = query.page - 1
    limit = query.limit
    offset = page * limit
    
    task_obj = db.query(Task).filter(Task.name.ilike(f"%{query.search}%")).order_by(Task.name.asc()).offset(offset).limit(limit)
    return task_obj