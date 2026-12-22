# Schema Change Impact Review

When changing a dataset field:
1. Update the data dictionary.
2. Update required-column validation.
3. Review SQL schema and queries.
4. Update reporting helpers and dashboard views.
5. Add or revise unit tests.
6. Update sample data and documentation.
7. Confirm existing CSV exports remain understandable.

A schema change should be treated as breaking when existing analysis scripts or dashboards can no longer read prior datasets.
