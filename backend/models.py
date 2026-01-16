from sqlalchemy import Column, Integer, String, Text, Date, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True)
    hcp_name = Column(String)
    hospital = Column(String)
    discussion = Column(Text)
    sentiment = Column(String)
    follow_up_date = Column(Date)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
