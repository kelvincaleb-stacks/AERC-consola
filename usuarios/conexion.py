import mysql.connector
def conectar():
    database = mysql.connector.connect(
        host="localhost",
     user="root",
        passwd="",
        database="aerc_sena_v2",
        port=3306,
        autocommit=True
    )

    #print(database)

    cursor = database.cursor(buffered=True)

    return [database, cursor]