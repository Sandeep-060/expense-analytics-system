import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

USER = os.getenv('user')
PASSWORD = os.getenv('password')
HOST = os.getenv('host')
PORT = os.getenv('port')
DB_NAME = os.getenv('dbname')

# connection with online database ,to load connection we are using psycopg2
def connect_to_postgres(db_name, user, password, host, port):
  connection = None
  try:
    connection=psycopg2.connect(
      database=db_name,
      user=user,
      password=password,
      host=host,
      port=port,
    )
    # print(f"Connection to postgresSQL DB({db_name}) Successful")
    return connection
  except Exception as e:
    # print(f"Error occured while creating connection to DB {db_name}, Error : {e}")
    return connection

def get_connection():
  # if database is properly connected then it will return db object else returns NONE
  conn_online_db = connect_to_postgres(DB_NAME, USER, PASSWORD, HOST, PORT)
  return conn_online_db

if __name__=="__main__":
  print("DB_NAME =", DB_NAME)
  print("USER =", USER)
  print("PASSWORD =", PASSWORD)
  print("HOST =", HOST)
  print("PORT =", PORT)
  print(get_connection())
