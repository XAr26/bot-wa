from services.whatsapp_service import whatsapp_service
import utils.logger as logger

# Initialize Logger
log = logger.get_logger()

class CommandHandler:
    def handle_command(self, recipient_number: str, command: str, args: str = ""):
        """
        Logika untuk menangani perintah diawali dengan slash (/).
        """
        command = command.lower()

        if command == "/start":
            return self.send_welcome_message(recipient_number)
        elif command == "/help":
            return self.send_help_message(recipient_number)
        elif command == "/ai":
            return f"Silakan tanyakan apa saja kepada AI, {args}"
        else:
            return f"Perintah {command} tidak ditemukan. Ketik /help untuk bantuan."

    def send_welcome_message(self, recipient_number: str):
        message = (
            "Halo! Selamat datang di Bot WhatsApp Gemini.\n\n"
            "Saya adalah asisten AI yang siap membantu Anda.\n"
            "Ketik /help untuk melihat daftar perintah."
        )
        whatsapp_service.send_text_message(recipient_number, message)
        return "Pesan selamat datang dikirim."

    def send_help_message(self, recipient_number: str):
        message = (
            "Daftar perintah yang tersedia:\n"
            "1. /start - Memulai percakapan\n"
            "2. /help - Menampilkan menu bantuan\n"
            "3. /ai [pertanyaan] - Menanyakan sesuatu ke Gemini AI\n\n"
            "Atau kirimkan pesan teks langsung untuk ngobrol dengan AI."
        )
        whatsapp_service.send_text_message(recipient_number, message)
        return "Menu bantuan dikirim."

# Inisialisasi handler
command_handler = CommandHandler()
