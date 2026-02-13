"""
Classificatore principale per PVC.
Interfaccia semplificata per l'uso del sistema esperto.
"""

from core.ecg_features import ECGFeatures
from core.decision_rules import PVCDecisionRules, DiagnosticResult


class PVCClassifier:
    """
    Classificatore principale - usa il sistema esperto basato su regole
    """

    def __init__(self):
        self.decision_rules = PVCDecisionRules()
        self.version = "1.0.0 - Rule-based Expert System"

    def classify(self, ecg_features: ECGFeatures) -> DiagnosticResult:
        """
        Classifica l'origine della PVC basandosi sulle caratteristiche ECG

        Args:
            ecg_features: Oggetto ECGFeatures con tutte le caratteristiche

        Returns:
            DiagnosticResult con origine, confidenza e ragionamento
        """
        print(f"\n{'='*60}")
        print("PVC ORIGIN CLASSIFIER v{self.version}")
        print(f"{'='*60}")
        print(ecg_features)

        result = self.decision_rules.classify(ecg_features)

        return result

    def get_classifier_info(self) -> str:
        """Informazioni sul classificatore"""
        return f"""
        PVC Origin Classifier
        Version: {self.version}
        Method: Rule-based Expert System
        
        Based on:
        Muser et al., "Diagnosis and Treatment of Idiopathic Premature 
        Ventricular Contractions: A Stepwise Approach Based on the Site 
        of Origin", Diagnostics 2021, 11, 1840
        
        Features:
        - Step-by-step diagnostic reasoning
        - Differential diagnosis
        - Confidence scoring
        - Clinical warnings for high-risk ablation sites
        """
