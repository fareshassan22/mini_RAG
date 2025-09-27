from config import get_settings, Settings
import os
import random
import string

class BaseController:
    def __init__(self):
        self.app_settings = get_settings()  
        self.base_dir = os.path.dirname(os.path.dirname(__file__))
        self.file_dir = os.path.join(self.base_dir, "files")

        # FIXED: use os.path.join instead of os.path()
        self.database_dir = os.path.join(
            self.base_dir, "database"
        )

        # Ensure the database directory exists
        os.makedirs(self.database_dir, exist_ok=True)

    def genrate_random_strings(self, length: int = 12):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
    
    def get_database_path(self, db_name: str):
        database_path = os.path.join(
            self.database_dir, db_name
        )
        if not os.path.exists(database_path):
            os.makedirs(database_path)
        return database_path
