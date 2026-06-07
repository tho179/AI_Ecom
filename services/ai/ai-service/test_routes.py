import sys
import os
sys.path.insert(0, r"d:\AI_Ecommerce\services\ai\ai-service")
from app.main import app

for route in app.routes:
    print(route.path)
