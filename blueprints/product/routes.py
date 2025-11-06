from flask import Blueprint, render_template, request
import json
import os
from database.select import select_dict
from database.sql_provider import SQLProvider
from model_route import model_route
from decorators import login_required, role_required


product_bp = Blueprint('product_bp', __name__, template_folder='templates',  static_folder='static')

#основоной функциональный модуль, обрабатывает маршруты для get и post запросов
@product_bp.route('/product', methods=['GET'])
@role_required
def product_handler():
    return render_template("input_category.html")


@product_bp.route("/product", methods=['POST'])
@role_required
def product_result_handler():
    #данные из html формы
    user_data = request.form
    print("User data: ", user_data)

    # Получаем конфигурацию БД и провайдер SQL
    with open("data/dbconfig.json") as f:
        db_config = json.load(f)

    current_dir = os.path.dirname(__file__)
    sql_path = os.path.join(current_dir, '..', '..', 'sql')
    provider = SQLProvider(sql_path)

    try:
        res_info = model_route(db_config, user_data, provider)
        print("res_info.result = ", res_info.result)

        if res_info.status:
            if res_info.result:
                prod_title = f' Товары категории {user_data.get("prod_category", "N/A")}'
                return render_template("dynamic.html",
                                       prod_title=prod_title,
                                       products=res_info.result)
            else:
                return render_template("error.html",
                                       error_message="По вашему запросу товаров не найдено")
        else:
            return render_template("error.html",
                                   error_message="При выполнении произошла ошибка. Проверьте правильность введенных данных.")

    except Exception as e:
        print(f"Error: {e}")
        return render_template("error.html",
                               error_message=f"Системная ошибка: {str(e)}")