from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI(title="Big Gauap Empire API", version="1.0.0")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Product Models
class Product(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    price: float
    image_url: str
    category: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    image_url: str
    category: str

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    image_url: Optional[str] = None
    category: Optional[str] = None

# Contact Models
class ContactSubmission(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    message: str
    submitted_at: datetime = Field(default_factory=datetime.utcnow)

class ContactCreate(BaseModel):
    name: str
    email: str
    message: str

# Legacy Status Check Models (keeping for compatibility)
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str

# Product Endpoints
@api_router.get("/products", response_model=List[Product])
async def get_products():
    """Get all products"""
    try:
        products = await db.products.find().to_list(1000)
        return [Product(**product) for product in products]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching products: {str(e)}")

@api_router.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: str):
    """Get a specific product by ID"""
    try:
        product = await db.products.find_one({"id": product_id})
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return Product(**product)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching product: {str(e)}")

@api_router.post("/products", response_model=Product)
async def create_product(product: ProductCreate):
    """Create a new product"""
    try:
        product_dict = product.dict()
        product_obj = Product(**product_dict)
        await db.products.insert_one(product_obj.dict())
        return product_obj
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating product: {str(e)}")

@api_router.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: str, product_update: ProductUpdate):
    """Update a product"""
    try:
        existing_product = await db.products.find_one({"id": product_id})
        if not existing_product:
            raise HTTPException(status_code=404, detail="Product not found")
        
        update_data = {k: v for k, v in product_update.dict().items() if v is not None}
        if update_data:
            await db.products.update_one({"id": product_id}, {"$set": update_data})
        
        updated_product = await db.products.find_one({"id": product_id})
        return Product(**updated_product)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating product: {str(e)}")

@api_router.delete("/products/{product_id}")
async def delete_product(product_id: str):
    """Delete a product"""
    try:
        result = await db.products.delete_one({"id": product_id})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")
        return {"message": "Product deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting product: {str(e)}")

# Contact Endpoints
@api_router.post("/contact", response_model=ContactSubmission)
async def submit_contact(contact: ContactCreate):
    """Submit a contact form"""
    try:
        contact_dict = contact.dict()
        contact_obj = ContactSubmission(**contact_dict)
        await db.contact_submissions.insert_one(contact_obj.dict())
        return contact_obj
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error submitting contact form: {str(e)}")

@api_router.get("/contact", response_model=List[ContactSubmission])
async def get_contact_submissions():
    """Get all contact submissions (admin endpoint)"""
    try:
        submissions = await db.contact_submissions.find().sort("submitted_at", -1).to_list(1000)
        return [ContactSubmission(**submission) for submission in submissions]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching contact submissions: {str(e)}")

# Initialize products endpoint
@api_router.post("/init-products")
async def initialize_products():
    """Initialize the store with default products"""
    try:
        # Check if products already exist
        existing_count = await db.products.count_documents({})
        if existing_count > 0:
            return {"message": f"Products already initialized. Found {existing_count} products."}
        
        # Default products for Big Gauap Empire
        default_products = [
            {
                "name": "Motivational Hoodie",
                "description": "Rise & Grind motivational hoodie - perfect for the hustle. Comfortable, stylish, and inspiring.",
                "price": 55.00,
                "image_url": "/images/hoodie1.jpg",  # Will be updated with real images
                "category": "hoodies"
            },
            {
                "name": "Inspirational Tee",
                "description": "Rise & Grind inspirational t-shirt - wear your motivation. High-quality cotton blend.",
                "price": 35.00,
                "image_url": "/images/tee1.jpg",  # Will be updated with real images
                "category": "tees"
            },
            {
                "name": "Signature Sneakers",
                "description": "Rise & Grind signature sneakers - step into greatness. Premium comfort and style.",
                "price": 120.00,
                "image_url": "/images/sneakers1.jpg",  # Will be updated with real images
                "category": "sneakers"
            }
        ]
        
        products_to_insert = []
        for product_data in default_products:
            product_obj = Product(**product_data)
            products_to_insert.append(product_obj.dict())
        
        await db.products.insert_many(products_to_insert)
        return {"message": f"Successfully initialized {len(products_to_insert)} products"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error initializing products: {str(e)}")

# Legacy endpoints (keeping for compatibility)
@api_router.get("/")
async def root():
    return {"message": "Big Gauap Empire API - Rise & Grind"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()