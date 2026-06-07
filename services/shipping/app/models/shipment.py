from sqlalchemy import Column, String, DateTime, Enum, Numeric, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy import func
import enum
from app.db.base import Base


class ShipmentStatus(str, enum.Enum):
    PENDING = "PENDING"
    PACKED = "PACKED"
    IN_TRANSIT = "IN_TRANSIT"
    DELIVERED = "DELIVERED"
    FAILED = "FAILED"


class Shipment(Base):
    __tablename__ = "shipment"
    __table_args__ = {"schema": "shipping_svc"}

    shipment_id = Column(UUID(as_uuid=True), primary_key=True)
    order_id = Column(UUID(as_uuid=True), nullable=False)
    carrier_id = Column(UUID(as_uuid=True), nullable=False)
    status = Column(Enum(ShipmentStatus), nullable=False, default=ShipmentStatus.PENDING)
    tracking_number = Column(String(255), nullable=True)
    shipped_at = Column(DateTime(timezone=True), nullable=True)
    delivered_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    parcels = relationship("Parcel", back_populates="shipment", cascade="all, delete-orphan")
    tracking_events = relationship("TrackingEvent", back_populates="shipment", cascade="all, delete-orphan")


class Parcel(Base):
    __tablename__ = "parcel"
    __table_args__ = {"schema": "shipping_svc"}

    parcel_id = Column(UUID(as_uuid=True), primary_key=True)
    shipment_id = Column(UUID(as_uuid=True), nullable=False)
    weight = Column(Numeric(10,2), nullable=False)
    length = Column(Numeric(10,2), nullable=False)
    width = Column(Numeric(10,2), nullable=False)
    height = Column(Numeric(10,2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    shipment = relationship("Shipment", back_populates="parcels")


class TrackingEvent(Base):
    __tablename__ = "tracking_event"
    __table_args__ = {"schema": "shipping_svc"}

    tracking_event_id = Column(UUID(as_uuid=True), primary_key=True)
    shipment_id = Column(UUID(as_uuid=True), nullable=False)
    tracking_number = Column(String(255), nullable=False)
    event_code = Column(String(100), nullable=False)
    event_description = Column(Text, nullable=True)
    occurred_at = Column(DateTime(timezone=True), server_default=func.now())

    shipment = relationship("Shipment", back_populates="tracking_events")
