"""NLP Text Analysis for Hospital Reports"""

import re
from typing import Dict, List, Any
import nltk
from nltk.tokenize import sent_tokenize

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')


class ReportAnalyzer:
    """Analyzes hospital reports using NLP"""
    
    def __init__(self):
        pass
        
    def extract_patient_info(self, text: str) -> Dict[str, Any]:
        """Extract patient demographic information"""
        info = {}
        
        name_pattern = r'(?:Patient|Name|Mr\.|Mrs\.|Ms\.)\s*[:]?\s*([A-Z][a-z]+\s+[A-Z][a-z]+)'
        name_match = re.search(name_pattern, text)
        if name_match:
            info['patient_name'] = name_match.group(1)
        
        age_pattern = r'(?:Age|AGE)\s*[:]?\s*(\d{1,3})'
        age_match = re.search(age_pattern, text)
        if age_match:
            info['age'] = int(age_match.group(1))
        
        if re.search(r'\b(?:male|M|Male)\b', text, re.IGNORECASE):
            info['gender'] = 'Male'
        elif re.search(r'\b(?:female|F|Female)\b', text, re.IGNORECASE):
            info['gender'] = 'Female'
        
        return info
    
    def extract_medications(self, text: str) -> List[Dict[str, str]]:
        """Extract medication information"""
        medications = []
        med_pattern = r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\s+([0-9]+\s*(?:mg|ml|g|unit))'
        matches = re.finditer(med_pattern, text)
        
        for match in matches:
            med = {
                'name': match.group(1),
                'dosage': match.group(2)
            }
            medications.append(med)
        
        return medications
    
    def extract_key_findings(self, text: str) -> List[str]:
        """Extract key medical findings"""
        findings = []
        sentences = sent_tokenize(text)
        clinical_keywords = ['diagnosis', 'finding', 'result', 'abnormal', 'positive', 'negative', 'critical']
        
        for sentence in sentences:
            if any(keyword.lower() in sentence.lower() for keyword in clinical_keywords):
                findings.append(sentence.strip())
        
        return findings[:5]
    
    def summarize_report(self, text: str) -> str:
        """Generate summary of the report"""
        try:
            sentences = sent_tokenize(text)
            return ' '.join(sentences[:3])
        except Exception as e:
            sentences = sent_tokenize(text)
            return ' '.join(sentences[:3])


analyzer = ReportAnalyzer()


def analyze_report_text(report_text: str) -> Dict[str, Any]:
    """
    Analyze hospital report and extract all relevant information.
    """
    return {
        'patient_name': analyzer.extract_patient_info(report_text).get('patient_name'),
        'age': analyzer.extract_patient_info(report_text).get('age'),
        'gender': analyzer.extract_patient_info(report_text).get('gender'),
        'medications': analyzer.extract_medications(report_text),
        'summary': analyzer.summarize_report(report_text),
        'key_findings': analyzer.extract_key_findings(report_text)
    }
