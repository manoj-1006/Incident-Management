import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from .schemas import UserCreate, Token, TicketCreate
from .auth import get_password_hash, authenticate_user, create_access_token, get_current_user
from .crud import create_user, create_ticket, list_tickets, get_ticket, update_ticket, delete_ticket
from .db import db
from bson import ObjectId
from typing import Any, Dict

app = FastAPI(title="Incident Management API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def serialize_doc(doc: Dict[str, Any]) -> Dict[str, Any]:
    if not doc:
        return doc
    out = dict(doc)
    _id = out.pop("_id", None)
    if _id is not None:
        out["id"] = str(_id)
    if out.get("reporter_id"):
        out["reporter_id"] = str(out["reporter_id"])
    if out.get("assignee_id"):
        out["assignee_id"] = str(out["assignee_id"])
    return out


@app.on_event("startup")
async def startup_indexes():
    await db.users.create_index("email", unique=True)


@app.post("/auth/signup")
async def signup(payload: UserCreate):
    existing = await db.users.find_one({"email": payload.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = {"email": payload.email, "full_name": payload.full_name, "role": payload.role, "hashed_password": get_password_hash(payload.password)}
    created = await create_user(user)
    access_token = create_access_token({"sub": payload.email})
    return {"access_token": access_token, "token_type": "bearer", "user": {"email": created.get("email"), "id": str(created.get("_id"))}}


@app.post("/auth/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect credentials")
    access_token = create_access_token({"sub": user.get("email")})
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/tickets")
async def raise_ticket(payload: TicketCreate, user=Depends(get_current_user)):
    data = payload.dict()
    data["reporter_id"] = user.get("_id")
    ticket = await create_ticket(data)
    return serialize_doc(ticket)


@app.get("/tickets")
async def get_tickets(user=Depends(get_current_user)):
    docs = await list_tickets()
    return [serialize_doc(d) for d in docs]


@app.get("/tickets/{ticket_id}")
async def get_ticket_by_id(ticket_id: str, user=Depends(get_current_user)):
    doc = await get_ticket(ticket_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Not found")
    return serialize_doc(doc)


@app.put("/tickets/{ticket_id}")
async def update_ticket_by_id(ticket_id: str, payload: dict, user=Depends(get_current_user)):
    updated = await update_ticket(ticket_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return serialize_doc(updated)


@app.delete("/tickets/{ticket_id}")
async def delete_ticket_by_id(ticket_id: str, user=Depends(get_current_user)):
    await delete_ticket(ticket_id)
    return {"ok": True}
