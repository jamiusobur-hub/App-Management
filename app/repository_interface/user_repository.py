from abc import ABC,abstractmethod
from models.user import User

class IUserRepository(ABC):
    @abstractmethod
    def create_user(self, user: User) -> None:
        pass

    @abstractmethod
    def get_user_by_id(self, account_number: str) -> User:
        pass

    @abstractmethod
    def change_pasword(self, password: str, new_password: str) -> None:
        pass
