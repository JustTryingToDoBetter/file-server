'''
User: id, username,email, password_hash
file: id, owner_id, filename,paht,created_at

'''

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Table, Boolean
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

shares = Table(
    "shares",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("file_id", Integer, ForeignKey("files.id"), nullable=True),
    Column("shared_at", DateTime, default=datetime.now),
    Column("folder_id", Integer, ForeignKey("folders.id"), nullable=True),
    Column("can_write", Boolean, default=False)
)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at =Column(DateTime, default=datetime.now)
    files = relationship("File", back_populates="owner")

class File(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    filename = Column(String, index=True)
    filepath = Column(String, index=True)
    created_at = Column(DateTime, default=datetime.now)
    owner = relationship("User", back_populates="files")
    shares = relationship("User", secondary=shares, back_populates="shared_files")

class Folder(Base):
    __tablename__ = "folders"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    created_at = Column(DateTime, default=datetime.now)
    parent_id = Column(Integer, ForeignKey("folders.id"), nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="folders")
    children = relationship("Folder", backref='parent', remote_side=[id])
    files = relationship('File', back_populates='folder')
    shared_with_users = relationship("Users", secondary=shares, back_populates="shared_folders")