from flask import Flask, render_template, request
from pathlib import Path
import sys

# aggiungi la root del progetto al path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core.ecg_features import (
    ECGFeatures,
    BundlePattern,
    Axis,
    LeadPolarity,
    V1Morphology,
)
from core.pvc_classifier import PVCClassifier


app = Flask(__name__)


def parse_bundle(value: str) -> BundlePattern:
    mapping = {
        "LBBB": BundlePattern.LBBB,
        "RBBB": BundlePattern.RBBB,
        "NARROW": BundlePattern.NARROW,
    }
    return mapping[value]


def parse_polarity(value: str) -> LeadPolarity:
    mapping = {
        "POSITIVE": LeadPolarity.POSITIVE,
        "NEGATIVE": LeadPolarity.NEGATIVE,
        "BIPHASIC": LeadPolarity.BIPHASIC,
        "ISOELECTRIC": LeadPolarity.ISOELECTRIC,
    }
    return mapping[value]


def parse_v1(value: str) -> V1Morphology:
    mapping = {
        "QS": V1Morphology.QS,
        "R": V1Morphology.R,
        "RS": V1Morphology.RS,
        "RSR": V1Morphology.RSR,
        "QR": V1Morphology.QR,
        "MULTIPHASIC": V1Morphology.MULTIPHASIC,
    }
    return mapping[value]


def infer_axis(
    lead_I: LeadPolarity,
    lead_II: LeadPolarity,
    lead_III: LeadPolarity,
    lead_aVF: LeadPolarity,
) -> Axis:
    """
    Stima grossolana dell'asse QRS da I, II, III, aVF.
    Basta POSITIVE/NEGATIVE, ignoriamo biphasic/isoelectric.
    """

    def is_pos(p: LeadPolarity) -> bool:
        return p == LeadPolarity.POSITIVE

    # II e aVF positivi → asse inferiore
    if is_pos(lead_II) and is_pos(lead_aVF):
        if is_pos(lead_I):
            return Axis.INFERIOR          # normale / inferiore
        else:
            return Axis.RIGHT_INFERIOR    # più destro

    # II e aVF negativi → asse superiore
    if (not is_pos(lead_II)) and (not is_pos(lead_aVF)):
        if is_pos(lead_I):
            return Axis.LEFT_SUPERIOR
        else:
            return Axis.SUPERIOR

    # altrimenti intermedio
    return Axis.INTERMEDIATE


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # 1) leggi i dati dal form
        bundle = parse_bundle(request.form["bundle_pattern"])
        transition = int(request.form["transition"])
        v1 = parse_v1(request.form["v1_morph"])

        lead_I = parse_polarity(request.form["lead_I"])
        lead_II = parse_polarity(request.form["lead_II"])
        lead_III = parse_polarity(request.form["lead_III"])
        lead_aVL = parse_polarity(request.form["lead_aVL"])
        lead_aVF = parse_polarity(request.form["lead_aVF"])

        qrs_duration = request.form.get("qrs_duration") or None
        qrs_duration = int(qrs_duration) if qrs_duration else None

        # 2) calcola l'asse dalle derivazioni arti
        axis = infer_axis(lead_I, lead_II, lead_III, lead_aVF)

        # 3) costruisci l’oggetto ECGFeatures
        ecg = ECGFeatures(
            bundle_pattern=bundle,
            precordial_transition=transition,
            frontal_axis=axis,
            lead_I_polarity=lead_I,
            lead_aVL_polarity=lead_aVL,
            lead_II_polarity=lead_II,
            lead_III_polarity=lead_III,
            v1_morphology=v1,
            qrs_duration=qrs_duration,
        )

        # 4) chiama il classificatore
        classifier = PVCClassifier()
        result = classifier.classify(ecg)

        # 5) mostra il risultato
        return render_template(
            "result.html",
            origin=result.origin,
            confidence=int(result.confidence * 100),
            reasoning=result.reasoning,
            differential=result.differential,
        )

    # GET → mostra il form
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
