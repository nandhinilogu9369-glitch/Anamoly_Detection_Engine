# explainability/narratives.py

from datetime import datetime

def model_agreement(if_score, lof_score, ae_score, thresholds):
    reasons = []

    if if_score < thresholds["iforest"]:
        reasons.append("Isolated quickly by Isolation Forest")

    if lof_score > thresholds["lof"]:
        reasons.append("Low local density detected by LOF")

    if ae_score > thresholds["ae"]:
        reasons.append("High reconstruction error in Autoencoder")

    return reasons


def generate_narrative(entity, feature_contribs, model_reasons):
    lines = []
    lines.append(f"Anomalous behavior detected for entity: {entity}")
    lines.append(f"Timestamp: {datetime.now().isoformat()}")
    lines.append("")

    lines.append("Key contributing features:")
    for feat, score in feature_contribs.items():
        if abs(score) > 2:
            lines.append(f" - {feat} deviated significantly (z={score})")

    lines.append("")
    lines.append("Model signals:")
    for r in model_reasons:
        lines.append(f" - {r}")

    return "\n".join(lines)
