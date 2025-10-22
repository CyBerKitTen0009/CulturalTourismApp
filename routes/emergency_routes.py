'''
Date: 2025-10-17 17:37:22
LastEditors: CyBerKitTen0009 jyzjyzjyz1121@outlook.com
LastEditTime: 2025-10-17 17:37:30
FilePath: /App0.1.1/routes/emergency_routes.py
'''
from flask import Blueprint, request, jsonify
from models import db, EmergencyRecord, User

emergency_bp = Blueprint('emergency', __name__)

@emergency_bp.route('/api/emergency', methods=['POST'])
def create_emergency():
    data = request.get_json()
    # 验证必填字段
    required_fields = ['userId', 'latitude', 'longitude']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'缺少字段：{field}'}), 400
    
    # 验证用户是否存在
    user = User.query.get(data['userId'])
    if not user:
        return jsonify({'error': '用户不存在'}), 404
    
    # 创建求助记录
    new_record = EmergencyRecord(
        user_id=data['userId'],
        latitude=data['latitude'],
        longitude=data['longitude']
    )
    
    db.session.add(new_record)
    db.session.commit()
    
    # 返回紧急联系人信息（供前端展示）
    return jsonify({
        'message': '求助信息已记录',
        'emergency_contact': user.emergency_contact,
        'emergency_phone': user.emergency_phone
    }), 201