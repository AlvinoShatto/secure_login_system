from flask import Flask
from flask_wtf.csrf import generate_csrf

from config import Config

from .extensions import csrf, db, login_manager
from .forms import LogoutForm
from .models import User


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    login_manager.login_view = "main.login"
    login_manager.login_message_category = "warning"

    @app.context_processor
    def inject_common_helpers():
        return {"csrf_token": generate_csrf, "logout_form": LogoutForm()}

    from .routes import main_bp

    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()

    return app


@login_manager.user_loader
def load_user(user_id: str):
    if not user_id or not user_id.isdigit():
        return None
    return db.session.get(User, int(user_id))
