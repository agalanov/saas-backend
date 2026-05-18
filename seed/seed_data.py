import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from passlib.context import CryptContext
from app.models.user import User
from app.models.workspace import Workspace, WorkspaceMember
from app.models.invite import Invite, InviteStatus
from app.core.config import settings
from datetime import datetime, timedelta
import uuid

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def seed():
    engine = create_async_engine(settings.DATABASE_URL)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    async with async_session() as session:
        superadmin = User(
            email="superadmin@example.com",
            password_hash=pwd_context.hash("Admin123!"),
            first_name="Super",
            last_name="Admin",
            is_active=True,
            company="SaaS Platform"
        )
        session.add(superadmin)
        
        users = []
        for i in range(1, 4):
            user = User(
                email=f"user{i}@example.com",
                password_hash=pwd_context.hash("User123!"),
                first_name=f"User{i}",
                last_name=f"Test{i}",
                phone=f"+123456789{i}",
                company=f"Company {i}",
                is_active=True
            )
            session.add(user)
            users.append(user)
        
        await session.flush()
        
        workspaces = []
        workspace_names = ["Alpha Corp", "Beta Solutions", "Gamma Tech"]
        for i, name in enumerate(workspace_names):
            ws = Workspace(
                name=name,
                owner_id=users[i % len(users)].id,
                active=True,
                access_from=datetime.now().date(),
                access_to=(datetime.now() + timedelta(days=365)).date()
            )
            session.add(ws)
            workspaces.append(ws)
        
        await session.flush()
        
        for ws in workspaces:
            member = WorkspaceMember(
                workspace_id=ws.id,
                user_id=ws.owner_id,
                role="admin"
            )
            session.add(member)
            
            for user in users:
                if user.id != ws.owner_id:
                    member = WorkspaceMember(
                        workspace_id=ws.id,
                        user_id=user.id,
                        role="member"
                    )
                    session.add(member)
        
        invite = Invite(
            token=str(uuid.uuid4()),
            email="pending@example.com",
            workspace_id=workspaces[0].id,
            invited_by=workspaces[0].owner_id,
            status=InviteStatus.PENDING,
            expires_at=datetime.now() + timedelta(days=7)
        )
        session.add(invite)
        
        await session.commit()
        print("✅ Seed data created!")
        print("Superadmin: superadmin@example.com / Admin123!")
        print("Users: user1@example.com, user2@example.com, user3@example.com / User123!")

if __name__ == "__main__":
    asyncio.run(seed())
