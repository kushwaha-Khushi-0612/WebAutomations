from fastapi import FastAPI, Request
from fastapi.responses import Response
from datetime import datetime
import logging

# ── All credentials come from config.py — edit ONLY that file ──
from config import BASE_URL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# ══════════════════════════════════════════════
#  In-memory store for captured OTPs
#  { call_sid: { "otp": "123456", "received_at": "..." } }
# ══════════════════════════════════════════════
otp_store: dict = {}


# ══════════════════════════════════════════════
#  TWIML HELPERS
# ══════════════════════════════════════════════
def twiml_response(content: str) -> Response:
    return Response(content=content, media_type="application/xml")

def xml(body: str) -> str:
    return f'<?xml version="1.0" encoding="UTF-8"?><Response>{body}</Response>'

def say(text: str) -> str:
    # English voice — clear for digit prompts
    return f'<Say voice="alice">{text}</Say>'

def gather_dtmf(action: str, num_digits: int, timeout: int = 10) -> str:
    """Prompt Twilio to collect keypad (DTMF) digits."""
    return (
        f'<Gather action="{BASE_URL}{action}" method="POST" '
        f'numDigits="{num_digits}" timeout="{timeout}" finishOnKey="">'
        f'</Gather>'
    )


# ══════════════════════════════════════════════
#  STEP 1 — Twilio calls you, voice prompts OTP
# ══════════════════════════════════════════════
@app.post("/incoming-call")
async def incoming_call():
    """
    Twilio hits this URL as soon as the call connects.
    We play a voice prompt and open a DTMF Gather waiting for digits.
    """
    body = (
        say("Hello! This is your OTP verification call.")
        + say("Please enter your O T P now, followed by the hash key.")
        + gather_dtmf("/otp-received", num_digits=6, timeout=15)
        # Fallback if nothing is pressed
        + say("We did not receive any input. Goodbye.")
        + "<Hangup/>"
    )
    logger.info("[CALL] Incoming call connected — waiting for OTP digits")
    return twiml_response(xml(body))


# ══════════════════════════════════════════════
#  STEP 2 — Twilio POSTs digits here
# ══════════════════════════════════════════════
@app.post("/otp-received")
async def otp_received(request: Request):
    """
    Twilio sends the pressed digits as form field 'Digits'.
    We log + store them, then confirm to the caller.
    """
    form     = await request.form()
    call_sid = form.get("CallSid", "unknown")
    digits   = form.get("Digits", "")

    if digits:
        # ── Store the OTP ──
        otp_store[call_sid] = {
            "otp":         digits,
            "call_sid":    call_sid,
            "received_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        # ── Print to terminal ──
        print("\n" + "=" * 50)
        print("  ✅  OTP CAPTURED!")
        print("=" * 50)
        print(f"  Call SID  : {call_sid}")
        print(f"  OTP       : {digits}")
        print(f"  Time      : {otp_store[call_sid]['received_at']}")
        print("=" * 50 + "\n")

        logger.info(f"[OTP] CallSid={call_sid} | Digits={digits}")

        body = (
            say(f"Thank you. We received your O T P: {' '.join(digits)}.")
            + say("Verification complete. Goodbye!")
            + "<Hangup/>"
        )
    else:
        # No digits received — retry once
        logger.warning(f"[OTP] No digits received for CallSid={call_sid}")
        body = (
            say("We did not catch your OTP. Please try again.")
            + gather_dtmf("/otp-received", num_digits=6, timeout=15)
            + say("Still no input received. Goodbye.")
            + "<Hangup/>"
        )

    return twiml_response(xml(body))


# ══════════════════════════════════════════════
#  GET /otp-store  — Check all captured OTPs
#  Open in browser: http://localhost:8000/otp-store
# ══════════════════════════════════════════════
@app.get("/otp-store")
async def get_otp_store():
    """Returns all OTPs captured in this session (in-memory)."""
    return {
        "total_captured": len(otp_store),
        "otps": list(otp_store.values()),
    }


# ══════════════════════════════════════════════
#  GET /health  — Quick sanity check
# ══════════════════════════════════════════════
@app.get("/health")
async def health():
    return {
        "status":          "ok",
        "service":         "OTP Call Verification",
        "otps_captured":   len(otp_store),
    }
