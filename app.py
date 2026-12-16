# import libararies
import streamlit as st
import tensorflow as tf
import numpy as np 
from PIL import image,imageOps

# Load trained CNN model
model = tf.keras.models.load_model("mnist_cnn.keras")
#create Web application 
st.tittle("MNIST Digit Classifier")

#upload image
upload_file - st.file_uploader(
  "Upload Image"
  type = ["png","jpg","image"]
)
# process upload image 

if upload_file is not Non:
image - Image.open(upload_).convert("L")
st. image(image,caption - "upload Image")
image = resize ((28,28))

#convert image to array

image_array - 255-image_array

# normalize image 

image_array = image_array/255.0

#reshape image 
image_array = image_array.reshape (1,28,28,1)

#predict image 
prediction = model.predict (image_array)
predict_digit = np.argmax(predication)*100

#Display result

st. sucess(f"predict digit:{predict_digit}")
st.write(f"Confidence"{confidents:.2f}%")
















