# ╔══════════════════════════════════════════════════════╗
# ║        OTP CALL VERIFICATION — CONFIG FILE          ║
# ║  Fill in your details HERE only. Don't touch        ║
# ║  main.py or call_me.py for credentials.             ║
# ║                                                      ║
# ║  BASE_URL: Every time you restart Cloudflare         ║
# ║  tunnel, paste the new https URL here.              ║
# ╚══════════════════════════════════════════════════════╝

# ── Twilio Credentials (from https://console.twilio.com) ──
import os

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")    # From Twilio Console

# ── Phone Numbers ──
TWILIO_NUMBER      = os.getenv("TWILIO_NUMBER")               # Your Twilio number (with +1)
YOUR_NUMBER        = os.getenv("YOUR_NUMBER")              # YOUR mobile number (with +91)

# ── Cloudflare Tunnel URL ──
# Run: cloudflared tunnel --url http://localhost:8000
# Then paste the https://xxxx.trycloudflare.com URL below
BASE_URL           = "https://mere-returned-endorsed-features.trycloudflare.com"
