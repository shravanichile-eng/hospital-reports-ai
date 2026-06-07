"""Tests for Hospital Reports API"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_health():
    """Test health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_analyze_report():
    """Test report analysis endpoint"""
    report = """Patient: John Doe, Age: 45
    Chief Complaint: Fever and cough for 3 days
    Diagnosis: COVID-19
    Medications: Paracetamol 500mg
    """
    
    response = client.post(
        "/api/analyze",
        json={"report_text": report}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "conditions_detected" in data
    assert "risk_level" in data


def test_detect_conditions():
    """Test condition detection endpoint"""
    response = client.post(
        "/api/detect-conditions",
        json={"symptoms": "fever and cough"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_assess_risk():
    """Test risk assessment endpoint"""
    response = client.post(
        "/api/assess-risk",
        json={
            "conditions": ["COVID-19", "Pneumonia"],
            "age": 45
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "risk_level" in data
    assert "risk_score" in data
