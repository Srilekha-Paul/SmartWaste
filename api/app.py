from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from PIL import Image
import io
from .model_utils import WasteModel
from pathlib import Path

app = FastAPI(title='SmartWaste API')
model = WasteModel()

from ..utils.recycling_db import get_disposal_info

@app.post('/predict')
async def predict(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents))
    res = model.predict(image)
    info = get_disposal_info(res['label'])
    return JSONResponse({'prediction': res, 'disposal': info})

@app.get('/')
def root():
    return {'status': 'ok', 'message': 'SmartWaste API up'}
