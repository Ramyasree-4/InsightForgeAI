import csv
from io import TextIOWrapper

try:
    import openpyxl
except ImportError:
    openpyxl = None


def _ensure_text_reader(file):
    try:
        file.seek(0)
    except Exception:
        pass
    if hasattr(file, "read"):
        sample = file.read(0)
        if isinstance(sample, bytes):
            try:
                file.seek(0)
            except Exception:
                pass
            return TextIOWrapper(file, encoding="utf-8", newline="")
    try:
        file.seek(0)
    except Exception:
        pass
    return file


def load_dataset(file):
    filename = getattr(file, "name", "")
    if filename.lower().endswith(".csv"):
        reader = csv.DictReader(_ensure_text_reader(file))
        rows = [dict(row) for row in reader]
        columns = reader.fieldnames or []
        return rows, columns

    if filename.lower().endswith((".xlsx", ".xls")):
        if openpyxl is None:
            raise ImportError("openpyxl is required to read Excel files. Install it or use CSV files.")
        from openpyxl import load_workbook

        file.seek(0)
        workbook = load_workbook(file, data_only=True)
        sheet = workbook.active
        values = list(sheet.iter_rows(values_only=True))
        if not values:
            return [], []

        header = [str(cell) if cell is not None else "" for cell in values[0]]
        rows = []
        for row_values in values[1:]:
            row = {header[i]: row_values[i] for i in range(len(header))}
            rows.append(row)
        return rows, header

    raise ValueError("Unsupported file format. Please upload a CSV or Excel file.")
