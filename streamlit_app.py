import streamlit as st
import requests
from PIL import Image

API_URL = 'http://localhost:8000/predict'

st.title('SmartWaste — Waste Classifier Demo (Synthetic Sample)')

uploaded = st.file_uploader('Upload an image of the item', type=['jpg','jpeg','png'])
if uploaded:
    img = Image.open(uploaded)
    st.image(img, caption='Uploaded image', use_column_width=True)
    if st.button('Classify'):
        files = {'file': (uploaded.name, uploaded.getvalue(), uploaded.type)}
        with st.spinner('Contacting SmartWaste API...'):
            r = requests.post(API_URL, files=files)
        if r.status_code == 200:
            data = r.json()
            pred = data['prediction']
            st.subheader(f"Prediction: {pred['label']} ({pred.get('score',0)*100:.1f}%)")
            st.write(data['disposal'])
        else:
            st.error(f'API error: {r.status_code} - {r.text}')
