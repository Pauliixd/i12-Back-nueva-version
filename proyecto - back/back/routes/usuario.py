from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
#from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select
from datetime import timedelta

# Importa tus modelos y configuración desde su ubicación real
from models.usuario import User, UserCreate, UserPublic, UserUpdate, PasswordUpdate
from repositores.insumo_db import crear_usuario, obtener_todos_usuario, eliminar_usuario, modificar_usuario, obtener_usuario_dni
from database.db import get_db
from services.user_services import (
    obtener_password_hash,
    verificar_password,
    crear_token_acceso,
    get_current_user,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

router = APIRouter(prefix="/users", tags=["Users"])

# End points publicos (sin autorizacion)
