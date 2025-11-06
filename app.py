import json
import os
from flask import Flask, render_template, redirect, url_for, request, session
from blueprints.auth.routes import auth_bp
from blueprints.menu.routes import menu_bp
from blueprints.product.routes import product_bp


#создаём экземпляр фласк приложения
app = Flask(__name__)
app.secret_key = 'secret'

#регистрируем блюпринты для модульной структуры
app.register_blueprint(auth_bp)
app.register_blueprint(menu_bp)
app.register_blueprint(product_bp)



@app.before_request
def check_authentication():
    if request.endpoint in ['static', 'auth_bp.login_handler', 'auth_bp.login_result_handler']:
        return
    if 'user' not in session:
        return redirect(url_for('auth_bp.login_handler'))


@app.errorhandler(404)
def page_not_found(e):
    if 'user' in session:
        return render_template('main_menu.html'), 404
    else:
        return redirect(url_for('auth_bp.login_handler'))


@app.errorhandler(403)
def access_denied(e):
    return render_template('error.html', error_message="Доступ запрещен. Недостаточно прав."), 403


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000, debug=True)