"""
File principale per testare il classificatore PVC.
"""

import sys
from pathlib import Path

# aggiunge la root del progetto al PYTHONPATH
ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))


from core.pvc_classifier import PVCClassifier
from test.test_cases import ClinicalTestCases


def main():
    """Test del classificatore su casi clinici"""

    # Inizializza classificatore
    classifier = PVCClassifier()

    print(classifier.get_classifier_info())
    print("\n" + "="*60)
    print("TESTING CLINICAL CASES")
    print("="*60)

    # Ottieni tutti i casi test
    test_cases = ClinicalTestCases.get_all_cases()

    # Testa ogni caso
    for case_name, ecg_features in test_cases:
        print(f"\n\n{'#'*60}")
        print(f"# {case_name}")
        print(f"{'#'*60}")

        # Classifica
        result = classifier.classify(ecg_features)

        # Mostra risultato
        print(result)

        input("Premi INVIO per il caso successivo...")


def test_single_case():
    """Test rapido di un singolo caso"""
    classifier = PVCClassifier()

    # Esempio: RVOT parete libera
    ecg = ClinicalTestCases.case_1_rvot_free_wall()
    result = classifier.classify(ecg)
    print(result)


if __name__ == "__main__":
    # Scegli quale test eseguire
    print("1. Testa tutti i casi")
    print("2. Test caso singolo")
    choice = input("Scelta (1/2): ")

    if choice == "1":
        main()
    else:
        test_single_case()
