import csv
import io

REQUIRED_FIELDS = ('feedback_id', 'source', 'text')
MAX_RECORDS = 50
MAX_TEXT_LENGTH = 2000
MAX_INPUT_CHARS = 250000
MAX_ROWS = 500


def load_feedback(csv_text: str):
    """Return normalized unique records and repeated IDs; reject conflicts."""
    if len(csv_text) > MAX_INPUT_CHARS:
        raise ValueError('Input exceeds character limit')
    reader = csv.DictReader(io.StringIO(csv_text.removeprefix('\ufeff')), strict=True)
    records, duplicates = {}, []
    try:
        headers = reader.fieldnames or []
        if len(headers) != len(set(headers)):
            raise ValueError('Duplicate column headers')
        if set(REQUIRED_FIELDS) - set(headers):
            raise ValueError('Missing required columns')
        for index, row in enumerate(reader, 1):
            if index > MAX_ROWS:
                raise ValueError('Input exceeds 500 rows')
            if None in row or any(v is None for v in row.values()):
                raise ValueError('Malformed CSV row')
            record = {key: row[key].strip() for key in REQUIRED_FIELDS}
            if not all(record.values()):
                raise ValueError('Blank required field')
            if len(record['text']) > MAX_TEXT_LENGTH:
                raise ValueError('Feedback exceeds 2000 characters')
            key = record['feedback_id']
            if key in records:
                if records[key] != record:
                    raise ValueError(f'Conflicting duplicate ID: {key}')
                duplicates.append(key)
                continue
            records[key] = record
            if len(records) > MAX_RECORDS:
                raise ValueError('Batch exceeds 50 unique records')
    except csv.Error as exc:
        raise ValueError('Malformed CSV input') from exc
    return list(records.values()), duplicates


def potential_duplicates(records):
    """Flag identical normalized text across distinct IDs, without deleting evidence."""
    groups = {}
    for record in records:
        key = ' '.join(record['text'].casefold().split())
        groups.setdefault(key, []).append(record['feedback_id'])
    return [ids for ids in groups.values() if len(ids) > 1]
