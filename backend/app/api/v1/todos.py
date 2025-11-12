"""REST API endpoints for Todo operations."""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse
from app.services.todo_service import TodoService

router = APIRouter()


@router.post(
    "/",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new todo"
)
def create_todo(
    todo: TodoCreate,
    db: Session = Depends(get_db)
) -> TodoResponse:
    """
    Create a new todo item.

    Args:
        todo: Todo creation data
        db: Database session

    Returns:
        Created todo

    Raises:
        HTTPException: If validation fails
    """
    try:
        db_todo = TodoService.create_todo(db, todo)
        return TodoResponse.model_validate(db_todo)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "/",
    response_model=List[TodoResponse],
    summary="Get all todos"
)
def get_todos(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    completed: Optional[bool] = Query(None, description="Filter by completion status"),
    db: Session = Depends(get_db)
) -> List[TodoResponse]:
    """
    Retrieve a list of todos with optional filtering and pagination.

    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        completed: Filter by completion status
        db: Database session

    Returns:
        List of todos
    """
    todos = TodoService.get_todos(db, skip=skip, limit=limit, completed=completed)
    return [TodoResponse.model_validate(todo) for todo in todos]


@router.get(
    "/stats",
    summary="Get todo statistics"
)
def get_stats(db: Session = Depends(get_db)) -> dict:
    """
    Get statistics about todos.

    Args:
        db: Database session

    Returns:
        Dictionary with todo statistics
    """
    return TodoService.get_stats(db)


@router.get(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Get a specific todo"
)
def get_todo(
    todo_id: int,
    db: Session = Depends(get_db)
) -> TodoResponse:
    """
    Retrieve a specific todo by ID.

    Args:
        todo_id: ID of the todo to retrieve
        db: Database session

    Returns:
        Todo details

    Raises:
        HTTPException: If todo not found
    """
    db_todo = TodoService.get_todo(db, todo_id)
    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found"
        )
    return TodoResponse.model_validate(db_todo)


@router.put(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Update a todo"
)
def update_todo(
    todo_id: int,
    todo: TodoUpdate,
    db: Session = Depends(get_db)
) -> TodoResponse:
    """
    Update an existing todo.

    Args:
        todo_id: ID of the todo to update
        todo: Updated todo data
        db: Database session

    Returns:
        Updated todo

    Raises:
        HTTPException: If todo not found or validation fails
    """
    try:
        db_todo = TodoService.update_todo(db, todo_id, todo)
        if not db_todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Todo with id {todo_id} not found"
            )
        return TodoResponse.model_validate(db_todo)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete(
    "/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a todo"
)
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a todo by ID.

    Args:
        todo_id: ID of the todo to delete
        db: Database session

    Raises:
        HTTPException: If todo not found
    """
    success = TodoService.delete_todo(db, todo_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found"
        )
