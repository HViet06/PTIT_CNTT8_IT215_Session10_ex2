"""
Tình huống gây lỗi (Edge Case): Khi order_id không tồn tại
Phương thức thay thế an toàn hơn: .one() sẽ ném ra ngoại lệ NoResultFound, 
khiến hệ thống crash và trả về 500 kèm Stack Trace  
Dùng .first() để trả về None nếu không tìm thấy, sau đó chủ động raise HTTPException(status_code=404, detail="Không tìm thấy đơn hàng")
"""
from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session

DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/ecommerce_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class OrderModel(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    customer_name = Column(String(100))
    total_price = Column(Integer)
app = FastAPI()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/orders/{order_id}")
def get_order_detail(order_id: int, db: Session = Depends(get_db)):
    order = db.query(OrderModel).filter(OrderModel.id == order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Không tìm thấy đơn hàng")
    return {"id": order.id, "customer": order.customer_name, "total_price": order.total_price}
