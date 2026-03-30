import os
import uvicorn
from fastapi import FastAPI
from api.webhook import router as webhook_router
import utils.logger as logger

# 1. Initialize FastAPI
app = FastAPI(
    title="WhatsApp Gemini AI Bot",
    description="Bot WhatsApp profesional dengan integrasi Google Gemini AI",
    version="1.0.0"
)

# 2. Setup Logger
log = logger.get_logger()

# 3. Include Webhook Router
app.include_router(webhook_router)

# 4. Root Endpoint
@app.get("/")
async def root():
    return {
        "status": "online",
        "message": "WhatsApp Gemini Bot is running.",
        "version": "1.0.0"
    }

# 5. Start Server (Railway compatible)
if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))  # penting untuk Railway
    log.info(f"Starting server on port {port}...")

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port
    )