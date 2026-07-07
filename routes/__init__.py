from flask import Blueprint
from .auth import auth_bp
from .dashboard import dashboard_bp
from .wardrobe import wardrobe_bp
from .planner import planner_bp
from .analytics import analytics_bp
from .profile import profile_bp


def register_blueprints(app):
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(wardrobe_bp)
    app.register_blueprint(planner_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(profile_bp)
