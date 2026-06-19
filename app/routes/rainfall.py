import os
from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from ..models import db, Basin, RainfallData
from ..services.importer import import_rainfall_file

rainfall_bp = Blueprint('rainfall', __name__)


@rainfall_bp.route('/')
def list():
    basin_id = request.args.get('basin_id', type=int)
    query = RainfallData.query

    if basin_id:
        query = query.filter_by(basin_id=basin_id)

    records = query.order_by(RainfallData.time.desc()).all()
    basins = Basin.query.order_by(Basin.name).all()
    return render_template('rainfall/list.html', records=records, basins=basins, selected_basin_id=basin_id)


@rainfall_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        basin_id = request.form.get('basin_id', type=int)
        time_str = request.form.get('time', '').strip()
        rainfall = request.form.get('rainfall', type=float)
        source = request.form.get('source', '手工录入')

        if not basin_id or not time_str or rainfall is None:
            flash('请填写完整信息', 'danger')
            basins = Basin.query.order_by(Basin.name).all()
            return render_template('rainfall/form.html', basins=basins)

        try:
            time = datetime.fromisoformat(time_str)
        except ValueError:
            flash('时间格式错误，请使用 YYYY-MM-DD HH:MM 格式', 'danger')
            basins = Basin.query.order_by(Basin.name).all()
            return render_template('rainfall/form.html', basins=basins)

        record = RainfallData(basin_id=basin_id, time=time, rainfall=rainfall, source=source)
        db.session.add(record)
        db.session.commit()
        flash('降雨数据录入成功', 'success')
        return redirect(url_for('rainfall.list'))

    basins = Basin.query.order_by(Basin.name).all()
    return render_template('rainfall/form.html', basins=basins)


@rainfall_bp.route('/import', methods=['GET', 'POST'])
def import_file():
    if request.method == 'POST':
        basin_id = request.form.get('basin_id', type=int)
        source = request.form.get('source', 'Excel导入')
        file = request.files.get('file')

        if not basin_id or not file or file.filename == '':
            flash('请选择流域和上传文件', 'danger')
            basins = Basin.query.order_by(Basin.name).all()
            return render_template('rainfall/import.html', basins=basins)

        filename = secure_filename(file.filename)
        upload_dir = current_app.config['UPLOAD_FOLDER']
        filepath = os.path.join(upload_dir, filename)
        file.save(filepath)

        try:
            count = import_rainfall_file(filepath, basin_id, source)
            flash(f'成功导入 {count} 条降雨数据', 'success')
        except Exception as e:
            flash(f'导入失败：{str(e)}', 'danger')
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)

        return redirect(url_for('rainfall.list'))

    basins = Basin.query.order_by(Basin.name).all()
    return render_template('rainfall/import.html', basins=basins)


@rainfall_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    record = RainfallData.query.get_or_404(id)
    db.session.delete(record)
    db.session.commit()
    flash('降雨数据已删除', 'success')
    return redirect(url_for('rainfall.list'))
