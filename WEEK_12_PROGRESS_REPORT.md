# WEEK 12 PROJECT PROGRESS REPORT

**Project Title:** PoisonGuard – Automated Framework for Detecting and Preventing Data Poisoning and Backdoor Attacks in Machine Learning Models

**Project Code:** PRJ-28

**Domain:** Cybersecurity & Supply Chain Defense

**Week:** 12

**Date:** 28 November 2026

## 1. Tasks & Work Completed During This Week

- Completed Flask backend and Streamlit dashboard integration.
- Tested backend API health and verified successful server execution.
- Executed data poisoning and backdoor attack experiments.
- Completed poison detection and backdoor detection workflows.
- Completed mitigation and model retraining.
- Executed robust ensemble training and evaluated model performance.
- Completed final model evaluation.
- Verified model integrity using SHA-256.
- Executed the complete automated test suite with all 16 tests passing.

## 2. Roadblocks & Challenges Encountered

- Resolved Python module import errors while starting the Flask backend.
- Configured the Python path to resolve module import issues.
- Tested backend and dashboard integration.
- Identified limitations in Isolation Forest poison detection, which detected 2 out of 45 poisoned samples.

## 3. Plan & Roadmap for Next Week

- Review and improve the poison detection mechanism.
- Complete final project documentation.
- Organize project screenshots and demonstration materials.
- Review the source code and project structure.
- Prepare for final project presentation and viva.

## 4. Technologies / Tools Used

- Python 3.12
- Flask
- Streamlit
- Scikit-learn
- Random Forest
- Voting Classifier / Robust Ensemble
- Isolation Forest
- NumPy and Pandas
- Pytest
- SHA-256
- Visual Studio Code
- Git and GitHub

## 5. Development Hours Invested

[Enter actual development and testing hours]

## 6. Key Learning Outcome

- Learned to integrate a machine learning security framework with Flask and Streamlit.
- Gained practical experience in data poisoning and backdoor attack simulation.
- Understood poison detection, mitigation, and model retraining.
- Learned to evaluate models using accuracy, precision, recall, and F1 score.
- Gained experience in automated testing and SHA-256 model integrity verification.
- Improved debugging and software integration skills.

## 7. GitHub Repository / Commit URL

https://github.com/jankithaankitha-sudo/POISONGUARD-PROJECT

Final commit URL: To be added after pushing.

## 8. Supporting Document / Demo Link

Final project screenshots and demonstration video: To be added.

## Project Evaluation Results

- Baseline Accuracy: 95.61%
- Poisoned Model Accuracy: 94.74%
- Mitigated Model Accuracy: 95.61%
- Robust Ensemble Accuracy: 96.49%
- Robust Ensemble Precision: 95.95%
- Robust Ensemble Recall: 98.61%
- Robust Ensemble F1 Score: 97.26%
- Automated Tests: 16 Passed
- Model Integrity: SHA-256 Verified

**Detection Limitation:** Isolation Forest detected 2 out of 45 poisoned samples, resulting in a detection rate of 4.44%. Further improvement is required.

**Overall Status:** Major implementation, integration, training, mitigation, testing, and model integrity verification completed. Final documentation and submission preparation remain.
