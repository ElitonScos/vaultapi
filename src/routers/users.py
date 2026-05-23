from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.auth.dependencies import get_current_admin, get_current_user
from src.auth.security import hash_password
from src.database import get_db
from src.models.user import User
from src.schemas.user import UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["Usuários"])


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    """Retorna os dados do usuário autenticado."""
    return current_user


@router.put("/me", response_model=UserResponse)
def update_me(
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Atualiza os dados do usuário autenticado."""
    if data.email and data.email != current_user.email:
        existing = db.query(User).filter(User.email == data.email).first()
        if existing:
            raise HTTPException(status_code=409, detail="E-mail já em uso")
        current_user.email = data.email
    if data.name:
        current_user.name = data.name
    db.commit()
    db.refresh(current_user)
    return current_user


@router.get("/", response_model=list[UserResponse], dependencies=[Depends(get_current_admin)])
def list_users(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    """Lista todos os usuários (somente admin)."""
    return db.query(User).offset(skip).limit(limit).all()


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(get_current_admin)])
def deactivate_user(user_id: int, db: Session = Depends(get_db)):
    """Desativa um usuário (somente admin)."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    user.is_active = False
    db.commit()
