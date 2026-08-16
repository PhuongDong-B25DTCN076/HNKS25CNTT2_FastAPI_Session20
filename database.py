from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:{password}@localhost:3306/students_management"

engine = create_engine(DATABASE_URL, pool_pre_ping= True)

sessionlocal = sessionmaker(
    autoflush = False,
    autocommit = False,
    bind = engine
)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()
        