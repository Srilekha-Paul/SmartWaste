from pathlib import Path
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
from PIL import Image
import json

MODEL_PATH = Path(__file__).resolve().parents[1] / 'models' / 'waste_classifier.h5'

class WasteModel:
    def __init__(self, model_path=None):
        model_path = model_path or MODEL_PATH
        # For the demo ZIP we do not include a real trained model.
        self.model = None
        # Try to load class mapping
        mapping_file = Path(model_path).parent / 'class_indices.json'
        if mapping_file.exists():
            with open(mapping_file) as f:
                self.class_indices = json.load(f)
            self.idx_to_class = {int(v): k for k, v in self.class_indices.items()}
        else:
            # fallback mapping used for demo (must match sample dataset below)
            self.idx_to_class = {0: 'plastic', 1: 'glass', 2: 'paper', 3: 'metal', 4: 'organic'}

    def preprocess(self, image: Image.Image, target_size=(224,224)):
        image = image.convert('RGB').resize(target_size)
        arr = img_to_array(image) / 255.0
        return np.expand_dims(arr, 0)

    def predict(self, image: Image.Image):
        # Demo prediction: always returns 'plastic' with low confidence if no model available.
        if self.model is None:
            return {'label': 'plastic', 'score': 0.35}
        x = self.preprocess(image)
        probs = self.model.predict(x)[0]
        idx = int(probs.argmax())
        label = self.idx_to_class[idx] if self.idx_to_class else str(idx)
        return {'label': label, 'score': float(probs[idx])}
