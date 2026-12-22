# Quality Assurance for Data Changes

Whenever the CSV or validation logic changes:

- Compare the CSV header with the data dictionary.
- Confirm student IDs remain unique.
- Check all numeric ranges.
- Verify that year values are whole numbers.
- Run the complete unit-test suite.
- Review summary totals against a manual calculation on a small sample.
- Confirm the dashboard still handles an empty filtered result.
- Review exported CSV contents for unintended fields.

Record the exact dataset revision used for any report so results can be reproduced.
