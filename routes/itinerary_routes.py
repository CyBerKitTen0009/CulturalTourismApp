'''
Date: 2025-10-17 17:36:47
LastEditors: CyBerKitTen0009 jyzjyzjyz1121@outlook.com
LastEditTime: 2025-10-17 17:37:07
FilePath: /App0.1.1/routes/itinerary_routes.py
'''
from flask import Blueprint, jsonify
from models import Itinerary

itinerary_bp = Blueprint('itinerary', __name__)

@itinerary_bp.route('/api/itinerary/<string:mode>', methods=['GET'])
def get_itinerary(mode):
    # 查询指定模式的行程
    itinerary = Itinerary.query.filter_by(mode=mode).first()
    if not itinerary:
        return jsonify({'error': '未找到该模式的行程'}), 404
    
    # 转换日程为列表（存储时用分号分隔）
    schedule = itinerary.schedule.split(';')
    
    return jsonify({
        'id': itinerary.itinerary_id,
        'days': itinerary.days,
        'priceTips': itinerary.price_tips,
        'schedule': schedule
    })