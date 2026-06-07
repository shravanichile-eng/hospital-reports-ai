"""Data models for the Hospital Reports Analysis API"""

from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    message: str
    version: str


class ReportAnalysisRequest(BaseModel):
    """Request model for report analysis"""
    report_text: str
    patient_id: Optional[str] = None
    report_date: Optional[str] = None


class PatientInfo(BaseModel):
    """Patient information extracted from report"""
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    patient_id: Optional[str] = None
    date_of_birth: Optional[str] = None


class ConditionDetection(BaseModel):
    """Detected medical condition"""
    condition: str
    confidence: float
    symptoms: List[str] = []
    icd_code: Optional[str] = None


class MedicationInfo(BaseModel):
    """Medication information"""
    name: str
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    route: Optional[str] = None


class ReportAnalysisResponse(BaseModel):
    """Response model for report analysis"""
    patient_info: Optional[PatientInfo] = None
    conditions_detected: List[ConditionDetection] = []
    medications: List[MedicationInfo] = []
    summary: str
    risk_level: str  # "low", "medium", "high", "critical"
    risk_score: float  # 0.0 to 1.0
    recommended_actions: List[str] = []
    key_findings: List[str] = []
    analysis_timestamp: datetime = datetime.now()


class ExtractionRequest(BaseModel):
    """Request for information extraction"""
    report_text: str


class ConditionDetectionRequest(BaseModel):
    """Request for condition detection"""
    symptoms: str
    additional_info: Optional[str] = None


class RiskAssessmentRequest(BaseModel):
    """Request for risk assessment"""
    conditions: List[str]
    age: Optional[int] = None
    comorbidities: Optional[List[str]] = None


class RiskAssessmentResponse(BaseModel):
    """Risk assessment response"""
    risk_level: str
    risk_score: float
    factors: Dict[str, float]
    recommendations: List[str]
