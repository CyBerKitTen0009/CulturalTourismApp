'''
Date: 2025-10-17 17:33:58
LastEditors: CyBerKitTen0009 jyzjyzjyz1121@outlook.com
LastEditTime: 2025-10-17 22:27:39
FilePath: /App0.1.1/models.py
'''
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(50), nullable=False)
    user_type = db.Column(db.String(20), nullable=False)  # 学生、亲子、老年人、文博爱好者
    phone = db.Column(db.String(20), nullable=False)
    emergency_contact = db.Column(db.String(50), nullable=False)
    emergency_phone = db.Column(db.String(20), nullable=False)
    preferences = db.Column(db.String(200))  # 用逗号分隔的偏好列表
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Itinerary(db.Model):
    __tablename__ = 'itineraries'
    # 关键修正：添加 autoincrement=True，让数据库自动生成ID
    itinerary_id = db.Column(db.Integer, primary_key=True, autoincrement=True)  
    mode = db.Column(db.String(50), unique=True, nullable=False)  # 旅游模式
    days = db.Column(db.Integer, nullable=False)  # 天数
    price_tips = db.Column(db.String(200), nullable=False)  # 价格提示
    schedule = db.Column(db.String(1000), nullable=False)  # 日程（分号分隔）

class EmergencyRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    latitude = db.Column(db.Float, nullable=False)  # 纬度
    longitude = db.Column(db.Float, nullable=False)  # 经度
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)