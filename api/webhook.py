from fastapi import APIRouter, Request, HTTPException
from config import settings
from handlers.message_handler import message_handler
import utils.logger as logger

# Initialize router and logger
router = APIRouter()
log = logger.get_logger()

@router.get("/webhook")
async def verify_webhook(request: Request):
    params = request.query_params

    mode = params.get("hub.mode")
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")

    if mode == "subscribe" and token == settings.WHATSAPP_VERIFY_TOKEN:
        log.info("Webhook berhasil diverifikasi oleh Meta")
        return challenge   # <<< ini yang diperbaiki

    raise HTTPException(status_code=403, detail="Verification failed")

@router.post("/webhook")
async def receive_webhook(request: Request):
    """
    Menerima sinyal pesan masuk dari WhatsApp Cloud API secara real-time.
    """
    body = await request.json()
    log.info(f"Menerima Webhook: {body}")

    try:
        # 1. Cek isi data webhook
        if not body.get("entry") or not body["entry"][0].get("changes") or not body["entry"][0]["changes"][0].get("value"):
            return {"status": "ignored"}
        
        value = body["entry"][0]["changes"][0]["value"]
        
        # 2. Ambil data pesan yang relevan
        if "messages" in value:
            message = value["messages"][0]
            from_number = message["from"]
            message_text = message.get("text", {}).get("body", "")
            message_id = message["id"]
            
            # 3. Proses pesan masuk melalui message_handler
            if message_text:
                await message_handler.process_incoming_message(from_number, message_text, message_id)
                
        return {"status": "ok"}
    except Exception as e:
        log.error(f"Error saat memproses webhook: {e}")
        return {"status": "error", "message": str(e)}
