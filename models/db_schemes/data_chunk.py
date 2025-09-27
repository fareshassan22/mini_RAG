from pydantic import BaseModel, Field
from bson import ObjectId
from typing import Optional, Dict

class DataChunk(BaseModel):
    id: Optional[ObjectId] = Field(None, alias="_id")
    chunk_text: str = Field(..., min_length=1)
    chunk_metadata: Dict
    chunk_order: int = Field(..., gt=0)
    chunk_project_id: ObjectId
    chunk_asset_id: ObjectId

    model_config = {
        "arbitrary_types_allowed": True
    }

    @classmethod
    def get_indexes(cls):
        return [
            {
                "key": [("chunk_project_id", 1)],
                "name": "project_id_index_1",
                "unique": False  
            }
        ]
class RetrievedDocument(BaseModel):
    text: str
    score: float