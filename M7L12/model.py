import tf_keras as keras  # Importowanie tf-keras – wersja Keras kompatybilna z modelami .h5
from tf_keras.models import load_model  # Importowanie funkcji load_model z tf_keras, która pomaga nam z otwarciem modelu
from PIL import Image, ImageOps  # Instalowanie pillow zamiast PIL
import numpy as np

def get_class(image,model,lables):
  np.set_printoptions(suppress=True)

  model = load_model(model, compile=False)


  class_names = open(lables, "r").readlines()


  data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

  size = (224, 224)
  image = image.convert("RGB")
  image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

  image_array = np.asarray(image)

  normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1


  data[0] = normalized_image_array

  prediction = model.predict(data)
  index = np.argmax(prediction)
  class_name = class_names[index]
  confidence_score = prediction[0][index]
  return class_name[2:], confidence_score

#image = Image.open("arbuz_1.jpg")

#print(get_class(image,"keras_model.h5","labels.txt"))