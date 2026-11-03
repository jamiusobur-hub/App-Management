from repository_implementations.account_implementation import AccountRepository
from repository_implementations.user_implementation import UserRepository
from service_implementation.user_service_implementation import UserService
from service_implementation.account_service_implementation import Account_service

def get_user_service():
    reposiory = UserRepository()
    service = UserService(reposiory)
    return service

def get_account_service():
    repository = AccountRepository()
    service = Account_service(repository)
    return service
