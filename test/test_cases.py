"""
Casi di test clinici per validare il classificatore.
Basati su casi tipici descritti nell'articolo.
"""

from core.ecg_features import *


class ClinicalTestCases:
    """Collezione di casi ECG tipici"""

    @staticmethod
    def case_1_rvot_free_wall():
        """CASO 1: RVOT Parete Libera"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.LBBB,
            precordial_transition=5,  # V5 - molto tardiva
            frontal_axis=Axis.INFERIOR,
            lead_I_polarity=LeadPolarity.NEGATIVE,
            lead_aVL_polarity=LeadPolarity.NEGATIVE,
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.POSITIVE,
            v1_morphology=V1Morphology.QS,
            qrs_duration=145
        )

    @staticmethod
    def case_2_rvot_septum():
        """CASO 2: RVOT Setto"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.LBBB,
            precordial_transition=4,  # V4
            frontal_axis=Axis.INFERIOR,
            lead_I_polarity=LeadPolarity.POSITIVE,
            lead_aVL_polarity=LeadPolarity.NEGATIVE,
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.POSITIVE,
            v1_morphology=V1Morphology.QS,
            qrs_duration=140
        )

    @staticmethod
    def case_3_rcc():
        """CASO 3: Right Coronary Cusp"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.LBBB,
            precordial_transition=3,  # V3 - zona grigia
            frontal_axis=Axis.INFERIOR,
            lead_I_polarity=LeadPolarity.BIPHASIC,
            lead_aVL_polarity=LeadPolarity.NEGATIVE,
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.POSITIVE,
            v1_morphology=V1Morphology.QS,
            qrs_duration=135,
            v2_transition_ratio=0.65  # ≥0.6 → LVOT
        )

    @staticmethod
    def case_4_lcc():
        """CASO 4: Left Coronary Cusp"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.LBBB,
            precordial_transition=2,  # V2 - precoce
            frontal_axis=Axis.INFERIOR,
            lead_I_polarity=LeadPolarity.NEGATIVE,
            lead_aVL_polarity=LeadPolarity.NEGATIVE,
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.POSITIVE,
            v1_morphology=V1Morphology.MULTIPHASIC,  # Pattern M/W tipico
            qrs_duration=138
        )

    @staticmethod
    def case_5_lv_summit_accessible():
        """CASO 5: LV Summit - Area Accessibile"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.RBBB,
            precordial_transition=1,  # V1
            frontal_axis=Axis.RIGHT_INFERIOR,
            lead_I_polarity=LeadPolarity.NEGATIVE,
            lead_aVL_polarity=LeadPolarity.NEGATIVE,
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.POSITIVE,
            v1_morphology=V1Morphology.R,
            positive_precordial_concordance=True,
            v1_r_s_ratio=3.2,  # ≥2.5 → accessibile
            qrs_duration=155,
            pseudo_delta_wave=38  # Epicardico
        )

    @staticmethod
    def case_6_lv_summit_pattern_break():
        """CASO 6: LV Summit con Pattern Break V2"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.RBBB,
            precordial_transition=1,
            frontal_axis=Axis.RIGHT_INFERIOR,
            lead_I_polarity=LeadPolarity.NEGATIVE,
            lead_aVL_polarity=LeadPolarity.NEGATIVE,
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.POSITIVE,
            v1_morphology=V1Morphology.R,
            positive_precordial_concordance=True,
            pattern_break_v2=True,  # ⚠️ Vicino LAD
            v1_r_s_ratio=2.8,
            qrs_duration=158,
            max_deflection_index=0.58
        )

    @staticmethod
    def case_7_anterolateral_papillary():
        """CASO 7: Muscolo Papillare Anterolaterale"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.RBBB,
            precordial_transition=4,  # Tardiva
            frontal_axis=Axis.RIGHT_INFERIOR,
            lead_I_polarity=LeadPolarity.NEGATIVE,
            lead_aVL_polarity=LeadPolarity.NEGATIVE,
            lead_II_polarity=LeadPolarity.NEGATIVE,  # Discordanza
            lead_III_polarity=LeadPolarity.POSITIVE,
            v1_morphology=V1Morphology.R,
            qrs_duration=152,
            inferior_lead_discordance=True
        )

    @staticmethod
    def case_8_posteromedial_papillary():
        """CASO 8: Muscolo Papillare Posteromediale"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.RBBB,
            precordial_transition=3,
            frontal_axis=Axis.LEFT_SUPERIOR,
            lead_I_polarity=LeadPolarity.POSITIVE,
            lead_aVL_polarity=LeadPolarity.POSITIVE,
            lead_II_polarity=LeadPolarity.NEGATIVE,
            lead_III_polarity=LeadPolarity.NEGATIVE,
            v1_morphology=V1Morphology.R,
            qrs_duration=148
        )

    @staticmethod
    def case_9_left_posterior_fascicle():
        """CASO 9: Fascicolo Posteriore Sinistro"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.NARROW,
            precordial_transition=2,
            frontal_axis=Axis.LEFT_SUPERIOR,  # LAFB pattern
            lead_I_polarity=LeadPolarity.POSITIVE,
            lead_aVL_polarity=LeadPolarity.POSITIVE,
            lead_II_polarity=LeadPolarity.NEGATIVE,
            lead_III_polarity=LeadPolarity.NEGATIVE,
            v1_morphology=V1Morphology.RSR,  # rsR' pattern
            qrs_duration=125  # Stretto
        )

    @staticmethod
    def case_10_para_hisian():
        """CASO 10: Para-Hisiano"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.LBBB,
            precordial_transition=3,
            frontal_axis=Axis.INFERIOR,
            lead_I_polarity=LeadPolarity.POSITIVE,
            lead_aVL_polarity=LeadPolarity.POSITIVE,  # ⚠️ Distingue da RVOT
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.BIPHASIC,
            v1_morphology=V1Morphology.QS,
            qrs_duration=128,  # Stretto
            r_wave_taller_in_III_than_II=False  # III/II <1
        )

    @staticmethod
    def case_11_cardiac_crux():
        """CASO 11: Cardiac Crux (epicardico posteriore)"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.LBBB,
            precordial_transition=2,
            frontal_axis=Axis.LEFT_SUPERIOR,
            lead_I_polarity=LeadPolarity.POSITIVE,
            lead_aVL_polarity=LeadPolarity.POSITIVE,
            lead_II_polarity=LeadPolarity.NEGATIVE,  # QS profondo
            lead_III_polarity=LeadPolarity.NEGATIVE,
            v1_morphology=V1Morphology.RS,
            qrs_duration=148,
            pseudo_delta_wave=42,  # Epicardico
            max_deflection_index=0.62
        )

    @staticmethod
    def case_12_tricuspid_annulus():
        """CASO 12: Anulus Tricuspidale Laterale"""
        return ECGFeatures(
            bundle_pattern=BundlePattern.LBBB,
            precordial_transition=4,
            frontal_axis=Axis.INTERMEDIATE,
            lead_I_polarity=LeadPolarity.POSITIVE,
            lead_aVL_polarity=LeadPolarity.POSITIVE,
            lead_II_polarity=LeadPolarity.POSITIVE,
            lead_III_polarity=LeadPolarity.NEGATIVE,  # Discordanza
            v1_morphology=V1Morphology.RS,
            qrs_duration=142,
            inferior_lead_discordance=True,
            notching_in_downstroke=True
        )

    @staticmethod
    def get_all_cases():
        """Ritorna tutti i casi test"""
        return [
            ("CASO 1: RVOT Parete Libera", ClinicalTestCases.case_1_rvot_free_wall()),
            ("CASO 2: RVOT Setto", ClinicalTestCases.case_2_rvot_septum()),
            ("CASO 3: RCC", ClinicalTestCases.case_3_rcc()),
            ("CASO 4: LCC", ClinicalTestCases.case_4_lcc()),
            ("CASO 5: LV Summit Accessibile", ClinicalTestCases.case_5_lv_summit_accessible()),
            ("CASO 6: LV Summit Pattern Break", ClinicalTestCases.case_6_lv_summit_pattern_break()),
            ("CASO 7: Papillare Anterolaterale", ClinicalTestCases.case_7_anterolateral_papillary()),
            ("CASO 8: Papillare Posteromediale", ClinicalTestCases.case_8_posteromedial_papillary()),
            ("CASO 9: Fascicolo Posteriore", ClinicalTestCases.case_9_left_posterior_fascicle()),
            ("CASO 10: Para-Hisiano", ClinicalTestCases.case_10_para_hisian()),
            ("CASO 11: Cardiac Crux", ClinicalTestCases.case_11_cardiac_crux()),
            ("CASO 12: Anulus Tricuspidale", ClinicalTestCases.case_12_tricuspid_annulus()),
        ]
