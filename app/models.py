from pydantic import BaseModel


class Todo(BaseModel):
    id: int
    name: str
    done: bool = False
    rating: str | None = None
