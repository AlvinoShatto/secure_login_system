from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, session, url_for
from flask_login import current_user, login_required, login_user, logout_user

from .extensions import db
from .forms import LoginForm, LogoutForm, RegistrationForm, TwoFactorForm
from .models import User
from .security import build_totp_uri, generate_totp_secret, qr_code_data_uri, verify_totp_code


main_bp = Blueprint("main", __name__)


def _complete_login(user: User, remember: bool = False):
    login_user(user, remember=remember)
    user.last_login_at = datetime.utcnow()
    db.session.commit()
    session.pop("pre_2fa_user_id", None)
    session.pop("pre_2fa_remember", None)
    flash("Signed in successfully.", "success")
    return redirect(url_for("main.dashboard"))


@main_bp.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return render_template("index.html")


@main_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(email=form.email.data.strip().lower())
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("Account created. Sign in to continue.", "success")
        return redirect(url_for("main.login"))

    return render_template("register.html", form=form)


@main_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        user = User.query.filter_by(email=email).first()

        if user is None or not user.check_password(form.password.data):
            flash("Invalid email or password.", "danger")
            return render_template("login.html", form=form), 401

        session["pre_2fa_user_id"] = user.id
        session["pre_2fa_remember"] = bool(form.remember_me.data)

        if user.requires_two_factor():
            return redirect(url_for("main.verify_two_factor"))

        return _complete_login(user, remember=bool(form.remember_me.data))

    return render_template("login.html", form=form)


@main_bp.route("/verify-2fa", methods=["GET", "POST"])
def verify_two_factor():
    user_id = session.get("pre_2fa_user_id")
    if user_id is None:
        return redirect(url_for("main.login"))

    user = db.session.get(User, user_id)
    if user is None:
        session.pop("pre_2fa_user_id", None)
        session.pop("pre_2fa_remember", None)
        flash("Login session expired. Sign in again.", "warning")
        return redirect(url_for("main.login"))

    form = TwoFactorForm()
    if form.validate_on_submit():
        if user.totp_secret and verify_totp_code(user.totp_secret, form.code.data.strip()):
            remember = bool(session.get("pre_2fa_remember", False))
            return _complete_login(user, remember=remember)

        flash("The authentication code was invalid.", "danger")

    return render_template("verify_2fa.html", form=form, email=user.email)


@main_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@main_bp.route("/two-factor/enable", methods=["GET", "POST"])
@login_required
def enable_two_factor():
    form = TwoFactorForm()
    secret = session.get("pending_2fa_secret")

    if secret is None:
        secret = generate_totp_secret()
        session["pending_2fa_secret"] = secret

    provisioning_uri = build_totp_uri(current_user.email, secret)
    qr_data = qr_code_data_uri(provisioning_uri)

    if form.validate_on_submit():
        if verify_totp_code(secret, form.code.data.strip()):
            current_user.totp_secret = secret
            current_user.totp_enabled = True
            db.session.commit()
            session.pop("pending_2fa_secret", None)
            flash("Two-factor authentication enabled.", "success")
            return redirect(url_for("main.dashboard"))

        flash("That code did not match. Try again.", "danger")

    return render_template(
        "enable_2fa.html",
        form=form,
        secret=secret,
        provisioning_uri=provisioning_uri,
        qr_data=qr_data,
    )


@main_bp.route("/two-factor/disable", methods=["POST"])
@login_required
def disable_two_factor():
    current_user.totp_secret = None
    current_user.totp_enabled = False
    db.session.commit()
    flash("Two-factor authentication disabled.", "info")
    return redirect(url_for("main.dashboard"))


@main_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    session.clear()
    flash("You have been signed out.", "info")
    return redirect(url_for("main.index"))
