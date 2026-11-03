from enum import Enum

class Gender(str, Enum):
    MALE = "Male"
    FEMALE  = "Female"

class Accounttype(str, Enum):
    CURRENT  = "Current"
    SAVINGS = "Savings"