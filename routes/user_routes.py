'''
Date: 2025-10-17 17:35:26
LastEditors: CyBerKitTen0009 jyzjyzjyz1121@outlook.com
LastEditTime: 2025-10-17 17:36:03
FilePath: /App0.1.1/routes/user_routes.py
'''
from flask import Blueprint, request, jsonify
from models import db, User

user_bp = Blueprint('user', __name__)

@user_bp.route('/api/user', methods=['POST'])
def create_user():
    data = request.get_json()
    # 验证必填字段
    required_fields = ['userName', 'userType', 'phone', 'emergencyContact', 'emergencyPhone']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'缺少字段：{field}'}), 400
    
    # 处理偏好（列表转字符串存储）
    preferences = ','.join(data.get('preferences', []))
    
    # 创建用户
    new_user = User(
        user_name=data['userName'],
        user_type=data['userType'],
        phone=data['phone'],
        emergency_contact=data['emergencyContact'],
        emergency_phone=data['emergencyPhone'],
        preferences=preferences
    )
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({
        'message': '用户创建成功',
        'user_id': new_user.id
    }), 201