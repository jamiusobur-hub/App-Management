from repository_interface.user_repository import IUserRepository
from models.user import User
from database.connection import get_connection
import uuid

class UserRepository(IUserRepository):
    def create_user(self, user: User):
        connection = get_connection()
        with connection.cursor() as cursor:
            sql = "INSERT INTO user(id,password,account_number,role) VALUES(%s,%s,%s,%s))"
            cursor.execute(sql, (user.id,user.password,user.account_number,user.role))
            connection.commit
            connection.close

    def get_user_by_id(self, id: uuid):
        connection = get_connection()
        with connection.cursor() as cursor:
            sql = ("SELECT* FROM user WHERE id = %s")
            cursor.execute(sql, (id,))
            row = cursor.fetchone
            if row is None:
                return None
            else:
                user = User(
                    id = row[0],
                    password = row[1],
                    account_number = row[2],
                    role = row[3]
                )
                return user

    def change_password(self, password: str, new_password: str):
        connection = get_connection()
        with connection.cursor() as cursor:
            sql = ("UPDATE user SET password = %s WHERE password = %s")
            cursor.execute(sql,(password, new_password))
            connection.commit()
            connection.close()
