from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from app.core.config import settings
from app.core.exceptions import app_exception_handler, AppException
from app.api.v1.endpoints import auth, workspaces, invites, me
from app.api.v1.endpoints import admin

app = FastAPI(title="SaaS Platform API", version="1.0.0", docs_url="/docs")

app.add_middleware(SessionMiddleware, 
                   secret_key=settings.SECRET_KEY,
                   session_cookie="session_id",
                   max_age=settings.SESSION_MAX_AGE)

app.add_exception_handler(AppException, app_exception_handler)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(workspaces.router, prefix="/api/v1")
app.include_router(invites.router, prefix="/api/v1")
app.include_router(me.router, prefix="/api/v1")
app.include_router(admin.router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
