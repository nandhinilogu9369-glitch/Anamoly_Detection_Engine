# Large-Scale Anomaly Detection Engine (Batch + Streaming)

## Overview

This project implements a large-scale anomaly detection engine designed to identify abnormal behavior in enterprise system, application, and network logs. The system supports both **batch processing** and **real-time streaming** pipelines and operates in a fully **unsupervised** manner without labeled data.

The primary focus of this project is reasoning about **model behavior, system design, and trade-offs**, rather than maximizing raw accuracy metrics. The solution simulates real-world SOC and enterprise analytics workloads with an emphasis on **scalability, robustness, and explainability**.

---

## 🏗 Architecture

The system follows a modular pipeline architecture. Logs are ingested in batch or streaming mode, transformed using sliding-window feature engineering, analyzed using multiple unsupervised models, and combined through ensemble scoring and thresholding. An explainability layer provides interpretable insights for detected anomalies.

> A detailed architectural explanation is provided in `docs/architecture.md`.

---

## 🔄 System Flow

1. **Log Generator**
   Generates synthetic enterprise logs with both normal and anomalous behavior for batch and streaming pipelines.

2. **Data Ingestion**
   Batch logs are processed from stored sources, while streaming logs are handled as real-time events.

3. **Feature Engineering**
   Sliding and rolling windows extract statistical features such as event counts, CPU usage, failure ratios, and entropy.

4. **Anomaly Detection Models**
   Multiple unsupervised models operate in parallel:

   * **Isolation Forest** (global anomalies)
   * **Local Outlier Factor** (local density anomalies)
   * **Autoencoder** (reconstruction-based anomalies)

5. **Ensemble Scoring**
   Model outputs are normalized and aggregated to produce a unified anomaly score.

6. **Thresholding**
   Percentile-based or static thresholds are applied to flag anomalous events.

7. **Explainability**
   Anomaly decisions are interpreted using feature deviation scores and model agreement signals.

8. **Interfaces**
   Results are exposed via CLI tools for batch and streaming execution and through a REST API built with FastAPI.

---

## 🧪 Key Features

* Batch and real-time streaming anomaly detection
* Fully unsupervised learning approach
* Ensemble modeling to reduce false positives
* Explainable anomaly detection decisions
* CLI tools and REST API integration
* Modular, extensible Python codebase (no notebooks)

---

## 📊 Evaluation Philosophy

Due to the lack of labeled ground truth in real-world anomaly detection problems, traditional accuracy metrics are intentionally de-emphasized.

Instead, the system is evaluated based on:

* Model stability and consistency
* Sensitivity to rare events
* Robustness to noise
* False-positive behavior
* Interpretability of anomaly decisions

> Detailed reasoning is documented in:
> `docs/model_evaluation.md`
> `docs/false_positive_analysis.md`

---

## 📁 Repository Structure

```
├── api/       # REST API (FastAPI)
├── cli/       # Batch and streaming CLI tools
├── models/    # Anomaly detection models
├── features/  # Feature engineering logic
├── ensemble/  # Ensemble scoring and thresholds
├── utils/     # Shared utilities
├── docs/      # Evaluation and architecture docs
├── tests/     # Test cases
├── anomaly_detection_architecture.png
├── README.md
└── requirements.txt
```

---

## ▶️ How to Run

**Install dependencies:**

```bash
pip install -r requirements.txt
```

**Run batch detection:**

```bash
python -m cli.run_batch --rows 120
```

**Run streaming detection:**

```bash
python -m cli.run_stream
```

**Start REST API:**

```bash
uvicorn api.app:app
```

**Open Swagger UI:**

```
http://127.0.0.1:8000/docs
```

---

## ⚠️ Limitations & Future Work

* Concept drift handling is limited in streaming mode
* Thresholds are currently static or percentile-based
* Feedback-driven learning is not yet implemented

Future improvements include adaptive thresholds, online learning, and alert feedback loops.

---

## 📄 Compliance Notes

* No notebooks are used in the final implementation
* No paid APIs or platforms are used
* Entire project is implemented using open-source tools
* Emphasis is placed on reasoning, system design, and analysis

---

## 📄 License

This project is intended for academic and learning purposes.
 