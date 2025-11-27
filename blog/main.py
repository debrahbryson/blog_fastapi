from fastapi import FastAPI
from . import models, database
from .routers import users, blog, authentication

app = FastAPI()


models.Base.metadata.create_all(database.engine)


app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(users.router)
