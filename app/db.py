"""DB layer forked from https://github.com/rudramercedesbgs-debug/navodaya-scholar-api.

Upstream author: rudramercedesbgs-debug. License: MIT (see LICENSE).
Upstream used production-designed REST CRUD API, small footprint; this fork uses
SQLite + aiosqlite so it runs locally with no external dependencies.
"""
import os
from databases import Database
from sqlalchemy import Column, DateTime, Index, Integer, MetaData, String, Table, create_engine, func

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
database = Database(DATABASE_URL)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
metadata = MetaData()

scholars = Table(
    "scholars", metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(255), nullable=False),
    Column("description", String(255), nullable=False),
    Column("created_date", DateTime, default=func.now(), nullable=False),
    Index("ix_scholars_created_date", "created_date"),
)
