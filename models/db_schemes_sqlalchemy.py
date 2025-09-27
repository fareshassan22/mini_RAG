from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector
from models.database import Base
import uuid
from datetime import datetime

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(String(255), unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    assets = relationship("Asset", back_populates="project")
    chunks = relationship("DataChunk", back_populates="project")

class Asset(Base):
    __tablename__ = "assets"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    asset_type = Column(String(50), nullable=False)
    asset_name = Column(String(255), nullable=False)
    asset_size = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    project = relationship("Project", back_populates="assets")
    chunks = relationship("DataChunk", back_populates="asset")

class DataChunk(Base):
    __tablename__ = "data_chunks"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    asset_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"), nullable=False)
    chunk_text = Column(Text, nullable=False)
    chunk_metadata = Column(Text)  # JSON string
    chunk_order = Column(Integer, nullable=False)
    embedding = Column(Vector(1536))  # Adjust size based on your embedding model
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    project = relationship("Project", back_populates="chunks")
    asset = relationship("Asset", back_populates="chunks")
    
    # Indexes
    __table_args__ = (
        Index('idx_chunk_project_id', 'project_id'),
        Index('idx_chunk_asset_id', 'asset_id'),
    )
