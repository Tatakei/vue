from fastapi import FastAPI
import datetime

def unix_timestamp():
    now = datetime.datetime.now()
    ut = int(now.timestamp() * 1000)
    return ut

app = FastAPI()

@app.get('/debug')
def read_debug():
    return {"debug": "Read Debug"}

@app.put('/debug')

@app.get('/')
def read_root():
    ut = unix_timestamp()

    return {
        "status": 200,
        "time": ut,
    }

@app.get('/v2/skyblock/')