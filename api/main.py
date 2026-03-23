from fastapi import FastAPI , File, UploadFile
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uvicorn
import numpy as np
from PIL import Image
from io import BytesIO
import tensorflow as tf
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="frontend",html=True) , name="static")

@app.get("/")
async def read_index():
    return FileResponse("frontend/base.html")

Model = tf.keras.models.load_model("model/tomato_disease_model_v1.0.h5")
Class_names = [ 'Early_blight', 'Late_blight', 'Healthy']

@app.get("/startup")
async def startup():
    return "Hello, World!"

def read_file_as_image(data) -> np.ndarray:
    image = Image.open(BytesIO(data))
    return np.array(image)

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    bytes = await file.read()
    image = read_file_as_image(bytes)
    img_batch = np.expand_dims(image, 0)
    predictions = Model.predict(img_batch)
    predicted_class = Class_names[np.argmax(predictions[0])]
    confidence = np.max(predictions[0])
    return {
        'class': predicted_class,
        'confidence': float(confidence) 
    }

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
