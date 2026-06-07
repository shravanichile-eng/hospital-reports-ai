"""API routes for Hospital Reports Analysis"""

from fastapi import APIRouter, HTTPException
from app.models import (
    ReportAnalysisRequest,
    ReportAnalysisResponse,
    PatientInfo,
    ConditionDetection,
    MedicationInfo,
    ExtractionRequest,
    ConditionDetectionRequest,
    RiskAssessmentRequest,
    RiskAssessmentResponse
)
from ml_models.text_analyzer import analyze_report_text
from ml_models.condition_detector import detect_conditions
from ml_models.risk_predictor import assess_risk
from datetime import datetime

router = APIRouter(prefix="/api", tags=["analysis"])


@router.post("/analyze", response_model=ReportAnalysisResponse)
async def analyze_report(request: ReportAnalysisRequest):
    """
    Analyze a hospital report and extract key information.
    """
    try:
        if not request.report_text or len(request.report_text.strip()) == 0:
            raise HTTPException(status_code=400, detail="Report text cannot be empty")
        
        analysis = analyze_report_text(request.report_text)
        conditions = detect_conditions(request.report_text)
        condition_names = [c["condition"] for c in conditions]
        risk_assessment = assess_risk(condition_names)
        
        return ReportAnalysisResponse(
            patient_info=PatientInfo(
                name=analysis.get("patient_name"),
                age=analysis.get("age"),
                gender=analysis.get("gender"),
                patient_id=request.patient_id
            ),
            conditions_detected=[
                ConditionDetection(
                    condition=c["condition"],
                    confidence=c["confidence"],
                    symptoms=c.get("symptoms", [])
                )
                for c in conditions
            ],
            medications=[
                MedicationInfo(
                    name=m["name"],
                    dosage=m.get("dosage"),
                    frequency=m.get("frequency")
                )
                for m in analysis.get("medications", [])
            ],
            summary=analysis.get("summary", "Unable to generate summary"),
            risk_level=risk_assessment["risk_level"],
            risk_score=risk_assessment["risk_score"],
            recommended_actions=risk_assessment.get("recommendations", []),
            key_findings=analysis.get("key_findings", []),
            analysis_timestamp=datetime.now()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.post("/extract")
async def extract_information(request: ExtractionRequest):
    """
    Extract structured information from hospital report.
    """
    try:
        analysis = analyze_report_text(request.report_text)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Extraction failed: {str(e)}")


@router.post("/detect-conditions", response_model=list[ConditionDetection])
async def detect_medical_conditions(request: ConditionDetectionRequest):
    """
    Detect medical conditions based on symptoms.
    """
    try:
        conditions = detect_conditions(request.symptoms)
        return [
            ConditionDetection(
                condition=c["condition"],
                confidence=c["confidence"],
                symptoms=c.get("symptoms", [])
            )
            for c in conditions
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Detection failed: {str(e)}")


@router.post("/assess-risk", response_model=RiskAssessmentResponse)
async def assess_patient_risk(request: RiskAssessmentRequest):
    """
    Assess health risk based on conditions and patient factors.
    """
    try:
        risk_data = assess_risk(
            request.conditions,
            age=request.age,
            comorbidities=request.comorbidities
        )
        return RiskAssessmentResponse(
            risk_level=risk_data["risk_level"],
            risk_score=risk_data["risk_score"],
            factors=risk_data.get("factors", {}),
            recommendations=risk_data.get("recommendations", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Risk assessment failed: {str(e)}")


@router.post("/summarize")
async def summarize_report(request: ReportAnalysisRequest):
    """
    Generate a concise summary of the hospital report.
    """
    try:
        analysis = analyze_report_text(request.report_text)
        return {"summary": analysis.get("summary", "Unable to generate summary")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")
