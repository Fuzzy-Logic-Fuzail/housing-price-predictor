
# Insurance Purchase Predictor

A machine learning model that predicts how likely a person is to buy insurance based on their age, served through a REST API and deployed to the cloud.

**Live API docs:** https://housing-price-predictor-qc2e.onrender.com/docs
**Live demo page:** https://fuzzy-logic-fuzail.github.io/housing-price-predictor/

> Note: the free hosting tier sleeps when idle, so the first request can take up to a minute.

## What it does

You send an age, the API returns a score between 0 and 1. A higher score means the person is more likely to have bought insurance.

## Tech stack

- **Python**, **scikit-learn** (Decision Tree Regressor)
- **FastAPI** for the REST API
- **HTML + JavaScript** (`fetch`) for the frontend
- **Docker** for packaging
- **Render** for deployment

## How it works

```
Frontend (index.html)  →  FastAPI (califor.py)  →  Model (model.pkl)  →  Prediction
```

1. The user types an age in the web page.
2. JavaScript sends it as JSON to the `/predict` endpoint.
3. FastAPI loads the trained model and returns the score.
4. The page displays the result.

## API usage

**POST** `/predict`

Request:
```json
{ "age": 30 }
```

Response:
```json
{ "prediction": 0.4 }
```

## Run it locally

```bash
pip install -r requirements.txt
python -m uvicorn califor:app --reload
```
Then open http://127.0.0.1:8000/docs and try the `/predict` endpoint.

## Run it with Docker

```bash
docker build -t insurance-api .
docker run -p 8000:8000 insurance-api
```

## Project files

| File | Purpose |
|---|---|
| `califor.py` | FastAPI app with the `/predict` endpoint |
| `model.pkl` | Trained Decision Tree model |
| `index.html` | Frontend page |
| `Dockerfile` | Container setup |
| `requirements.txt` | Python dependencies |

## What I learned

- Training a scikit-learn model and saving it with joblib
- Building and testing a REST API with FastAPI and Pydantic
- Connecting a frontend to a backend with `fetch` and handling CORS
- Containerizing an app with Docker and deploying it on Render

## Future improvements

- Add more input features (income, family size) for better predictions
- Add model evaluation metrics (accuracy, confusion matrix)
- Add input validation and error messages on the frontend
