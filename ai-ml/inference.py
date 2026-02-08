from fastapi import FastAPI
import tensorflow as tf
import numpy as np

app = FastAPI()

crop_model = tf.keras.models.load_model("models/crop_model")

@app.post("/infer")
def infer(data: dict):
    x = np.array([[data["ph"], data["moisture"],
                   data["nitrogen"], data["rainfall"]]])
    pred = crop_model.predict(x)
    crop_id = int(pred.argmax())
    return {"recommended_crop_id": crop_id, "confidence": float(pred.max())}
