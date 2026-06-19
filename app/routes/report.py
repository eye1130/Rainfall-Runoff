from datetime import datetime
from flask import Blueprint, flash, redirect, url_for, send_file
from ..models import Basin, RunoffResult
from ..services.exporter import export_runoff_excel

report_bp = Blueprint('report', __name__)


@report_bp.route('/export/<int:basin_id>')
def export(basin_id):
    basin = Basin.query.get_or_404(basin_id)
    results = RunoffResult.query.filter_by(basin_id=basin_id).order_by(RunoffResult.time).all()

    if not results:
        flash('没有可导出的计算结果', 'danger')
        return redirect(url_for('calculate.index'))
    output = export_runoff_excel(basin, results)

    filename = f'入库流量计算结果_{basin.name}_{datetime.now().strftime("%Y%m%d")}.xlsx'
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=filename
    )
