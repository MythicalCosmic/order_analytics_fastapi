from fastapi import FastAPI
from fastapi.responses import JSONResponse


app = FastAPI()


@app.get('/health')
async def check_health():
    return JSONResponse({'success': True, 'health': 'ok'}, status_code=200)