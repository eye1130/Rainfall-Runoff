import pandas as pd
from datetime import datetime
from ..models import db, RainfallData


def import_rainfall_file(filepath, basin_id, source='Excel导入'):
    ext = filepath.lower().split('.')[-1]

    if ext == 'csv':
        df = pd.read_csv(filepath)
    elif ext in ('xlsx', 'xls'):
        df = pd.read_excel(filepath)
    else:
        raise ValueError(f'不支持的文件格式: {ext}')

    if df.empty:
        raise ValueError('文件为空')

    columns = [str(c).strip() for c in df.columns]

    time_col = _find_column(columns, ['时间', 'time', '时段', '日期'])
    rainfall_col = _find_column(columns, ['降雨', 'rainfall', '雨量', '降水', '降雨量'])

    if not time_col or not rainfall_col:
        raise ValueError(f'无法自动识别时间列和降雨列。可用列: {", ".join(columns)}')

    count = 0
    for _, row in df.iterrows():
        time_val = row[time_col]
        rainfall_val = row[rainfall_col]

        if pd.isna(rainfall_val):
            continue

        if isinstance(time_val, str):
            try:
                time = datetime.fromisoformat(time_val)
            except ValueError:
                time = pd.to_datetime(time_val).to_pydatetime()
        elif isinstance(time_val, (datetime, pd.Timestamp)):
            time = time_val if isinstance(time_val, datetime) else time_val.to_pydatetime()
        else:
            continue

        record = RainfallData(
            basin_id=basin_id,
            time=time,
            rainfall=float(rainfall_val),
            source=source
        )
        db.session.add(record)
        count += 1

    db.session.commit()
    return count


def _find_column(columns, candidates):
    for col in columns:
        col_lower = col.lower()
        for candidate in candidates:
            if candidate.lower() in col_lower:
                return col
    return None
