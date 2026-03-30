import requests
from config import settings
import utils.logger as logger

# Initialize Logger
log = logger.get_logger()

class WhatsAppService:
    def __init__(self):
        self.api_url = f"https://graph.facebook.com/v19.0/{settings.WHATSAPP_PHONE_NUMBER_ID}/messages"
        self.headers = {
            "Authorization": f"Bearer {settings.WHATSAPP_ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

    def send_text_message(self, recipient_number: str, message_text: str):
        """
        Mengirim pesan teks ke WhatsApp melalui Meta Cloud API.
        """
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": recipient_number,
            "type": "text",
            "text": {"body": message_text}
        }
        
        try:
            log.info(f"Mengirim pesan ke {recipient_number}: {message_text[:50]}...")
            response = requests.post(self.api_url, headers=self.headers, json=payload)
            response.raise_for_status()
            log.info("Pesan terkirim.")
            return True
        except requests.exceptions.HTTPError as e:
            log.error(f"Gagal mengirim pesan: {e.response.text}")
            return False
        except Exception as e:
            log.error(f"Error pada WhatsAppService: {e}")
            return False

    def send_image_message(self, recipient_number: str, image_url: str, caption: str = ""):
        """
        Mengirim pesan gambar ke WhatsApp.
        """
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": recipient_number,
            "type": "image",
            "image": {
                "link": image_url,
                "caption": caption
            }
        }
        
        try:
            log.info(f"Mengirim gambar ke {recipient_number} dengan caption: {caption}")
            response = requests.post(self.api_url, headers=self.headers, json=payload)
            response.raise_for_status()
            return True
        except Exception as e:
            log.error(f"Gagal mengirim gambar: {e}")
            return False

    def mark_as_read(self, message_id: str):
        """
        Menandai pesan sebagai 'telah dibaca' di sisi dashboard Meta.
        """
        payload = {
            "messaging_product": "whatsapp",
            "status": "read",
            "message_id": message_id
        }
        try:
            requests.post(self.api_url, headers=self.headers, json=payload)
        except Exception as e:
            log.error(f"Gagal menandai pesan sebagai telah dibaca: {e}")

# Inisialisasi service
whatsapp_service = WhatsAppService()
