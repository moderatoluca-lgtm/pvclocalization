"""
Definizione delle caratteristiche ECG per la localizzazione delle PVC.
Basato su: Muser et al., Diagnostics 2021, 11, 1840
"""

from enum import Enum
from dataclasses import dataclass
from typing import Optional


class BundlePattern(Enum):
    """Pattern di blocco di branca"""
    LBBB = "LBBB"  # Left Bundle Branch Block
    RBBB = "RBBB"  # Right Bundle Branch Block
    NARROW = "NARROW"  # QRS stretto (<130ms)


class Axis(Enum):
    """Asse elettrico sul piano nofrontale"""
    INFERIOR = "INFERIOR"  # Positivo in DII, DIII (verso il basso)
    SUPERIOR = "SUPERIOR"  # Negativo in DII, DIII (verso l'alto)
    LEFT_SUPERIOR = "LEFT_SUPERIOR"  # Superiore + sinistro
    RIGHT_INFERIOR = "RIGHT_INFERIOR"  # Inferiore + destro
    INTERMEDIATE = "INTERMEDIATE"  # Intermedio


class LeadPolarity(Enum):
    """Polarità di una derivazione"""
    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    BIPHASIC = "BIPHASIC"
    ISOELECTRIC = "ISOELECTRIC"


class V1Morphology(Enum):
    """Morfologia in V1"""
    QS = "QS"  # Complesso interamente negativo
    R = "R"  # Onda R dominante
    RS = "rS"  # Piccola r + S profonda
    RSR = "rSr'"  # Pattern tipo RBBB
    QR = "qR"  # q iniziale + R dominante
    MULTIPHASIC = "MULTIPHASIC"  # Pattern M o W


@dataclass
class ECGFeatures:
    """
    Classe che contiene tutte le caratteristiche ECG rilevanti
    per la localizzazione delle PVC
    """

    # === CARATTERISTICHE FONDAMENTALI ===
    bundle_pattern: BundlePattern
    precordial_transition: int  # Derivazione dove R=S (1-6 per V1-V6)
    frontal_axis: Axis

    # === DERIVAZIONI SPECIFICHE ===
    lead_I_polarity: LeadPolarity
    lead_aVL_polarity: LeadPolarity
    lead_II_polarity: LeadPolarity
    lead_III_polarity: LeadPolarity
    v1_morphology: V1Morphology

    # === MISURE QUANTITATIVE ===
    qrs_duration: Optional[int] = None  # in ms
    v2_transition_ratio: Optional[float] = None  # Per RVOT vs LVOT
    v2s_v3r_index: Optional[float] = None  # S in V2 / R in V3
    v1_r_s_ratio: Optional[float] = None  # Per LV Summit

    # === CRITERI EPICARDICI ===
    pseudo_delta_wave: Optional[int] = None  # in ms (≥34 suggerisce epicardio)
    max_deflection_index: Optional[float] = None  # MDI (≥0.55 epicardio)
    intrinsicoid_deflection: Optional[int] = None  # in ms in V2

    # === CARATTERISTICHE AGGIUNTIVE ===
    positive_precordial_concordance: bool = False  # Tutte V1-V6 positive
    pattern_break_v2: bool = False  # Perdita improvvisa R in V2
    inferior_lead_discordance: bool = False  # DII negativa, DIII positiva
    notching_in_downstroke: bool = False  # Incisura in derivazioni inferiori

    # === RAPPORTI TRA DERIVAZIONI ===
    r_wave_taller_in_III_than_II: Optional[bool] = None

    def __str__(self):
        """Rappresentazione leggibile"""
        return f"""
        ECG Features:
        - Bundle: {self.bundle_pattern.value}
        - Transition: V{self.precordial_transition}
        - Axis: {self.frontal_axis.value}
        - Lead I: {self.lead_I_polarity.value}
        - V1 morphology: {self.v1_morphology.value}
        - QRS duration: {self.qrs_duration or 'N/A'} ms
        """
