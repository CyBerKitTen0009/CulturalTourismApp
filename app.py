'''
Date: 2025-10-17 17:38:08
LastEditors: CyBerKitTen0009 jyzjyzjyz1121@outlook.com
LastEditTime: 2025-10-17 22:24:52
FilePath: /App0.1.1/app.py
'''
from flask import Flask
from flask_cors import CORS  # 处理跨域
from config import Config
from models import db
from models import Itinerary
from init_db import init_itineraries
from routes.user_routes import user_bp
from routes.itinerary_routes import itinerary_bp
from routes.emergency_routes import emergency_bp

from flask import render_template



def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # 初始化扩展
    CORS(app)  # 允许跨域请求
    db.init_app(app)
    
    # 注册蓝图
    app.register_blueprint(user_bp)
    app.register_blueprint(itinerary_bp)
    app.register_blueprint(emergency_bp)
    
    @app.route('/')
    def index():
        return render_template('index.html')

    # 创建数据库表
    with app.app_context():
        db.create_all()
        # 初始化行程数据（首次启动时添加）
        init_itineraries()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5100)