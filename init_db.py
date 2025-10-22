'''
Date: 2025-10-17 22:18:07
LastEditors: CyBerKitTen0009 jyzjyzjyz1121@outlook.com
LastEditTime: 2025-10-17 22:21:47
FilePath: /App0.1.1/init_db.py
'''
# app.py（或其他核心文件）
from flask import Flask
from models import db, Itinerary
import os

app = Flask(__name__)
# 配置数据库路径（确保与你的配置一致）
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///miao_tourism.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# 初始化行程数据的函数
def init_itineraries():
    # 确保在应用上下文内执行数据库操作
    with app.app_context():
        # 检查数据库表是否存在，不存在则创建
        db.create_all()
        
        # 定义所有旅游模式的行程数据（与前端mode值完全一致）
        itineraries_data = [
            {
                "mode": "校旅模式",
                "days": 3,
                "price_tips": "学生优惠价：300元/人（含门票、研学课程）",
                "schedule": "第一天：苗族博物馆参观（含研学任务单）;第二天：苗绣非遗体验课;第三天：苗族银饰制作工坊实践"
            },
            {
                "mode": "家旅模式",
                "days": 2,
                "price_tips": "亲子套票：500元（2大1小，含亲子任务材料）",
                "schedule": "第一天：苗族村寨家访（身份互换任务：孩子当导游）;第二天：亲子摄影大赛（拍摄苗族风光，获奖赠纪念品）"
            },
            {
                "mode": "文博考古模式",
                "days": 4,
                "price_tips": "文化深度游：800元/人（含VR设备、学者讲解）",
                "schedule": "第一天：苗族古遗址VR重现体验;第二天：文化学者带队解读苗族图腾;第三天：苗族古籍修复观摩;第四天：考古模拟挖掘活动"
            },
            {
                "mode": "康养模式",
                "days": 5,
                "price_tips": "康养套餐：1200元/人（含苗药理疗、营养餐）",
                "schedule": "第一天：苗药泡脚放松;第二天：山间步道慢走（康养指导）;第三天：苗族古法按摩体验;第四天：药膳食谱学习;第五天：太极养生课"
            },
            {
                "mode": "特种兵模式",
                "days": 3,
                "price_tips": "平价穷游：200元/人（含青旅住宿、AA拼车）",
                "schedule": "第一天：徒步苗族梯田（自带干粮）;第二天：村寨夜市美食打卡（人均20元）;第三天：拼车游览小众景点（车费AA）"
            },
            {
                "mode": "乡村休闲模式",
                "days": 2,
                "price_tips": "休闲体验：400元/人（含农家住宿、特色餐）",
                "schedule": "第一天：农家采摘（蔬菜、水果）;第二天：苗族农家菜制作（跟着村民学做酸汤鱼）"
            }
        ]
        
        # 循环添加数据（已存在的模式不重复添加）
        for data in itineraries_data:
            # 检查该模式是否已存在
            existing = Itinerary.query.filter_by(mode=data["mode"]).first()
            if not existing:
                # 创建新行程记录
                new_itinerary = Itinerary(
                    mode=data["mode"],
                    days=data["days"],
                    price_tips=data["price_tips"],
                    schedule=data["schedule"]
                )
                db.session.add(new_itinerary)
        # 提交事务
        db.session.commit()
        print("行程数据初始化完成！")


# 应用启动时执行初始化
if __name__ == '__main__':
    init_itineraries()  # 启动前初始化数据
    app.run(debug=True, port=5100)  # 启动服务