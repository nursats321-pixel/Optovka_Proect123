from sqlalchemy import Column, Integer, String, Float
from database import Base
from datetime import datetime, timezone
from sqlalchemy import DateTime

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    barcode = Column(String, unique=True)   
    purchase_price = Column(Float) 
    sale_price = Column(Float)
    quantity = Column(Integer)
    category = Column(String)
    status = Column(String)
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))