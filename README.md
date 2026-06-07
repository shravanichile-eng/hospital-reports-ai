# Hospital Reports AI Analysis System

An AI-powered system to automatically analyze hospital reports, extract key medical information, detect conditions, and generate insights.

## Features

✅ **Medical Report Analysis** - Extract key information from hospital documents
✅ **Condition Detection** - Identify medical conditions and symptoms using NLP
✅ **Report Summarization** - Generate concise summaries of medical reports
✅ **Risk Assessment** - Predict severity levels and health risks
✅ **Data Extraction** - Parse patient info, medications, diagnoses
✅ **REST API** - Easy-to-use FastAPI endpoints

## Tech Stack

- **Python 3.9+**
- **TensorFlow / Transformers** - NLP models
- **FastAPI** - REST API framework
- **Pandas** - Data processing
- **Scikit-learn** - ML utilities
- **PyPDF2** - PDF parsing

## Project Structure

```
hospital-reports-ai/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI main app
│   ├── models.py               # Data models
│   └── routes.py               # API endpoints
├── ml_models/
│   ├── __init__.py
│   ├── text_analyzer.py        # NLP analysis
│   ├── condition_detector.py   # Disease detection
│   └── risk_predictor.py       # Risk assessment
├── tests/
│   └── test_api.py
├── requirements.txt
├── config.py
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Installation

```bash
# Clone repository
git clone https://github.com/shravanichile-eng/hospital-reports-ai.git
cd hospital-reports-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app.main:app --reload
```

## Quick Start

The API will be available at: **http://localhost:8000**

### Interactive API Documentation
Visit: **http://localhost:8000/docs** (Swagger UI)

## API Usage

### 1. Analyze Hospital Report

```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "report_text": "Patient: John Doe, Age: 45. Chief Complaint: Fever and cough. Diagnosis: COVID-19. Medications: Paracetamol 500mg"
  }'
```

### 2. Extract Key Information

```bash
curl -X POST "http://localhost:8000/api/extract" \
  -H "Content-Type: application/json" \
  -d '{
    "report_text": "Patient: Jane Smith, Age: 52. Medications: Aspirin 500mg, Metformin 1000mg"
  }'
```

### 3. Detect Medical Conditions

```bash
curl -X POST "http://localhost:8000/api/detect-conditions" \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "fever, cough, difficulty breathing"
  }'
```

### 4. Assess Health Risk

```bash
curl -X POST "http://localhost:8000/api/assess-risk" \
  -H "Content-Type: application/json" \
  -d '{
    "conditions": ["COVID-19", "Pneumonia"],
    "age": 45
  }'
```

## Sample Response

```json
{
  "patient_info": {
    "name": "John Doe",
    "age": 45,
    "gender": "Male"
  },
  "conditions_detected": [
    {
      "condition": "COVID-19",
      "confidence": 0.92,
      "symptoms": ["fever", "cough", "difficulty breathing"]
    }
  ],
  "risk_level": "high",
  "risk_score": 0.78
}
```

## Docker Support

```bash
docker build -t hospital-reports-ai .
docker run -p 8000:8000 hospital-reports-ai
```

## Testing

```bash
pytest tests/ -v
```

## License

MIT License
