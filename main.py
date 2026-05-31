from fastapi import FastAPI, Depends, HTTPException, BaseModel
from sqlalchemy.orm import Session, IPvAnyAddress

from database import SessionLocal, engine, Base
import models
import schemas
from ml import predict_product

Base.metadata.create_all(bind=engine)

app = FastAPI()

class SearchCriteria(BaseModel):
    
    include_geo: bool = True
    

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/products")
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    status = predict_product(
        product.purchase_price,
        product.sale_price
        )
    
    
    db_product = models.Product(
        name=product.name,
        barcode=product.barcode,
        status=status,
        purchase_price=product.purchase_price,
        sale_price=product.sale_price,
        quantity=product.quantity,
        category=product.category
    )


    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product



@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()



@app.get("/scan/{barcode}")
def scan_product(barcode: str, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.barcode == barcode).first()
    
    
    if not product:
        raise HTTPException(status_code=404, detail="Товар не найден")
    return product


@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    
    
    if not product:
        return {"error": "не найден"}
    
    db.delete(product)
    db.commit()
    
    return {"message": "удалено"}




@app.put("/ip-search/{ip_address}")
def search_ip_info(ip_address: IPvAnyAddress, criteria: SearchCriteria):
    
    return {
        "searched_ip": str(ip_address),
        "geo_data_requested": criteria.include_geo,
        "status": "success",
        "location": "Almaty, Kazakhstan"
    }


