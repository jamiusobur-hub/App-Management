from dataclasses import dataclass

@dataclass
class CreateAccountRequest:
    account_name: str
    account_number: int
    bvn: str
    address: str

@dataclass
class CreateAccountResponse:
    account_name: str
    account_number: int
