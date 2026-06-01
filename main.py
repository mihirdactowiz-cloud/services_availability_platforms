import uvicorn
from fastapi import FastAPI
from fastapi import HTTPException
from services_availability_platforms.blinkit import blinkit_serviceable
from services_availability_platforms.swiggy_instamart import swiggy_serviceable
from services_availability_platforms.zomato_delivery import zomato_serviceable

app = FastAPI()

@app.get("/check-delivery")
def check_delivery(address: str):

    try:
        blinkit = blinkit_serviceable(address)
    except Exception:
        blinkit = False

    try:
        swiggy = swiggy_serviceable(address)
    except Exception:
        swiggy = False

    try:
        zomato = zomato_serviceable(address)
    except Exception:
        zomato = False

    return {
        "success": True,
        "address": address,
        "platforms": {
            "blinkit": blinkit,
            "swiggy_instamart": swiggy,
            "zomato": zomato
        }
    }

if __name__ == "__main__":

    uvicorn.run(
        "main:app",
        host="localhost",
        port=8000,
        reload=True
    )