from fastapi import FastAPI
from api import auth, advisory, climate, market, community, sms_ivr

app = FastAPI(title="Rural AI Platform")

app.include_router(auth.router, prefix="/auth")
app.include_router(advisory.router, prefix="/advisory")
app.include_router(climate.router, prefix="/climate")
app.include_router(market.router, prefix="/market")
app.include_router(community.router, prefix="/community")
app.include_router(sms_ivr.router, prefix="/sms")

@app.get("/")
def root():
    return {"status": "Rural AI Platform running"}
