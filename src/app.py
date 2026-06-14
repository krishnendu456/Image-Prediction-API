from fastapi import FastAPI, UploadFile, File
from PIL import Image
import tensorflow as tf
import numpy as np
import io

app = FastAPI(
    title="Image Prediction API"
)

# Load Model

model = tf.keras.models.load_model(
    "model/image_classifier.h5"
)

classes = [
    "airplane",
    "automobile",
    "bird",
    "cat",
    "deer",
    "dog",
    "frog",
    "horse",
    "ship",
    "truck"
]

@app.get("/")
def home():

    return {
        "message":
        "Image Classification API Running"
    }

@app.post("/predict")
async def predict(
    file: UploadFile = File(...)
):

    image_bytes = await file.read()

    image = Image.open(
        io.BytesIO(image_bytes)
    )

    image = image.resize(
        (32,32)
    )

    image = np.array(image)

    image = image / 255.0

    image = np.expand_dims(
        image,
        axis=0
    )

    prediction = model.predict(
        image
    )

    probabilities = tf.nn.softmax(
        prediction[0]
    )

    predicted_class = np.argmax(
        probabilities
    )

    confidence = float(
        np.max(probabilities)
    )

    return {

        "prediction":
        classes[predicted_class],

        "confidence":
        round(confidence,4)
    }