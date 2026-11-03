from dataclasses import dataclass
import uuid

@dataclass
class CreateUserRequest:
    password: str
    account_number: str

@dataclass
class LoginRequest:
    account_number: str
    password: str

@dataclass
class LoginResponse:
    id: uuid
    account_number: str

@dataclass
class ChangePasswordRequest:
    password: str
    new_password: str
    confirm_password: str

@dataclass
class ChangePasswordResponse:
    password = str
    new_password = str

@dataclass 
class CreateUserResponse:
    id: uuid
    account_number = str
