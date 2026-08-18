import clinical_inputs
import Brain_screening_Engine

patient_metrics = clinical_inputs.get_clinical_data()

# Lowercase strings to handle casing variations cleanly
headaches = str(patient_metrics.get("headache_severity")).lower()
seizure = str(patient_metrics.get("seizure_activity")).lower()
motor = str(patient_metrics.get("motor_weakness")).lower()
vision = str(patient_metrics.get("papilledema")).lower()
hearing = str(patient_metrics.get("hearing_loss")).lower()
csf = str(patient_metrics.get("lumbar_puncture")).lower()
blood = str(patient_metrics.get("blood_markers")).lower()

risk_counter = 0


if headaches == "yes":
    risk_counter += 2
elif headaches == "sometimes":
    risk_counter += 1

for metric in [seizure, motor, vision]:
    if metric in ["yes", "sometimes"]:
        risk_counter += 5

if hearing in ["yes", "sometimes"]:
    risk_counter += 5 if hearing == "yes" else 3

if csf in ["yes", "sometimes"]:
    risk_counter += 5 if csf == "yes" else 3

if blood in ["yes", "sometimes"]:
    risk_counter += 5 if blood == "yes" else 3

print(f"Total Risk Score: {risk_counter}")

# Clinical threshold action
if risk_counter >= 8:
    print("\n[Clinical Alert] Risk threshold met for further neurological evaluation.")
    print("Please proceed with a diagnostic scan and upload the imaging results.")
    print("=== BRAIN SCREENING MODE IS ACTIVE ===")
    brain_cancer_screening = Brain_screening_Engine.image_screening()
