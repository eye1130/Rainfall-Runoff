from datetime import timedelta


def calculate_runoff(records, area, coefficient, interval_minutes=60):
    results = []
    interval_hours = interval_minutes / 60.0

    for record in records:
        intensity = record.rainfall / interval_hours if interval_hours > 0 else 0
        runoff = coefficient * intensity * area / 3.6

        results.append({
            'time': record.time,
            'rainfall': record.rainfall,
            'intensity': intensity,
            'coefficient': coefficient,
            'runoff': runoff
        })

    return results
