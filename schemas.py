from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    barcode: str
    
    purchase_price: float
    sale_price: float
    
    quantity: int
    category: str
    
    
    

    

class ProductResponse(BaseModel):
    id: int
    name: str
    barcode: str
    purchase_price: float
    sale_price: float
    quantity: int
    category: str
    status: str
    
    
    class Config:
        from_attributes = True
