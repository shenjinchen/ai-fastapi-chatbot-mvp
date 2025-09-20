from com.jason.models.db.tables import DBUser
from com.jason.core.database import SessionLocal,engine
from com.jason.models.db.tables import Base
from com.jason.core.auth import pwd_context

# 添加默认用户
def init_db():
    db = SessionLocal()
    Base.metadata.create_all(bind=engine)
    if not db.query(DBUser).first():
        # 123456
        db.add(DBUser(username="johndoe", hashed_password=pwd_context.hash("123456"), full_name="John Doe", email="johndoe@example.com", disabled=False))
        db.add(DBUser(username="alice", hashed_password=pwd_context.hash("123456"), full_name="Alice Wonderson", email="alice@example.com", disabled=True))
        db.commit()

init_db()