"""
Albero decisionale per la localizzazione delle PVC.
Implementa l'algoritmo diagnostico dell'articolo.
"""

from core.ecg_features import (
    ECGFeatures, BundlePattern, Axis,
    LeadPolarity, V1Morphology
)
from typing import Dict, List


class DiagnosticResult:
    """Risultato della diagnosi"""
    def __init__(self, origin: str, confidence: float,
                 reasoning: List[str], differential: List[str] = None):
        self.origin = origin
        self.confidence = confidence
        self.reasoning = reasoning
        self.differential = differential or []

    def __str__(self):
        result = f"\n{'='*60}\n"
        result += f"ORIGINE PVC: {self.origin}\n"
        result += f"Confidenza: {self.confidence:.0%}\n"
        result += f"\nRagionamento diagnostico:\n"
        for i, step in enumerate(self.reasoning, 1):
            result += f"  {i}. {step}\n"
        if self.differential:
            result += f"\nDiagnosi differenziale:\n"
            for dd in self.differential:
                result += f"  • {dd}\n"
        result += f"{'='*60}\n"
        return result


class PVCDecisionRules:
    """Sistema esperto basato su regole per localizzazione PVC"""

    def classify(self, features: ECGFeatures) -> DiagnosticResult:
        """
        Algoritmo principale di classificazione
        """
        reasoning = []
        differential = []

        # STEP 1: Analisi pattern blocco di branca
        if features.bundle_pattern == BundlePattern.LBBB:
            reasoning.append(
                "Pattern LBBB suggerisce origine da tratti di efflusso "
                "o strutture RV (RVOT, LVOT, anulus tricuspidale)"
            )
            return self._analyze_lbbb_pattern(features, reasoning, differential)

        elif features.bundle_pattern == BundlePattern.RBBB:
            reasoning.append(
                "Pattern RBBB suggerisce origine da LV "
                "(muscoli papillari, LV summit, anulus mitralico)"
            )
            return self._analyze_rbbb_pattern(features, reasoning, differential)

        elif features.bundle_pattern == BundlePattern.NARROW:
            reasoning.append(
                "QRS stretto (<130ms) suggerisce coinvolgimento sistema "
                "di conduzione (fascicoli, para-Hisiano)"
            )
            return self._analyze_narrow_qrs(features, reasoning, differential)

        return DiagnosticResult(
            origin="INDETERMINATO",
            confidence=0.0,
            reasoning=["Pattern ECG non classificabile"],
            differential=[]
        )

    def _analyze_lbbb_pattern(self, features: ECGFeatures,
                             reasoning: List[str],
                             differential: List[str]) -> DiagnosticResult:
        """Analisi pattern LBBB - principale per RVOT/LVOT"""

        # STEP 2: Transizione precordiale
        transition = features.precordial_transition

        # === RVOT (transizione tardiva ≥V4) ===
        if transition >= 4:
            reasoning.append(
                f"Transizione in V{transition} (≥V4) → FORTEMENTE RVOT"
            )

            # Sotto-localizzazione RVOT
            if features.lead_I_polarity == LeadPolarity.NEGATIVE:
                reasoning.append(
                    "Derivazione I negativa → struttura sinistra del torace"
                )
                if transition >= 5:
                    reasoning.append(
                        "Transizione molto tardiva (V5-V6) → Parete libera RVOT"
                    )
                    return DiagnosticResult(
                        origin="RVOT - Parete Libera (Free Wall)",
                        confidence=0.92,
                        reasoning=reasoning,
                        differential=["RVOT settale anteriore"]
                    )

            elif features.lead_I_polarity == LeadPolarity.POSITIVE:
                reasoning.append(
                    "Derivazione I positiva → struttura destra del torace"
                )
                reasoning.append("RVOT settale o cuspide coronarica destra (RCC)")
                differential.append("RCC (molto vicino al RVOT settale)")

            return DiagnosticResult(
                origin="RVOT - Setto",
                confidence=0.88,
                reasoning=reasoning,
                differential=differential
            )

        # === LVOT (transizione precoce ≤V2) ===
        elif transition <= 2:
            reasoning.append(
                f"Transizione precoce in V{transition} (≤V2) → LVOT"
            )
            return self._analyze_lvot_structures(features, reasoning, differential)

        # === ZONA GRIGIA V3 - Necessita algoritmi aggiuntivi ===
        elif transition == 3:
            reasoning.append(
                "Transizione in V3 → zona grigia tra RVOT e LVOT"
            )
            return self._differentiate_rvot_vs_lvot(
                features, reasoning, differential
            )

        return DiagnosticResult(
            origin="INDETERMINATO",
            confidence=0.0,
            reasoning=reasoning,
            differential=[]
        )

    def _differentiate_rvot_vs_lvot(self, features: ECGFeatures,
                                    reasoning: List[str],
                                    differential: List[str]) -> DiagnosticResult:
        """
        Differenziazione RVOT vs LVOT quando transizione è V3
        Usa criteri quantitativi dall'articolo
        """

        # Criterio 1: V2 Transition Ratio
        if features.v2_transition_ratio is not None:
            reasoning.append(
                f"V2 Transition Ratio = {features.v2_transition_ratio:.2f}"
            )
            if features.v2_transition_ratio >= 0.6:
                reasoning.append(
                    "V2 TR ≥0.6 → LVOT (sensibilità e specificità elevate)"
                )
                return self._analyze_lvot_structures(
                    features, reasoning, differential
                )
            else:
                reasoning.append("V2 TR <0.6 → Favorisce RVOT")
                return DiagnosticResult(
                    origin="RVOT - Setto (probabilmente)",
                    confidence=0.75,
                    reasoning=reasoning,
                    differential=["RCC", "LVOT"]
                )

        # Criterio 2: V2S/V3R Index
        if features.v2s_v3r_index is not None:
            reasoning.append(
                f"V2S/V3R Index = {features.v2s_v3r_index:.2f}"
            )
            if features.v2s_v3r_index <= 1.5:
                reasoning.append("V2S/V3R ≤1.5 → LVOT")
                return self._analyze_lvot_structures(
                    features, reasoning, differential
                )
            else:
                reasoning.append("V2S/V3R >1.5 → Favorisce RVOT")
                return DiagnosticResult(
                    origin="RVOT - Setto (probabilmente)",
                    confidence=0.72,
                    reasoning=reasoning,
                    differential=["RCC"]
                )

        # Se non abbiamo criteri quantitativi
        reasoning.append(
            "⚠️ ATTENZIONE: Necessari criteri quantitativi (V2 TR o V2S/V3R) "
            "per differenziare RVOT da LVOT con transizione V3"
        )
        return DiagnosticResult(
            origin="RVOT vs LVOT - INDETERMINATO",
            confidence=0.50,
            reasoning=reasoning,
            differential=["RVOT settale", "RCC", "LCC"]
        )

    def _analyze_lvot_structures(self, features: ECGFeatures,
                                 reasoning: List[str],
                                 differential: List[str]) -> DiagnosticResult:
        """Sotto-localizzazione all'interno delle strutture LVOT"""

        reasoning.append("Analisi sottostrutture LVOT...")

        # Morfologia V1 è CRITICA per differenziare le strutture LVOT
        v1_morph = features.v1_morphology

        # === RIGHT CORONARY CUSP (RCC) ===
        if v1_morph == V1Morphology.QS:
            reasoning.append(
                "V1 con pattern QS (completamente negativo) → RCC"
            )
            reasoning.append(
                "RCC è vicino al RVOT settale (difficile differenziare)"
            )
            differential.append("RVOT settale")

            # Incisura suggerisce giunzione RCC/LCC
            if features.notching_in_downstroke:
                reasoning.append(
                    "Incisura nel QS → Possibile giunzione RCC/LCC"
                )
                return DiagnosticResult(
                    origin="LVOT - Giunzione RCC/LCC",
                    confidence=0.80,
                    reasoning=reasoning,
                    differential=["RCC", "LCC"]
                )

            return DiagnosticResult(
                origin="LVOT - Right Coronary Cusp (RCC)",
                confidence=0.85,
                reasoning=reasoning,
                differential=differential
            )

        # === LEFT CORONARY CUSP (LCC) ===
        elif v1_morph in [V1Morphology.R, V1Morphology.RS,
                          V1Morphology.MULTIPHASIC]:
            reasoning.append(
                f"V1 con onda R o pattern multifasico → LCC (più posteriore)"
            )

            if v1_morph == V1Morphology.MULTIPHASIC:
                reasoning.append(
                    "Pattern multifasico (M o W) in V1 è caratteristico di LCC"
                )
                confidence = 0.88
            else:
                confidence = 0.82

            return DiagnosticResult(
                origin="LVOT - Left Coronary Cusp (LCC)",
                confidence=confidence,
                reasoning=reasoning,
                differential=["RCC", "Continuità aorto-mitralica"]
            )

        # === AORTIC-MITRAL CONTINUITY (AMC) ===
        elif v1_morph == V1Morphology.QR:
            reasoning.append(
                "Pattern qR in V1 → Continuità Aorto-Mitralica (AMC)"
            )
            reasoning.append(
                "q iniziale piccola seguita da R dominante"
            )
            return DiagnosticResult(
                origin="LVOT - Continuità Aorto-Mitralica (AMC)",
                confidence=0.85,
                reasoning=reasoning,
                differential=["Anulus mitralico laterale"]
            )

        # Default LVOT generico
        return DiagnosticResult(
            origin="LVOT - Struttura non meglio specificata",
            confidence=0.70,
            reasoning=reasoning,
            differential=["RCC", "LCC", "AMC"]
        )

    def _analyze_rbbb_pattern(self, features: ECGFeatures,
                              reasoning: List[str],
                              differential: List[str]) -> DiagnosticResult:
        """Analisi pattern RBBB - suggerisce LV"""

        # === LV SUMMIT ===
        if features.positive_precordial_concordance:
            reasoning.append(
                "RBBB con concordanza positiva (tutte V1-V6 positive) "
                "→ LV Summit"
            )

            # Pattern break V2 - sito specifico
            if features.pattern_break_v2:
                reasoning.append(
                    "⚠️ PATTERN BREAK in V2: perdita improvvisa R in V2 "
                    "→ Solco interventricolare anteriore (vicino LAD)"
                )
                reasoning.append(
                    "ATTENZIONE: Prossimità alla coronaria discendente anteriore!"
                )
                return DiagnosticResult(
                    origin="LV Summit - Solco Interventricolare Anteriore",
                    confidence=0.90,
                    reasoning=reasoning,
                    differential=["LV Summit apice (inaccessibile)"]
                )

            # Rapporto R/S in V1 per area accessibile
            if features.v1_r_s_ratio and features.v1_r_s_ratio >= 2.5:
                reasoning.append(
                    f"R/S in V1 = {features.v1_r_s_ratio:.2f} (≥2.5) "
                    "→ Area accessibile (sotto GCV)"
                )
                ablation_feasible = "SÌ - Ablazione fattibile"
            else:
                reasoning.append(
                    "R/S in V1 <2.5 → Possibile area inaccessibile (sopra GCV)"
                )
                ablation_feasible = "DIFFICILE - Prossimità coronarie"

            # Criteri epicardici
            epicardial = self._check_epicardial_features(features, reasoning)

            return DiagnosticResult(
                origin=f"LV Summit ({'accessibile' if features.v1_r_s_ratio and features.v1_r_s_ratio >= 2.5 else 'potenzialmente inaccessibile'})",
                confidence=0.87,
                reasoning=reasoning + [f"Ablazione: {ablation_feasible}"],
                differential=["LV apice epicardico"]
            )

        # === MUSCOLI PAPILLARI ===
        if features.precordial_transition >= 3:  # Transizione tardiva
            reasoning.append(
                "RBBB con transizione tardiva (≥V3) e R dominante in V1 "
                "→ Muscoli papillari"
            )

            # QRS largo suggerisce muscoli papillari vs fascicoli
            if features.qrs_duration and features.qrs_duration >= 150:
                reasoning.append(
                    f"QRS largo ({features.qrs_duration}ms) favorisce "
                    "muscoli papillari vs fascicoli"
                )

            # Differenziazione anterolaterale vs posteromediale
            if features.frontal_axis == Axis.RIGHT_INFERIOR:
                reasoning.append(
                    "Asse inferiore destro → Muscolo papillare ANTEROLATERALE"
                )
                origin = "Muscolo Papillare Anterolaterale (LV)"

                if features.inferior_lead_discordance:
                    reasoning.append(
                        "Discordanza derivazioni inferiori (DII-, DIII+) "
                        "conferma origine APM"
                    )
                    confidence = 0.88
                else:
                    confidence = 0.82

            elif features.frontal_axis in [Axis.SUPERIOR, Axis.LEFT_SUPERIOR]:
                reasoning.append(
                    "Asse superiore sinistro → Muscolo papillare POSTEROMEDIALE"
                )
                origin = "Muscolo Papillare Posteromediale (LV)"
                confidence = 0.85
            else:
                origin = "Muscolo Papillare LV (non meglio specificato)"
                confidence = 0.75

            reasoning.append(
                "⚠️ NOTE: Ablazione muscoli papillari richiede ICE "
                "per stabilità catetere"
            )

            return DiagnosticResult(
                origin=origin,
                confidence=confidence,
                reasoning=reasoning,
                differential=["Fascicoli", "Anulus mitralico"]
            )

        # === ANULUS MITRALICO ANTEROLATERALE ===
        if features.v1_morphology in [V1Morphology.R, V1Morphology.RSR]:
            reasoning.append(
                "RBBB con R o Rsr' in V1 e concordanza positiva "
                "→ Anulus Mitralico Anterolaterale"
            )
            return DiagnosticResult(
                origin="Anulus Mitralico Anterolaterale",
                confidence=0.83,
                reasoning=reasoning,
                differential=["LV Summit", "Muscolo papillare anterolaterale"]
            )

        # Default LV generico
        return DiagnosticResult(
            origin="LV - Origine non meglio specificata",
            confidence=0.65,
            reasoning=reasoning,
            differential=["Muscoli papillari", "LV Summit"]
        )

    def _analyze_narrow_qrs(self, features: ECGFeatures,
                            reasoning: List[str],
                            differential: List[str]) -> DiagnosticResult:
        """Analisi QRS stretto - fascicoli o para-Hisiano"""

        # === FASCICOLI (sistema His-Purkinje LV) ===
        if (features.v1_morphology == V1Morphology.RSR and
            features.lead_I_polarity == LeadPolarity.POSITIVE):

            reasoning.append(
                "QRS stretto (<130ms) con pattern rsR' in V1 e q iniziale "
                "in DI → FASCICOLI"
            )

            # Differenziazione fascicolo anteriore vs posteriore
            if features.frontal_axis == Axis.RIGHT_INFERIOR:
                reasoning.append(
                    "Asse inferiore destro (LPFB pattern) "
                    "→ Fascicolo ANTERIORE sinistro"
                )
                origin = "Fascicolo Anteriore Sinistro (LAF)"
                confidence = 0.86

            elif features.frontal_axis in [Axis.SUPERIOR, Axis.LEFT_SUPERIOR]:
                reasoning.append(
                    "Asse superiore sinistro (LAFB pattern) "
                    "→ Fascicolo POSTERIORE sinistro"
                )
                origin = "Fascicolo Posteriore Sinistro (LPF)"
                confidence = 0.88
            else:
                origin = "Fascicolo (non meglio specificato)"
                confidence = 0.75

            reasoning.append(
                "Fascicolare PVCs sono sensibili a verapamil"
            )
            differential.append("Para-Hisiano")

            return DiagnosticResult(
                origin=origin,
                confidence=confidence,
                reasoning=reasoning,
                differential=differential
            )

        # === PARA-HISIANO ===
        if (features.bundle_pattern == BundlePattern.LBBB and
            features.qrs_duration and features.qrs_duration < 130):

            reasoning.append(
                "QRS stretto (<130ms) con LBBB → Coinvolgimento sistema His"
            )

            # aVL positiva distingue da RVOT
            if features.lead_aVL_polarity == LeadPolarity.POSITIVE:
                reasoning.append(
                    "aVL POSITIVA distingue para-Hisiano da RVOT "
                    "(RVOT ha tipicamente aVL negativa)"
                )
                confidence = 0.84
            else:
                confidence = 0.72
                differential.append("RVOT settale")

            # III/II ratio
            if (features.r_wave_taller_in_III_than_II is not None and
                not features.r_wave_taller_in_III_than_II):
                reasoning.append(
                    "Rapporto R in III/II <1 supporta origine para-Hisiana"
                )
                confidence += 0.05

            reasoning.append(
                "⚠️ ATTENZIONE: Rischio di lesione fascio di His durante ablazione!"
            )
            reasoning.append(
                "Considerare crioablazione per maggior sicurezza"
            )

            return DiagnosticResult(
                origin="Para-Hisiano (sotto setto membranoso)",
                confidence=confidence,
                reasoning=reasoning,
                differential=differential
            )

        # Default
        return DiagnosticResult(
            origin="Sistema di conduzione (non meglio specificato)",
            confidence=0.60,
            reasoning=reasoning,
            differential=["Fascicoli", "Para-Hisiano", "RVOT settale"]
        )

    def _check_epicardial_features(self, features: ECGFeatures,
                                   reasoning: List[str]) -> bool:
        """Verifica presenza criteri per origine epicardica"""
        epicardial = False

        if features.pseudo_delta_wave and features.pseudo_delta_wave >= 34:
            reasoning.append(
                f"Pseudo-delta wave {features.pseudo_delta_wave}ms (≥34) "
                "→ Origine epicardica"
            )
            epicardial = True

        if (features.max_deflection_index and
            features.max_deflection_index >= 0.55):
            reasoning.append(
                f"Max Deflection Index {features.max_deflection_index:.2f} (≥0.55) "
                "→ Origine epicardica"
            )
            epicardial = True

        if (features.intrinsicoid_deflection and
            features.intrinsicoid_deflection >= 85):
            reasoning.append(
                f"Intrinsicoid deflection V2 {features.intrinsicoid_deflection}ms (≥85) "
                "→ Origine epicardica"
            )
            epicardial = True

        if epicardial:
            reasoning.append(
                "⚠️ Origine epicardica: può richiedere approccio percutaneo "
                "subxifoideo"
            )

        return epicardial
