import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="healthcare",
        user="postgres",
        password="root"
    )
