import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

CAT_FACT_API_URL = "https://catfact.ninja/fact"

app = FastAPI()

# Create a single AsyncClient instance to be reused
async_client = httpx.AsyncClient(timeout=10.0)

# CORS configuration
# Get allowed origins from environment variable, fallback to localhost for development
allowed_origins = os.getenv(
    "ALLOWED_ORIGINS", "http://localhost,http://127.0.0.1"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["Content-Type", "Authorization"],
)


class User(BaseModel):
    email: str
    name: str
    stack: str


class ProfileResponse(BaseModel):
    status: str
    user: User
    timestamp: str
    fact: str


@app.get("/me", response_model=ProfileResponse)
async def get_my_profile():
    """
    Returns profile information along with a dynamic cat fact.
    """
    try:
        # Fetch a random cat fact
        response = await async_client.get(CAT_FACT_API_URL)
        response.raise_for_status()
        cat_fact = response.json().get(
            "fact", "Could not fetch a cat fact."
        )
    except (httpx.RequestError, httpx.HTTPStatusError) as e:
        # Handle external API failures gracefully
        cat_fact = "Failed to fetch cat fact. Please try again later."

    # Get current UTC time in ISO 8601 format
    current_utc_time = (
        datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    )

    # Personal information from environment variables
    user_info = User(
        email=os.getenv("USER_EMAIL", "default_email@example.com"),
        name=os.getenv("USER_NAME", "Default Name"),
        stack=os.getenv("USER_STACK", "Python/FastAPI"),
    )

    return ProfileResponse(
        status="success",
        user=user_info,
        timestamp=current_utc_time,
        fact=cat_fact,
    )


if __name__ == "__main__":
    import uvicorn
    import asyncio

    async def shutdown_async_client():
        await async_client.aclose()

    try:
        uvicorn.run(app, host="0.0.0.0", port=8000)
    finally:
        asyncio.run(shutdown_async_client())
