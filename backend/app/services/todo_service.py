"""Business logic layer for Todo operations."""
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoUpdate


class TodoService:
    """Service class encapsulating business logic for Todo operations."""

    @staticmethod
    def create_todo(db: Session, todo_data: TodoCreate) -> Todo:
        """
        Create a new todo item.

        Args:
            db: Database session
            todo_data: Todo creation data

        Returns:
            Created Todo instance

        Raises:
            ValueError: If validation fails
        """
        if not todo_data.title.strip():
            raise ValueError("Todo title cannot be empty")

        db_todo = Todo(
            title=todo_data.title.strip(),
            description=todo_data.description.strip() if todo_data.description else None,
            completed=todo_data.completed
        )
        db.add(db_todo)
        db.commit()
        db.refresh(db_todo)
        return db_todo

    @staticmethod
    def get_todo(db: Session, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo by ID.

        Args:
            db: Database session
            todo_id: ID of the todo to retrieve

        Returns:
            Todo instance if found, None otherwise
        """
        return db.query(Todo).filter(Todo.id == todo_id).first()

    @staticmethod
    def get_todos(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        completed: Optional[bool] = None
    ) -> List[Todo]:
        """
        Retrieve a list of todos with optional filtering.

        Args:
            db: Database session
            skip: Number of records to skip (for pagination)
            limit: Maximum number of records to return
            completed: Filter by completion status (None = all todos)

        Returns:
            List of Todo instances
        """
        query = db.query(Todo)

        if completed is not None:
            query = query.filter(Todo.completed == completed)

        return query.order_by(desc(Todo.created_at)).offset(skip).limit(limit).all()

    @staticmethod
    def update_todo(db: Session, todo_id: int, todo_data: TodoUpdate) -> Optional[Todo]:
        """
        Update an existing todo.

        Args:
            db: Database session
            todo_id: ID of the todo to update
            todo_data: Updated todo data

        Returns:
            Updated Todo instance if found, None otherwise

        Raises:
            ValueError: If validation fails
        """
        db_todo = db.query(Todo).filter(Todo.id == todo_id).first()
        if not db_todo:
            return None

        update_data = todo_data.model_dump(exclude_unset=True)

        if "title" in update_data:
            if not update_data["title"].strip():
                raise ValueError("Todo title cannot be empty")
            update_data["title"] = update_data["title"].strip()

        if "description" in update_data and update_data["description"]:
            update_data["description"] = update_data["description"].strip()

        for field, value in update_data.items():
            setattr(db_todo, field, value)

        db.commit()
        db.refresh(db_todo)
        return db_todo

    @staticmethod
    def delete_todo(db: Session, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            db: Database session
            todo_id: ID of the todo to delete

        Returns:
            True if deleted, False if not found
        """
        db_todo = db.query(Todo).filter(Todo.id == todo_id).first()
        if not db_todo:
            return False

        db.delete(db_todo)
        db.commit()
        return True

    @staticmethod
    def get_stats(db: Session) -> dict:
        """
        Get statistics about todos.

        Args:
            db: Database session

        Returns:
            Dictionary with todo statistics
        """
        total = db.query(Todo).count()
        completed = db.query(Todo).filter(Todo.completed == True).count()
        pending = total - completed

        return {
            "total": total,
            "completed": completed,
            "pending": pending
        }
