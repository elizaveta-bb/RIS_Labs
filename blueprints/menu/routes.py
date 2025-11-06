from flask import Blueprint, render_template, session, url_for
from decorators import login_required

menu_bp = Blueprint('menu_bp', __name__, template_folder='templates', static_folder='static')

#простой модуль глаавного меню, обрабатывает корневой url
@menu_bp.route('/')
@login_required
def main_menu():
    user = session.get('user', {})
    return render_template('main_menu.html')

