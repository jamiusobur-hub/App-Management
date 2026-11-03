from abc import ABC,abstractmethod
from dto.user_dto import LoginRequest,ChangePasswordRequest,CreateUserRequest

class IUserService(ABC):
    @abstractmethod
    def create_user(self, request: CreateUserRequest):
        pass

    @abstractmethod
    def login(self, request: LoginRequest):
        pass

    @abstractmethod
    def change_password(self, request: ChangePasswordRequest):
        pass

