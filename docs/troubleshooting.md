# Troubleshooting

## Module not found
Activate the intended Python environment and install packages with `pip install -r requirements.txt`.

## Streamlit command not found
Run `python -m streamlit run app.py` from the repository root.

## CSV file not found
Confirm that `data/students.csv` exists and that commands are run from the repository checkout.

## Missing columns or invalid values
Compare the CSV header with [the data dictionary](data-dictionary.md). Check for duplicate IDs, blank required cells and values outside documented ranges.

## Chart does not appear
Check that the filtered dataset contains rows and that Matplotlib completed without an error. Generated command-line charts are written under `outputs/`.
