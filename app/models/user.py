from dataclasses import dataclass
import uuid
@dataclass
class User:
    id: uuid = uuid.uuid4
    password:str
    account_number: int
    role: str