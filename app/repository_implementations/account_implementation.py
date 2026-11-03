from repository_interface.account_repository import IAccountrepository
from database.connection import get_connection
from models.account import Account

class AccountRepository(IAccountrepository):
    def create_account(self, account: Account):
        connection = get_connection()
        with connection.cursor() as cursor:
            sql = ("INSERT INTO account(id,account_name,account_number,bvn,address,balance) VALUES(%s,%s,%s,%s,%s,%s)")
            cursor.execute(sql, (account.id,account.account_name,account.account_number,account.bvn,account.address,account.balance))
            connection.commit()
            connection.close()

    def get_account_by_account_number(self, account_number):
        connection = get_connection()
        with connection.cursor() as cursor:
            sql = ("SELECT * FROM account WHERE account_number = %s")
            cursor.execute(sql,(account_number,))
            row = cursor.fetchone
            if row is None:
                return None
            else:
                account = Account(
                    id = row[0],
                    account_name = row[1],
                    account_number = row[2],
                    bvn = row[3],
                    address = row[4],
                    balance = row[5]
                )
                return account

    def is_account_exist(self, name):
        connection = get_connection()
        with connection.cursor as cursor:
            sql = ("SELECT * FROM account WHERE name = %s")
            cursor.execute(sql, (name,))
            row = cursor.fetchone()
            if row is None:
                return False
            else:
                return True