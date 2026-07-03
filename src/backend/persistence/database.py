import mysql.connector
from mysql.connector import Error


def get_connection():
    return mysql.connector.connect(
        host="localhost", user="root", password="Ic3Cub3d!", database="queue_project"
    )
