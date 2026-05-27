from fastapi import FastAPI
from Database.database import Base, engine
from Router.router import router
import User.user as User
from Auth.auth_handler import get_password_hash


# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include router
app.include_router(router)