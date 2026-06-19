import os
from flask import Flask
from .config import Config
from .models import db


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    db.init_app(app)

    from .routes.basin import basin_bp
    from .routes.rainfall import rainfall_bp
    from .routes.calculate import calculate_bp
    from .routes.report import report_bp

    app.register_blueprint(basin_bp, url_prefix='/basin')
    app.register_blueprint(rainfall_bp, url_prefix='/rainfall')
    app.register_blueprint(calculate_bp, url_prefix='/calculate')
    app.register_blueprint(report_bp, url_prefix='/report')

    @app.route('/')
    def index():
        from flask import redirect, url_for
        return redirect(url_for('calculate.index'))

    with app.app_context():
        db.create_all()

    return app
