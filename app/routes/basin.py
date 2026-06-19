from flask import Blueprint, render_template, request, redirect, url_for, flash
from ..models import db, Basin

basin_bp = Blueprint('basin', __name__)


@basin_bp.route('/')
def list():
    basins = Basin.query.order_by(Basin.name).all()
    return render_template('basin/list.html', basins=basins)


@basin_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        area = request.form.get('area', type=float)
        default_c = request.form.get('default_c', type=float, default=0.5)
        note = request.form.get('note', '').strip()

        if not name or not area:
            flash('请输入流域名称和集雨面积', 'danger')
            return render_template('basin/form.html')

        if Basin.query.filter_by(name=name).first():
            flash('流域名称已存在', 'danger')
            return render_template('basin/form.html')

        basin = Basin(name=name, area=area, default_c=default_c, note=note)
        db.session.add(basin)
        db.session.commit()
        flash('流域添加成功', 'success')
        return redirect(url_for('basin.list'))

    return render_template('basin/form.html')


@basin_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    basin = Basin.query.get_or_404(id)

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        area = request.form.get('area', type=float)
        default_c = request.form.get('default_c', type=float, default=0.5)
        note = request.form.get('note', '').strip()

        if not name or not area:
            flash('请输入流域名称和集雨面积', 'danger')
            return render_template('basin/form.html', basin=basin)

        existing = Basin.query.filter_by(name=name).first()
        if existing and existing.id != id:
            flash('流域名称已存在', 'danger')
            return render_template('basin/form.html', basin=basin)

        basin.name = name
        basin.area = area
        basin.default_c = default_c
        basin.note = note
        db.session.commit()
        flash('流域更新成功', 'success')
        return redirect(url_for('basin.list'))

    return render_template('basin/form.html', basin=basin)


@basin_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    basin = Basin.query.get_or_404(id)
    db.session.delete(basin)
    db.session.commit()
    flash('流域已删除', 'success')
    return redirect(url_for('basin.list'))
