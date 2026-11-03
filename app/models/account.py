from dataclasses import dataclass
import uuid
import random

@dataclass
class Account:
    id: uuid = uuid.uuid4
    account_name: str
    account_number: int = random.randint(100000000,999999999)
    bvn: str
    address: str
    balance: float