from datetime import datetime
from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from ..models import db, Basin, RainfallData, RunoffResult
from ..services.calculator import calculate_runoff

calculate_bp = Blueprint('calculate', __name__)


@calculate_bp.route('/')
def index():
    basin_id = request.args.get('basin_id', type=int)
    basins = Basin.query.order_by(Basin.name).all()
    selected_basin = Basin.query.get(basin_id) if basin_id else None
    return render_template('calculate/result.html', basins=basins, selected_basin=selected_basin)


@calculate_bp.route('/run', methods=['POST'])
def run():
    basin_id = request.form.get('basin_id', type=int)
    start_time = request.form.get('start_time', '').strip()
    end_time = request.form.get('end_time', '').strip()
    interval_minutes = request.form.get('interval_minutes', type=int, default=60)
    custom_c = request.form.get('custom_c', type=float)

    if not basin_id:
        return jsonify({'error': '请选择流域'}), 400

    basin = Basin.query.get(basin_id)
    if not basin:
        return jsonify({'error': '流域不存在'}), 400

    coefficient = custom_c if custom_c else basin.default_c

    query = RainfallData.query.filter_by(basin_id=basin_id)

    if start_time:
        try:
            query = query.filter(RainfallData.time >= datetime.fromisoformat(start_time))
        except ValueError:
            return jsonify({'error': '开始时间格式错误'}), 400

    if end_time:
        try:
            query = query.filter(RainfallData.time <= datetime.fromisoformat(end_time))
        except ValueError:
            return jsonify({'error': '结束时间格式错误'}), 400

    records = query.order_by(RainfallData.time).all()
    if not records:
        return jsonify({'error': '所选时段无降雨数据'}), 400

    results = calculate_runoff(records, basin.area, coefficient, interval_minutes)

    RunoffResult.query.filter_by(basin_id=basin_id).delete()

    for r in results:
        result = RunoffResult(
            basin_id=basin_id,
            time=r['time'],
            rainfall=r['rainfall'],
            intensity=r['intensity'],
            coefficient=r['coefficient'],
            runoff=r['runoff']
        )
        db.session.add(result)
    db.session.commit()

    data = [{
        'time': r['time'].strftime('%Y-%m-%d %H:%M'),
        'rainfall': round(r['rainfall'], 1),
        'intensity': round(r['intensity'], 2),
        'runoff': round(r['runoff'], 3)
    } for r in results]

    return jsonify({
        'basin_name': basin.name,
        'area': basin.area,
        'coefficient': coefficient,
        'interval_minutes': interval_minutes,
        'data': data
    })


@calculate_bp.route('/result/<int:basin_id>')
def result(basin_id):
    return redirect(url_for('calculate.index', basin_id=basin_id))
