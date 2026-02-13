"""
Criteri di riferimento per la localizzazione delle PVC.
Fonte: Diagnostics 2021, 11, 1840
"""

# Percentuali di origine delle PVC idiopatiche
PVC_ORIGIN_PREVALENCE = {
    'RVOT': 0.60,  # 60% - più comune
    'LVOT': 0.10,  # 10%
    'LV_Summit': 0.03,
    'RV_intracavitary': 0.14,
    'LV_intracavitary': 0.10,
    'Mitral_Tricuspid_Annulus': 0.08,
    'Fascicles': 0.10,
    'Epicardial': 0.04
}

# Criteri per differenziare RVOT vs LVOT
RVOT_LVOT_CRITERIA = {
    'RVOT_indicators': {
        'transition': '≥V4',
        'v1_pattern': 'QS',
        'description': 'LBBB con transizione tardiva'
    },
    'LVOT_indicators': {
        'transition': '≤V2',
        'v1_pattern': 'rS o R',
        'v2_transition_ratio': '≥0.6',
        'v2s_v3r_index': '≤1.5',
        'description': 'LBBB con transizione precoce o RBBB'
    }
}

# Sotto-localizzazione RVOT
RVOT_SUBLOCALIZATION = {
    'free_wall': {
        'transition': 'V4-V5 (molto tardiva)',
        'lead_I': 'Negativa',
        'description': 'Parete libera - più anteriore e sinistra'
    },
    'septal': {
        'transition': 'V3-V4',
        'lead_I': 'Positiva',
        'v1_pattern': 'QS',
        'description': 'Setto - più posteriore e destra'
    }
}

# Strutture LVOT
LVOT_STRUCTURES = {
    'RCC': {  # Right Coronary Cusp
        'v1_pattern': 'QS',
        'lead_I': 'Positiva o bifasica',
        'transition': 'V3',
        'description': 'Cuspide coronarica destra'
    },
    'LCC': {  # Left Coronary Cusp
        'v1_pattern': 'rS, R o multiifasico (M/W)',
        'lead_I': 'Negativa',
        'transition': 'V2-V3',
        'description': 'Cuspide coronarica sinistra - più posteriore'
    },
    'RCC_LCC_junction': {
        'v1_pattern': 'QS con incisura',
        'description': 'Giunzione RCC/LCC'
    },
    'AMC': {  # Aortic-Mitral Continuity
        'v1_pattern': 'qR',
        'lead_I': 'Negativa',
        'description': 'Continuità aorto-mitralica'
    },
    'Anterolateral_MVA': {  # Mitral Valve Annulus
        'bundle': 'RBBB',
        'concordance': 'Positiva in V1-V6',
        'v1_pattern': 'R o Rsr\'',
        'description': 'Anulus mitralico anterolaterale'
    }
}

# Criteri per LV Summit
LV_SUMMIT_CRITERIA = {
    'bundle_patterns': ['RBBB con concordanza positiva', 'LBBB con transizione ≤V2'],
    'accessible_area': {
        'v1_r_s_ratio': '≥2.5',
        'location': 'Sotto la grande vena cardiaca (GCV)',
        'ablation': 'Possibile'
    },
    'inaccessible_area': {
        'v1_r_s_ratio': '<2.5',
        'lbbb_pattern': 'Possibile',
        'location': 'Sopra la GCV (vicino a coronarie)',
        'ablation': 'Non possibile'
    },
    'pattern_break_v2': {
        'description': 'Perdita improvvisa di R in V2 vs V1 e V3',
        'location': 'Solco interventricolare anteriore (vicino LAD)',
        'warning': 'Rischio lesione coronarica'
    }
}

# Criteri epicardici
EPICARDIAL_CRITERIA = {
    'pseudo_delta_wave': '≥34 ms',
    'intrinsicoid_deflection_v2': '≥85 ms',
    'max_deflection_index': '≥0.55',
    'shortest_rs_complex': '≥121 ms',
    'description': 'Slurring iniziale del QRS = attivazione epicardica ritardata'
}

# Cardiac Crux (incrocio tra solco AV e solco interventricolare post)
CARDIAC_CRUX_CRITERIA = {
    'bundle': 'LBBB',
    'transition': 'V2',
    'axis': 'Superiore sinistro',
    'inferior_leads': 'QS profondi in DII, DIII, aVF',
    's_greater_than_r_in_v6': True,
    'epicardial_features': True,
    'description': 'Origine epicardica posteriore-inferiore'
}

# Muscoli papillari
PAPILLARY_MUSCLE_CRITERIA = {
    'general': {
        'bundle': 'RBBB',
        'v1_pattern': 'R dominante',
        'transition': 'V3-V5 (tardiva)',
        'qrs_duration': '≥150 ms (mediana)',
        'description': 'RBBB con R dominante in V1'
    },
    'anterolateral': {
        'axis': 'Inferiore destro',
        'inferior_discordance': 'DII negativa, DIII positiva possibile'
    },
    'posteromedial': {
        'axis': 'Superiore sinistro'
    }
}

# Fascicoli (sistema di His-Purkinje)
FASCICULAR_CRITERIA = {
    'general': {
        'bundle': 'RBBB-like (rsR\' in V1)',
        'qrs_duration': '<130 ms (stretto)',
        'initial_q_lead_I': True,
        'description': 'QRS stretto con pattern RBBB'
    },
    'left_anterior_fascicle': {
        'axis': 'Inferiore destro',
        'pattern': 'Left Posterior Fascicular Block'
    },
    'posterior_fascicle': {
        'axis': 'Superiore sinistro',
        'pattern': 'Left Anterior Fascicular Block'
    }
}

# Anulus tricuspidale
TRICUSPID_ANNULUS_CRITERIA = {
    'bundle': 'LBBB',
    'lateral': {
        'transition': '>V3',
        'axis': 'Intermedio sinistro',
        'lead_I': 'R dominante',
        'aVL': 'Positivo',
        'inferior_discordance': 'DII positiva / DIII negativa',
        'notching': 'Possibile incisura in derivazioni inferiori'
    },
    'septal': {
        'transition': 'V3',
        'qrs_duration': 'Più stretto',
        'v1_pattern': 'QS (maggioranza)',
        'description': 'QRS più stretto rispetto alla parete libera'
    }
}

# Para-Hisiano (vicino al fascio di His)
PARA_HISIAN_CRITERIA = {
    'qrs_duration': '<130 ms (stretto - coinvolgimento sistema His)',
    'bundle': 'LBBB (tipico)',
    'v1_pattern': 'QS',
    'axis': 'Inferiore sinistro',
    'lead_I': 'R dominante',
    'aVL': 'Positiva',
    'lead_III': 'Isoelettrico o negativo',
    'III_II_ratio': '<1',
    'description': 'QRS stretto con aVL positiva distingue da RVOT',
    'warning': 'Rischio lesione fascio di His durante ablazione'
}

