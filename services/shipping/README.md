Shipping Service

Endpoints:
- `POST /shipments` - create shipment
- `POST /shipments/{shipment_id}/tracking` - add tracking event
- `GET /shipments/{shipment_id}/status` - get shipment status and tracking

Run:
  pip install -r requirements.txt
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8005
# Shipping Service

## Responsibility
- Shipment creation and lifecycle management
- Carrier integration, label generation, and tracking updates
- Delivery state orchestration

## APIs
- `POST /shipments`
- `GET /shipments/{id}`
- `GET /shipments/{id}/tracking`

## Database
- PostgreSQL

## Communication
- REST for support and admin use cases
- gRPC for internal order fulfillment workflows
- Publishes `ShipmentCreated`, `TrackingUpdated`, `ShipmentDelivered`
- Uses an Anti-Corruption Layer for carrier integration
