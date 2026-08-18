def get_clinical_data():
    """Prompts the user for clinical metrics and returns a standardized dictionary."""
    print("There will be a series of questions. Please answer as fully as you can.")
    print("This is your clinical questionnaire.\n")

    # Strip whitespace and capitalize to handle user formatting variety
    headaches = input("- Do you have any unexplained or sudden headaches? (No, Sometimes, Yes): ").strip()
    seizure = input("- Unexplained seizures or muscle twitching? (No, Sometimes, Yes): ").strip()
    motor = input("- Any weakness or numbness on one side of the body? (No, Sometimes, Yes): ").strip()
    vision = input("- Eye Exam: Is there swelling of the optic nerve/blurred vision? (No, Sometimes, Yes): ").strip()
    hearing = input("- Ear Exam: Any sudden hearing loss or severe ringing/tinnitus? (No, Sometimes, Yes): ").strip()
    csf = input("- Spinal Fluid: Elevated CSF protein/pressure or tumor markers? (No, Sometimes, Yes): ").strip()
    blood = input("- Blood Work: Any abnormal hormone levels or inflammation spikes? (No, Sometimes, Yes): ").strip()

    return {
        "headache_severity": headaches,
        "seizure_activity": seizure,
        "motor_weakness": motor,
        "papilledema": vision,
        "hearing_loss": hearing,
        "lumbar_puncture": csf,
        "blood_markers": blood
    }
