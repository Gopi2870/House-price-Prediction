# 🏠 3D House Price Prediction

An interactive **3D House Price Prediction** web application built with **Flask**, **scikit-learn**, and **Three.js**. Adjust house parameters in real time to morph a procedural 3D house model and predict its estimated market price.

## ✨ Features

- **Interactive 3D House Model**: Dynamically updates in real time as you change:
  - **Overall Quality** (`1–10`) — adjusts architectural finish and material richness
  - **Living Area** (`400–10,000 sq ft`) — scales footprint and adds a second story for larger homes
  - **Garage Cars** (`0–6`) & **Garage Area** (`0–2,500 sq ft`) — resizes the attached garage and bay doors
  - **Basement Area** (`0–6,000 sq ft`) — adjusts the raised foundation/basement level
  - **Year Built** (`1850–2030`) — shifts architectural style between classic and modern
- **3D Camera & Lighting Controls**:
  - Orbit, zoom, and pan with mouse/touch (`OrbitControls`)
  - **Auto-Rotate** toggle, **Reset View**, and **Day / Night** lighting mode
- **Quick Presets**: One-click *Starter*, *Family*, and *Luxury Villa* configurations
- **Prediction History**: Compare recent predictions side-by-side in the HUD
- **JSON API**: `POST /api/predict` endpoint for seamless predictions without page reloads

## 🛠️ Tech Stack

- **Backend**: Python, Flask, NumPy, scikit-learn (`house_price_model.pkl`)
- **Frontend**: HTML5, CSS3 (Glassmorphic HUD), Three.js (`0.160.0`)

## 🚀 Getting Started

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **(Optional) Train the model**:
   ```bash
   python train_model.py
   ```

3. **Run the Flask app**:
   ```bash
   python app.py
   ```

4. **Open in your browser**:
   Navigate to `http://127.0.0.1:5000`.

## 📡 API Endpoints

- `GET /health` — Service health check
- `GET /api/endpoints` — List available API endpoints
- `GET /api/model-info` — Model type and feature schema
- `GET /api/model-importance` — Sorted feature coefficients
- `GET /api/presets` & `GET /api/presets/<preset_id>` — House presets
- `GET /api/currencies` — Supported currency codes
- `GET /api/metrics` & `GET /api/history` — In-memory metrics and history
- `POST /api/predict` & `POST /api/predict/batch` — Single and batch predictions
- `POST /api/compare` — Compare multiple house prices
- `POST /api/export/csv` — Export predictions as CSV
- `POST /api/affordability` — Monthly mortgage estimator

## 🧪 Running Tests

```bash
python -m unittest discover -s tests -v
```
