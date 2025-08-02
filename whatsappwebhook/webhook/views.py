# webhook/views.py
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from twilio.twiml.messaging_response import MessagingResponse  # Twilio-specific

# --- WhatsApp Cloud API (Meta) ---
VERIFY_TOKEN = "your_secure_token_123"  # For Meta

@csrf_exempt
def whatsapp_webhook(request):
    # Handle Meta (WhatsApp Cloud API) verification
    if request.method == 'GET':
        mode = request.GET.get('hub.mode')
        token = request.GET.get('hub.verify_token')
        challenge = request.GET.get('hub.challenge')

        if mode == 'subscribe' and token == VERIFY_TOKEN:
            return HttpResponse(challenge, status=200)
        return HttpResponse("Verification failed", status=403)

    # Handle incoming messages (Meta or Twilio)
    elif request.method == 'POST':
        # Check if it's a Twilio request (Twilio sends form-data)
        if 'Body' in request.POST:
            return handle_twilio_message(request)  # Twilio flow
        else:
            return handle_meta_message(request)    # Meta flow

# --- Twilio WhatsApp Handler ---
def handle_twilio_message(request):
    incoming_msg = request.POST.get('Body', '').lower()
    resp = MessagingResponse()

    # Customize responses
    if 'hi' in incoming_msg:
        resp.message("Hello from Twilio! 👋")
    else:
        resp.message("I'm a Twilio bot. Say 'hi'!")

    return HttpResponse(str(resp), content_type='text/xml')

# --- WhatsApp Cloud API (Meta) Handler ---
def handle_meta_message(request):
    data = json.loads(request.body)
    print("Meta message:", data)  # Log to console
    return JsonResponse({"status": "success"}, status=200)

def home(request):
    return HttpResponse("Welcome to WhatsApp Webhook Server! Access /webhook/ for API")