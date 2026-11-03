from fastapi import APIRouter, Depends
from dependencies import get_user_service,get_account_service

router = APIRouter(prefix = "/account", tags = ["Account"])
