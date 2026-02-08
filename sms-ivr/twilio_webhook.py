from fastapi import FastAPI
from twilio.twiml.messaging_response import MessagingResponse

app = FastAPI()

@app.post("/sms")
def sms():
    resp = MessagingResponse()
    resp.message("আপনার কৃষি পরামর্শ পাঠানো হচ্ছে")
    return str(resp)
