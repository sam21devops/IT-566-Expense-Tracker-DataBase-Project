# infrastructure layer - config and db connection
import yaml
import mysql.connector
from mysql.connector import Error

class Config:
    def __init__(self, config_path="config/config.yaml"):
        with open(config_path, 'r') as f:
            self.settings = yaml.safe_load(f)
    
    def get_db_config(self):
        return self.settings['database']

class DatabaseConnection:
    def __init__(self, config):
        self.config = config
        self.connection = None
    
    def connect(self):
        try:
            db = self.config.get_db_config()
            self.connection = mysql.connector.connect(
                host=db['host'],
                port=db['port'],
                user=db['user'],
                password=db['password'],
                database=db['database']
            )
            if self.connection.is_connected():
                print("Connected to MySQL database")  # debug print
                return True
        except Error as e:
            print(f"Error connecting to database: {e}")
            return False
    
    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Connection closed")
