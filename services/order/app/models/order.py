from sqlalchemy import Column, String, ForeignKey, Numeric, DateTime, Enum, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy import func
import enum
from app.db.base import Base


class OrderStatus(str, enum.Enum):
    PENDING = "PENDING"
    PAID = "PAID"
    PROCESSING = "PROCESSING"
    SHIPPED = "SHIPPED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class OrderHeader(Base):
    __tablename__ = "order_header"
    __table_args__ = {"schema": "order_svc"}

    order_id = Column(UUID(as_uuid=True), primary_key=True)
    order_number = Column(String(100), nullable=False, unique=True)
    user_id = Column(UUID(as_uuid=True), nullable=False)
    cart_id = Column(UUID(as_uuid=True))
    status = Column(Enum(OrderStatus), nullable=False, default=OrderStatus.PENDING)
    subtotal_amount = Column(Numeric(18, 2), nullable=False)
    tax_amount = Column(Numeric(18, 2), nullable=False)
    shipping_amount = Column(Numeric(18, 2), nullable=False)
    total_amount = Column(Numeric(18, 2), nullable=False)
    placed_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    lines = relationship("OrderLine", back_populates="order", cascade="all, delete-orphan")


class OrderLine(Base):
    __tablename__ = "order_line"
    __table_args__ = {"schema": "order_svc"}

    order_line_id = Column(UUID(as_uuid=True), primary_key=True)
    order_id = Column(UUID(as_uuid=True), ForeignKey("order_svc.order_header.order_id", ondelete="CASCADE"), nullable=False)
    product_id = Column(UUID(as_uuid=True), nullable=False)
    variant_id = Column(UUID(as_uuid=True))
    from sqlalchemy import Integer
    quantity = Column(Integer, nullable=False)
    unit_price_amount = Column(Numeric(18, 2), nullable=False)
    unit_price_currency = Column(String(10), nullable=False)
    line_total_amount = Column(Numeric(18, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    order = relationship("OrderHeader", back_populates="lines")


class Invoice(Base):
    __tablename__ = "invoice"
    __table_args__ = {"schema": "order_svc"}

    invoice_id = Column(UUID(as_uuid=True), primary_key=True)
    order_id = Column(UUID(as_uuid=True), nullable=False)
    amount = Column(Numeric(18, 2), nullable=False)
    currency = Column(String(10), nullable=False)
    issued_at = Column(DateTime(timezone=True), server_default=func.now())
