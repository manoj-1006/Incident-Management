from bson import ObjectId
from datetime import datetime
from .db import db

async def create_user(user_data: dict):
    user = user_data.copy()
    user["created_at"] = datetime.utcnow()
    res = await db.users.insert_one(user)
    user["_id"] = res.inserted_id
    return user

async def create_ticket(data: dict):
    ticket = data.copy()
    ticket["status"] = "open"
    ticket["created_at"] = datetime.utcnow()
    res = await db.tickets.insert_one(ticket)
    ticket["_id"] = res.inserted_id
    return ticket

async def list_tickets(filter=None):
    filter = filter or {}
    docs = db.tickets.find(filter)
    return [doc async for doc in docs]

async def get_ticket(ticket_id: str):
    return await db.tickets.find_one({"_id": ObjectId(ticket_id)})

async def update_ticket(ticket_id: str, data: dict):
    await db.tickets.update_one({"_id": ObjectId(ticket_id)}, {"$set": data})
    return await get_ticket(ticket_id)

async def delete_ticket(ticket_id: str):
    await db.tickets.delete_one({"_id": ObjectId(ticket_id)})
    return True
