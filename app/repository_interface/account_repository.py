from abc import ABC,abstractmethod
from models.account import Account
import uuid

class IAccountrepository(ABC):
    @abstractmethod
    def create_account(self, account: Account) -> None:
        pass

    @abstractmethod
    def get_account_by_id(self, id: uuid) -> Account | None:
        pass

    @abstractmethod
    def is_account_exist(self, name) -> Account | None:
        pass

