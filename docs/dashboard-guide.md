# Dashboard Guide

## Getting started
Install the packages in `requirements.txt`, then run `streamlit run app.py`. The dashboard opens in your browser.

## Filters
Use the department and year selectors in the sidebar. All headline metrics, charts and the records table respond to the selected groups. If no records match, the dashboard displays a warning instead of misleading empty metrics.

## Metrics
- Student count: number of filtered records.
- Average marks: arithmetic mean of final marks.
- Attendance: arithmetic mean of attendance percentages.
- Pass rate: percentage scoring at least 40 marks.

## Charts
Department averages compare groups, grade distribution shows the mix of grade categories, and scatter charts help explore relationships between attendance or study time and final marks.

## Export
The download button exports only the currently filtered rows as CSV. Check the selected filters before sharing an export.
