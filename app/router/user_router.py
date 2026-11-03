from fastapi import APIRouter, Depends
from service_interface.i_user_service_interface import IUserService
router = APIRouter(prefix= "/users", tags=["Users"])

@router.post("/")
def create_user(service: IUserService):
    pass