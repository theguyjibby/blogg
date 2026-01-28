from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required
from models import User
from extensions import db, login_manager

login_manager.login_view = 'auth.login'

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/sign-in', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not all(username, password):
            return jsonify({'error': "fill all fields"}), 400
        user = User.query.filter_by(username=username).first()
        if not user or not check_password_hash(user.password, password):
            return jsonify({'error': "invalid credentials"}), 400
        login_user(user)
        return jsonify({"logged in successfully"}), 200
    return render_template('login.html')

@auth_bp.route('/sign-up', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not all(username, password):
            return jsonify({'error': "fill all fields"}), 400
        if len(password) < 6:
            return jsonify({'error': "password must be at least 6 characters"}), 400
        user = User.query.filter_by(username=username).first()
        if user:
            return jsonify({'error': "username already exists"}), 400
        new_user = User(username=username, password=generate_password_hash(password))
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return jsonify({"signed up successfully"}), 200
    return render_template('register.html')



@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

