import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load your trained model
model = load_model("model.h5")

# IMPORTANT: Match this with your dataset folder names
classes = ['cardboard', 'glass', 'metal', 'paper', 'plastic']

def predict_bin(img_path):
    img = image.load_img(img_path, target_size=(128, 128))  # same size as training
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0

    prediction = model.predict(img_array)
    result = classes[np.argmax(prediction)]

    return result