from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.workspace import Workspace
from app.models.memory_note import MemoryNote

from app.schemas.memory import (
    MemoryCreate,
    MemoryUpdate,
    MemoryOut
)

from app.dependencies import get_current_user


router = APIRouter(tags=["Memory Notes"])


# CREATE MEMORY
@router.post(
    "/workspaces/{workspace_id}/memories",
    response_model=MemoryOut,
    status_code=status.HTTP_201_CREATED
)
def create_memory(
    workspace_id: int,
    memory: MemoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    workspace = db.query(Workspace).filter(
        Workspace.id == workspace_id,
        Workspace.owner_id == current_user.id
    ).first()

    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )

    new_memory = MemoryNote(
        title=memory.title,
        content=memory.content,
        category=memory.category,
        workspace_id=workspace.id
    )

    db.add(new_memory)
    db.commit()
    db.refresh(new_memory)

    return new_memory


# GET ALL MEMORIES IN A WORKSPACE
@router.get(
    "/workspaces/{workspace_id}/memories",
    response_model=list[MemoryOut]
)
def get_memories(
    workspace_id: int,
    category: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    workspace = db.query(Workspace).filter(
        Workspace.id == workspace_id,
        Workspace.owner_id == current_user.id
    ).first()

    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )

    query = db.query(MemoryNote).filter(
        MemoryNote.workspace_id == workspace.id
    )

    if category is not None:
        query = query.filter(
            MemoryNote.category == category
        )

    return query.all()


# GET SINGLE MEMORY
@router.get("/memories/{memory_id}", response_model=MemoryOut)
def get_memory(
    memory_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    memory = db.query(MemoryNote).join(Workspace).filter(
        MemoryNote.id == memory_id,
        Workspace.owner_id == current_user.id
    ).first()

    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Memory not found"
        )

    return memory


# UPDATE MEMORY
@router.patch("/memories/{memory_id}", response_model=MemoryOut)
def update_memory(
    memory_id: int,
    memory_data: MemoryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    memory = db.query(MemoryNote).join(Workspace).filter(
        MemoryNote.id == memory_id,
        Workspace.owner_id == current_user.id
    ).first()

    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Memory not found"
        )

    update_data = memory_data.model_dump(exclude_unset=True)

    for field in ("title", "content", "category"):
        if field in update_data and update_data[field] is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"{field.capitalize()} cannot be null"
            )

    for key, value in update_data.items():
        setattr(memory, key, value)

    db.commit()
    db.refresh(memory)

    return memory


# DELETE MEMORY
@router.delete("/memories/{memory_id}")
def delete_memory(
    memory_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    memory = db.query(MemoryNote).join(Workspace).filter(
        MemoryNote.id == memory_id,
        Workspace.owner_id == current_user.id
    ).first()

    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Memory not found"
        )

    db.delete(memory)
    db.commit()

    return {"message": "Memory deleted successfully"}