import numpy as np
from explainability.feature_contributions import FeatureContributionExplainer
from explainability.narratives import model_agreement, generate_narrative

# Example features
feature_names = ["event_count", "failure_ratio", "avg_cpu", "entropy"]

X_normal = np.random.normal(0, 1, (50, 4))
x_anomaly = np.array([8, 0.6, 95, 3.5])

explainer = FeatureContributionExplainer()
explainer.fit_baseline(X_normal)

contribs = explainer.explain(x_anomaly, feature_names)

model_reasons = model_agreement(
    if_score=3.2,
    lof_score=1.4,
    ae_score=25,
    thresholds={"iforest": 4, "lof": 1.2, "ae": 10}
)

narrative = generate_narrative(
    entity="server-12",
    feature_contribs=contribs,
    model_reasons=model_reasons
)

print(narrative)
