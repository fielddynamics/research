# Replay the matched comparison
Use Python 3.10+ with NumPy and SciPy, with assertions enabled.
From the extracted folder, run

    python -B studies/tetrix-steps/verify.py
    python -B tools/matched.py

This regenerates the step and matched tables, including individual signed errors and fold fits under synthesis/.
The replay starts from the frozen surfaces of study 33 (four relevant columns only), the study 38 gate powers, and AME extracts. Study 38 predictions are used only to check the reference. Different optimal regression fits can occur at ties. See studies/tetrix-mev/SOURCES.md for data provenance. The full lab archive includes the original surface construction.
