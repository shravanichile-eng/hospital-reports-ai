"""Risk Assessment and Severity Prediction"""

from typing import List, Dict, Optional, Any

RISK_FACTORS = {
    'COVID-19': 0.8,
    'Pneumonia': 0.75,
    'Heart Disease': 0.85,
    'Hypertension': 0.6,
    'Diabetes': 0.65,
    'Asthma': 0.55,
    'Urinary Tract Infection': 0.3,
    'Migraine': 0.2
}

AGE_RISK_FACTORS = {
    'young': (0, 30, 0.1),
    'middle': (31, 60, 0.5),
    'elderly': (61, 120, 1.2)
}


class RiskPredictor:
    """Predicts health risk based on conditions and factors"""
    
    def __init__(self):
        self.base_risk_factors = RISK_FACTORS
        self.age_multipliers = AGE_RISK_FACTORS
    
    def get_age_multiplier(self, age: Optional[int]) -> float:
        """Get risk multiplier based on age"""
        if age is None:
            return 0.5
        
        for category, (min_age, max_age, multiplier) in self.age_multipliers.items():
            if min_age <= age <= max_age:
                return multiplier
        
        return 1.0
    
    def calculate_comorbidity_factor(self, comorbidities: Optional[List[str]]) -> float:
        """Calculate additional risk from comorbidities"""
        if not comorbidities:
            return 0.0
        
        factor = 0.0
        for condition in comorbidities:
            if condition in self.base_risk_factors:
                factor += self.base_risk_factors[condition] * 0.15
        
        return min(factor, 0.5)
    
    def assess(self,
               conditions: List[str],
               age: Optional[int] = None,
               comorbidities: Optional[List[str]] = None) -> Dict[str, Any]:
        """Assess overall health risk."""
        if not conditions:
            return {
                'risk_level': 'low',
                'risk_score': 0.0,
                'factors': {},
                'recommendations': ['Regular check-ups', 'Maintain healthy lifestyle']
            }
        
        condition_scores = {}
        total_risk = 0.0
        
        for condition in conditions:
            if condition in self.base_risk_factors:
                score = self.base_risk_factors[condition]
                condition_scores[condition] = score
                total_risk += score
        
        if condition_scores:
            avg_condition_risk = total_risk / len(condition_scores)
        else:
            avg_condition_risk = 0.3
        
        age_multiplier = self.get_age_multiplier(age)
        comorbidity_factor = self.calculate_comorbidity_factor(comorbidities)
        
        risk_score = (avg_condition_risk * age_multiplier + comorbidity_factor) / 2
        risk_score = min(risk_score, 1.0)
        
        if risk_score < 0.3:
            risk_level = 'low'
        elif risk_score < 0.6:
            risk_level = 'medium'
        elif risk_score < 0.8:
            risk_level = 'high'
        else:
            risk_level = 'critical'
        
        recommendations = self._generate_recommendations(risk_level, conditions)
        
        return {
            'risk_level': risk_level,
            'risk_score': round(risk_score, 3),
            'factors': condition_scores,
            'recommendations': recommendations
        }
    
    def _generate_recommendations(self, risk_level: str, conditions: List[str]) -> List[str]:
        """Generate health recommendations based on risk level"""
        recommendations = []
        
        if risk_level == 'critical':
            recommendations.extend([
                'Immediate medical attention required',
                'Consider hospitalization',
                'Continuous monitoring recommended'
            ])
        elif risk_level == 'high':
            recommendations.extend([
                'Urgent doctor consultation needed',
                'Schedule specialist appointment',
                'Daily health monitoring'
            ])
        elif risk_level == 'medium':
            recommendations.extend([
                'Schedule doctor appointment within a week',
                'Regular health monitoring',
                'Lifestyle modifications recommended'
            ])
        else:
            recommendations.extend([
                'Regular check-ups',
                'Maintain healthy lifestyle',
                'Monitor symptoms'
            ])
        
        for condition in conditions:
            if condition == 'Diabetes':
                recommendations.append('Monitor blood sugar levels regularly')
            elif condition == 'Hypertension':
                recommendations.append('Monitor blood pressure and reduce salt intake')
            elif condition == 'COVID-19':
                recommendations.append('Isolation and RT-PCR test recommended')
            elif condition == 'Pneumonia':
                recommendations.append('Rest and hydration essential')
        
        return list(set(recommendations))


predictor = RiskPredictor()


def assess_risk(conditions: List[str],
                age: Optional[int] = None,
                comorbidities: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Assess patient health risk.
    """
    return predictor.assess(conditions, age, comorbidities)
