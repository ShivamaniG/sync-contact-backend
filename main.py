from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Contact(BaseModel):
    name: str
    phone: str

@app.post("/api/sync")
async def sync_contacts(contacts: List[Contact]):
    """
    Receives contacts from mobile app and syncs them
    """
    print(f"Received {len(contacts)} contacts")
    
    # Log first few contacts for debugging
    for i, contact in enumerate(contacts[:5]):
        print(f"{i+1}. {contact.name}: {contact.phone}")
    
    # Here you would typically:
    # - Save to database
    # - Process/validate data
    # - Sync with other services
    
    return {
        "status": "success",
        "count": len(contacts),
        "message": f"Successfully synced {len(contacts)} contacts"
    }

@app.get("/")
async def root():
    return {"message": "Contact Sync API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)