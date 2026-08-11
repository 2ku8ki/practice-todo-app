from datetime import datetime
from fastapi import APIRouter, HTTPException
from schemas.todo import TodoCreateRequest, TodoResponse, TodoUpdateRequest
from models.database import get_connection, get_next_todo_id

router = APIRouter(prefix="/api/todos", tags=["Todos"])


@router.post("", response_model=TodoResponse)
def create_todo(payload: TodoCreateRequest):
    with get_connection() as conn:
        todo_id = get_next_todo_id(conn)
        created_at = datetime.now().isoformat()
        conn.execute(
            """
            INSERT INTO todos (todo_id, title, priority, due_date, done, created_at)
            VALUES (?, ?, ?, ?, 0, ?)
            """,
            (todo_id, payload.title, payload.priority, payload.due_date, created_at),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM todos WHERE todo_id = ?", (todo_id,)).fetchone()
    return _row_to_response(row)


@router.get("", response_model=list[TodoResponse])
def list_todos():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM todos ORDER BY created_at DESC").fetchall()
    return [_row_to_response(r) for r in rows]


@router.patch("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: str, payload: TodoUpdateRequest):
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM todos WHERE todo_id = ?", (todo_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        conn.execute(
            "UPDATE todos SET done = ? WHERE todo_id = ?",
            (1 if payload.done else 0, todo_id),
        )
        conn.commit()
        updated = conn.execute("SELECT * FROM todos WHERE todo_id = ?", (todo_id,)).fetchone()
    return _row_to_response(updated)


@router.delete("/{todo_id}")
def delete_todo(todo_id: str):
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM todos WHERE todo_id = ?", (todo_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        conn.execute("DELETE FROM todos WHERE todo_id = ?", (todo_id,))
        conn.commit()
    return {"deleted": todo_id}


def _row_to_response(row) -> dict:
    d = dict(row)
    d["done"] = bool(d["done"])
    return d
