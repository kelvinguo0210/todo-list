"""Tests for Todo API endpoints."""
from fastapi.testclient import TestClient


def test_create_todo(client: TestClient):
    """Test creating a new todo."""
    response = client.post(
        "/api/v1/todos/",
        json={
            "title": "Test Todo",
            "description": "Test Description",
            "completed": False
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["description"] == "Test Description"
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_create_todo_without_description(client: TestClient):
    """Test creating a todo without description."""
    response = client.post(
        "/api/v1/todos/",
        json={
            "title": "Test Todo"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["description"] is None


def test_create_todo_empty_title(client: TestClient):
    """Test creating a todo with empty title fails."""
    response = client.post(
        "/api/v1/todos/",
        json={
            "title": "   ",
            "description": "Test"
        }
    )
    assert response.status_code == 400


def test_get_todos(client: TestClient):
    """Test retrieving todos list."""
    # Create test todos
    client.post("/api/v1/todos/", json={"title": "Todo 1"})
    client.post("/api/v1/todos/", json={"title": "Todo 2"})

    response = client.get("/api/v1/todos/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_todo_by_id(client: TestClient):
    """Test retrieving a specific todo."""
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "Test Todo"}
    )
    todo_id = create_response.json()["id"]

    response = client.get(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == todo_id
    assert data["title"] == "Test Todo"


def test_get_todo_not_found(client: TestClient):
    """Test retrieving non-existent todo."""
    response = client.get("/api/v1/todos/999")
    assert response.status_code == 404


def test_update_todo(client: TestClient):
    """Test updating a todo."""
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "Original Title", "completed": False}
    )
    todo_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/todos/{todo_id}",
        json={"title": "Updated Title", "completed": True}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["completed"] is True


def test_update_todo_partial(client: TestClient):
    """Test partial update of a todo."""
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "Original Title", "completed": False}
    )
    todo_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/todos/{todo_id}",
        json={"completed": True}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Original Title"
    assert data["completed"] is True


def test_update_todo_not_found(client: TestClient):
    """Test updating non-existent todo."""
    response = client.put(
        "/api/v1/todos/999",
        json={"title": "Updated"}
    )
    assert response.status_code == 404


def test_delete_todo(client: TestClient):
    """Test deleting a todo."""
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "To Delete"}
    )
    todo_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 204

    # Verify it's deleted
    get_response = client.get(f"/api/v1/todos/{todo_id}")
    assert get_response.status_code == 404


def test_delete_todo_not_found(client: TestClient):
    """Test deleting non-existent todo."""
    response = client.delete("/api/v1/todos/999")
    assert response.status_code == 404


def test_get_stats(client: TestClient):
    """Test getting todo statistics."""
    client.post("/api/v1/todos/", json={"title": "Todo 1", "completed": False})
    client.post("/api/v1/todos/", json={"title": "Todo 2", "completed": True})
    client.post("/api/v1/todos/", json={"title": "Todo 3", "completed": False})

    response = client.get("/api/v1/todos/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 3
    assert data["completed"] == 1
    assert data["pending"] == 2


def test_filter_todos_by_completed(client: TestClient):
    """Test filtering todos by completion status."""
    client.post("/api/v1/todos/", json={"title": "Active 1", "completed": False})
    client.post("/api/v1/todos/", json={"title": "Completed 1", "completed": True})
    client.post("/api/v1/todos/", json={"title": "Active 2", "completed": False})

    # Get only completed
    response = client.get("/api/v1/todos/?completed=true")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Completed 1"

    # Get only active
    response = client.get("/api/v1/todos/?completed=false")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
