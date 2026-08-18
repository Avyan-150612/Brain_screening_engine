# Brain_Screening_Master_File
This is a Neuro-Oncological Symptom Triage & Screening Engine with data-driven Python application designed to streamline patient intake for neurological assessments. This software implements a weighted clinical risk-scoring algorithm to process diagnostic patient metrics and automatically trigger secondary diagnostic imaging pipelines Tech Stack & Architecture

Language: Python 3
Paradigm: Modular Software Design
Primary Mechanics: Heuristic risk-weighting, string data normalisation, and conditional pipeline automation.

Algorithmic Logic & Weighting Profile:
The script ingests clinical inputs and maps qualitative symptom severities into an integer-based risk scale to prevent unnecessary diagnostic imaging overhead while maintaining zero false negatives for high-risk patients.

| Symptom / Marker Vector | Condition Met | Cumulative Risk Weight |
| :--- | :--- | :--- |
| `headache_severity` | "yes" / "sometimes" | +2 / +1 |
| `seizure_activity` | "yes" / "sometimes" | +5 |
| `motor_weakness` | "yes" / "sometimes" | +5 |
| `papilledema` (Vision) | "yes" / "sometimes" | +5 |
| `hearing_loss` | "yes" / "sometimes" | +5 / +3 |
| `lumbar_puncture` (CSF) | "yes" / "sometimes" | +5 / +3 |
| `blood_markers` | "yes" / "sometimes" | +5 / +3 |

Clinical Alert Threshold
Risk Score < 8: Standard monitoring recommendation.
Risk Score ≥ 8: Triggers a system level [Clinical Alert]`, halting standard processing and dynamically spinning up the Brain_screening_Engine.image_screening() module for immediate neuro-imaging evaluation.

Repository Structure
* Brain_Screening_Master_File: Core routing and execution file handling risk validation and threshold management.
* clinical_inputs.py: Abstracted data-ingestion layer parsing structured dictionary objects.
* Brain_screening_Engine.py: Secondary software module executing automated diagnostic imaging screening procedures.

Execution Instructions:
Ensure all local application components are cloned into the same directory root. Run the deployment pipeline via your terminal:

bash
python main.py

 



