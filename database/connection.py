import pymysql

def get_connection():
    return pymysql.connect(
        host ="localhost",
        user="root",
        password="Aimbig",
        database="hotel_db",
        cursorclass=pymysql.curcors.DictCursor,
        autocommit=False
    )