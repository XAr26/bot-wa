from handlers.command_handler import command_handler
from services.gemini_service import gemini_service
from services.whatsapp_service import whatsapp_service
import utils.logger as logger

# Initialize Logger
log = logger.get_logger()

class MessageHandler:
    async def process_incoming_message(self, recipient_number: str, text: str, message_id: str):

        # 1. Cek apakah ini command
        if text.startswith("/"):
            parts = text.split(" ", 1)
            command = parts[0]
            args = parts[1] if len(parts) > 1 else ""

            response = command_handler.handle_command(recipient_number, command, args)
            log.info(f"Command processed: {response}")
            return

        # 2. Kalau bukan command → kirim ke AI
        log.info(f"Memproses chat AI untuk {recipient_number}...")

        ai_reply = await gemini_service.generate_response(text)

        # 3. Kirim balasan ke WhatsApp
        await whatsapp_service.send_text_message(recipient_number, ai_reply)

        log.info(f"Pesan AI dikirim ke {recipient_number}.")

# Inisialisasi handler
message_handler = MessageHandler()
