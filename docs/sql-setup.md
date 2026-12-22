# SQL Setup

The SQL examples expect a table named `students` with the columns defined in `sql/schema.sql`.

1. Create a local SQLite database.
2. Execute `sql/schema.sql`.
3. Import the rows from `data/students.csv`.
4. Run individual analysis scripts from the `sql/` directory.
5. Run the data-quality checks after each import.

SQL dialect details can vary between database engines. Review date, numeric and window-function syntax before moving these queries to another platform.
