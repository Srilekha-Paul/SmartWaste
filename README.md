# SmartWaste — AI-Powered Waste Sorting & Recycling Assistant (Demo ZIP)

This package includes:
- Project skeleton (API, training script, Streamlit demo)
- A small synthetic sample dataset (5 classes, 5 images each) for quick testing
- A ready-to-run Jupyter notebook `train_notebook.ipynb` that demonstrates training on the sample dataset
- Dockerfile and requirements.txt

**How to use (quick):**
1. Unzip and open the folder.
2. Create and activate a venv: `python -m venv venv && source venv/bin/activate` (or Windows equivalent).
3. Install dependencies: `pip install -r requirements.txt`.
4. Run the Streamlit demo (after starting the API): `streamlit run streamlit_app.py`.
5. Run the API locally: `uvicorn api.app:app --reload --port 8000`.
6. To try training, open `train_notebook.ipynb` in Jupyter and run the cells (it uses MobileNetV2; you can run on CPU for the small synthetic dataset).

Note: The included dataset is synthetic (colored labeled images) for demo/testing only. Replace with TrashNet or your own images for real training.
