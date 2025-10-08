from sqlalchemy import Column, String, DateTime, Float, Integer, Text, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()


class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String, unique=True, index=True)
    customer_id = Column(String, index=True)
    account_id = Column(String, index=True)
    amount = Column(Float)
    currency = Column(String)
    description = Column(Text)
    transaction_date = Column(DateTime)
    category = Column(String, nullable=True)
    raw_data = Column(Text)  # Store full JSON response
    created_at = Column(DateTime, default=datetime.utcnow)


class WebhookEvent(Base):
    __tablename__ = "webhook_events"
    
    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String)
    entity_id = Column(String)
    status = Column(String)
    raw_payload = Column(Text)
    received_at = Column(DateTime, default=datetime.utcnow)
