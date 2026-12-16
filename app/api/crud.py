"""CRUD layer. Added server-side pagination and count()."""
from sqlalchemy import func, select
from app.api.models import ScholarSchema
from app.db import database, scholars

async def post(payload: ScholarSchema):
    return await database.execute(scholars.insert().values(name=payload.name, description=payload.description))

async def get(id: int):
    return await database.fetch_one(scholars.select().where(id == scholars.c.id))

async def get_all(limit: int = 100, offset: int = 0):
    q = scholars.select().order_by(scholars.c.created_date.desc(), scholars.c.id.desc()).limit(limit).offset(offset)
    return await database.fetch_all(q)

async def count():
    return await database.fetch_one(select(func.count()).select_from(scholars))

async def put(id: int, payload: ScholarSchema):
    q = scholars.update().where(id == scholars.c.id).values(name=payload.name, description=payload.description).returning(scholars.c.id)
    return await database.execute(q)

async def delete(id: int):
    return await database.execute(scholars.delete().where(id == scholars.c.id))
