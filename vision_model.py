import numpy as np
from PIL import image

from tensorflow.keras.applications.resnet50 import (
 ResNet50,
 preprocess_input,
 decode_predictions
)

model = ResNet50(weights="imagenet")

def analyze_image(image):

  image = image.convert("RGB")
  image = image.resize((224,224))
  image_array = np.array(image)
  image_array = np.expand_dims(image_array, axis=0)
  image_array = preprocess_input(image_array)
  predictions = model.predict(image_array, verbose=0)
  results = decode_predictions(predictions, top=3)[0]
  return results
