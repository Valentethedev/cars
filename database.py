from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:Embraerboeing1%40@localhost:3306/cars_db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

with engine.connect() as conn:
    result = conn.execute(text("SHOW COLUMNS FROM trim"))
    for row in result:
        print(row[0])