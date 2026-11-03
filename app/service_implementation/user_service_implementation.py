from repository_interface.user_repository import IUserRepository
from service_interface.i_user_service_interface import IUserService
from dto.user_dto import LoginRequest,LoginResponse,ChangePasswordRequest,ChangePasswordResponse,CreateUserRequest,CreateUserResponse
from models.user import User

class UserService(IUserService):
    def __init__(self, user_repository: IUserRepository):
        self.user_repository = user_repository

    def create_user(self, request: CreateUserRequest):
        user = User(account_number = request.account_number,password = request.password,role = request.role)
        self.user_repository.create_user(user)
        response = CreateUserResponse(user.account_number)
        return response
    
    def login(self, request: LoginRequest):
        user = self.user_repository.get_user_by_id(request.account_number)
        if user is not None:
            if request.password == user.password:
                response = LoginResponse(user.account_number)
                return response
        else:
            return None

    def change_password(self, request: ChangePasswordRequest):
        user = self.user_repository.change_pasword(request.password)
        if user is not None:
            if request.new_password == request.confirm_password:
                response = ChangePasswordResponse(request.password,request.new_password)
                return response
        else:
            return None