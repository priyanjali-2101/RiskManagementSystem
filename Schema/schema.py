from pydantic import BaseModel

class RiskBase(BaseModel):
    title: str
    description: str
    priority: int
    status: str
    category: str
    assigned_to: int | None = None
    created_by: int
    due_date: str | None = None

class RiskCreate(RiskBase):
    pass

class RiskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: int | None = None
    status: str | None = None
    category: str | None = None
    assigned_to: int | None = None
    due_date: str | None = None

class RiskOut(RiskBase):
    id: int

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    username: str
    password: str
