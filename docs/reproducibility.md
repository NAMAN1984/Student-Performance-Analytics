# Reproducibility

The project uses a CSV input file and deterministic pandas aggregations. To reproduce the analysis:

1. Use Python 3.11 or a compatible newer version.
2. Install dependencies from `requirements.txt`.
3. Keep the source CSV unchanged or record any edits.
4. Run `python src/analyze.py` for static outputs.
5. Run `streamlit run app.py` for the interactive dashboard.
6. Run `python -m unittest discover -s tests -v` to execute tests.

Record the Python and package versions when preparing a formal report. The bundled data is synthetic demonstration data, not an official student record.
