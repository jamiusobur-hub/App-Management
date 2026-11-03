from service_interface.i_account_service_interface import IAccountService
from repository_interface.account_repository import IAccountrepository
from dto.account_dto import CreateAccountRequest,CreateAccountResponse
from models.account import Account

class Account_service(IAccountService):
    def __init__(self, account_repository: IAccountrepository):
        self.account_repository = account_repository

    def create_account(self, request: CreateAccountRequest):
        account = Account(account_name = request.account_name,account_number = request.account_number,bvn = request.bvn,address = request.address)  
        self.account_repository.create_account(account)
        response = CreateAccountResponse(account.account_name,account.account_number)
        return response