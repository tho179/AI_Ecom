from sqlalchemy import Column, String, Numeric, DateTime, Enum, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import func
from sqlalchemy.orm import relationship
import enum
from app.db.base import Base


class PaymentStatus(str, enum.Enum):
    PENDING = "PENDING"
    AUTHORIZED = "AUTHORIZED"
    CAPTURED = "CAPTURED"
    FAILED = "FAILED"
    REFUNDED = "REFUNDED"
    CANCELLED = "CANCELLED"


class PaymentIntent(Base):
    __tablename__ = "payment_intent"
    __table_args__ = {"schema": "payment_svc"}

    payment_intent_id = Column(UUID(as_uuid=True), primary_key=True)
    order_id = Column(UUID(as_uuid=True), nullable=False)
    user_id = Column(UUID(as_uuid=True), nullable=False)
    amount = Column(Numeric(18,2), nullable=False)
    currency = Column(String(10), nullable=False)
    status = Column(Enum(PaymentStatus), nullable=False, default=PaymentStatus.PENDING)
    provider_name = Column(String(100), nullable=True)
    idempotency_key = Column(String(255), nullable=False, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    transactions = relationship("PaymentTransaction", back_populates="intent", cascade="all, delete-orphan")


class PaymentTransaction(Base):
    __tablename__ = "payment_transaction"
    __table_args__ = {"schema": "payment_svc"}

    payment_transaction_id = Column(UUID(as_uuid=True), primary_key=True)
    payment_intent_id = Column(UUID(as_uuid=True), nullable=False)
    provider_transaction_id = Column(String(255), nullable=False)
    transaction_type = Column(String(50), nullable=False)
    amount = Column(Numeric(18,2), nullable=False)
    currency = Column(String(10), nullable=False)
    status = Column(String(50), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    intent = relationship("PaymentIntent", back_populates="transactions")


class RefundRequest(Base):
    __tablename__ = "refund_request"
    __table_args__ = {"schema": "payment_svc"}

    refund_request_id = Column(UUID(as_uuid=True), primary_key=True)
    payment_intent_id = Column(UUID(as_uuid=True), nullable=False)
    amount = Column(Numeric(18,2), nullable=False)
    currency = Column(String(10), nullable=False)
    reason = Column(Text, nullable=True)
    status = Column(String(50), nullable=False, default="REQUESTED")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
