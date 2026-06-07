"""Medical Condition Detection using AI"""

import re
from typing import List, Dict, Any

CONDITION_DATABASE = {
    'COVID-19': {
        'symptoms': ['fever', 'cough', 'difficulty breathing', 'shortness of breath', 'fatigue'],
        'icd_code': 'U07.1',
        'severity': 'high'
    },
    'Pneumonia': {
        'symptoms': ['cough', 'fever', 'chest pain', 'shortness of breath', 'phlegm'],
        'icd_code': 'J12-J18',
        'severity': 'high'
    },
    'Hypertension': {
        'symptoms': ['high blood pressure', 'headache', 'chest pain', 'fatigue'],
        'icd_code': 'I10',
        'severity': 'medium'
    },
    'Diabetes': {
        'symptoms': ['high blood sugar', 'frequent urination', 'thirst', 'weight loss', 'fatigue'],
        'icd_code': 'E11',
        'severity': 'medium'
    },
    'Asthma': {
        'symptoms': ['wheezing', 'shortness of breath', 'chest tightness', 'cough'],
        'icd_code': 'J45',
        'severity': 'medium'
    },
    'Heart Disease': {
        'symptoms': ['chest pain', 'shortness of breath', 'fatigue', 'irregular heartbeat'],
        'icd_code': 'I25',
        'severity': 'high'
    },
    'Urinary Tract Infection': {
        'symptoms': ['burning urination', 'frequent urination', 'blood in urine', 'fever'],
        'icd_code': 'N39.0',
        'severity': 'low'
    },
    'Migraine': {
        'symptoms': ['headache', 'nausea', 'vomiting', 'light sensitivity'],
        'icd_code': 'G43',
        'severity': 'low'
    }
}


class ConditionDetector:
    """Detects medical conditions from symptoms"""
    
    def __init__(self):
        self.conditions = CONDITION_DATABASE
    
    def calculate_match_score(self, symptoms_text: str, condition_symptoms: List[str]) -> float:
        """Calculate how well symptoms match a condition"""
        text_lower = symptoms_text.lower()
        matches = 0
        
        for symptom in condition_symptoms:
            if symptom.lower() in text_lower:
                matches += 1
        
        confidence = (matches / len(condition_symptoms)) if condition_symptoms else 0
        return min(confidence, 1.0)
    
    def detect(self, symptoms_text: str, min_confidence: float = 0.3) -> List[Dict[str, Any]]:
        """Detect medical conditions based on symptoms."""
        detected = []
        
        for condition_name, condition_data in self.conditions.items():
            confidence = self.calculate_match_score(symptoms_text, condition_data['symptoms'])
            
            if confidence >= min_confidence:
                detected.append({
                    'condition': condition_name,
                    'confidence': round(confidence, 3),
                    'symptoms': condition_data['symptoms'],
                    'icd_code': condition_data['icd_code'],
                    'severity': condition_data['severity']
                })
        
        detected.sort(key=lambda x: x['confidence'], reverse=True)
        return detected


detector = ConditionDetector()


def detect_conditions(symptoms_text: str, min_confidence: float = 0.3) -> List[Dict[str, Any]]:
    """
    Detect medical conditions from symptom description.
    """
    return detector.detect(symptoms_text, min_confidence)
