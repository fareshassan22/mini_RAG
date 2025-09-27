from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal
from .ProjectController import ProjectController
import re
import os


class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale = 1048576

    def validate_uploaded_file(self, file: UploadFile):
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value

        # Streaming upload: if you need size limit, enforce via chunked sum in route.
        return True, ResponseSignal.FILE_UPLOAD_SUCCESS.value

    def generate_unique_filepath(self, orig_file_name: str, project_id: str):
        project_path = ProjectController().get_project_path(project_id=project_id)
        os.makedirs(project_path, exist_ok=True)

        cleaned_file_name = self.get_clean_filename(orig_file_name)
        file_id = self.genrate_random_strings()
        new_file_path = os.path.join(project_path, f"{file_id}_{cleaned_file_name}")

        while os.path.exists(new_file_path):
            file_id = self.genrate_random_strings()
            new_file_path = os.path.join(project_path, f"{file_id}_{cleaned_file_name}")

        return new_file_path, file_id

    def get_clean_filename(self, original_file_name: str) -> str:
        cleaned_filename = re.sub(r"[^\w\s.-]", "", original_file_name.strip())
        cleaned_filename = cleaned_filename.replace(" ", "-")
        if not cleaned_filename:
            cleaned_filename = "unnamed_file"
        return cleaned_filename
