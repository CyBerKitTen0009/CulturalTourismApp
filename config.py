'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2025-10-17 16:55:03
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2025-10-17 16:55:18
FilePath: /App0.1.1/config.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import os

class Config:
    # 数据库配置（SQLite 用于演示，生产环境可替换为 MySQL）
    SQLALCHEMY_DATABASE_URI = 'sqlite:///miao_tourism.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_AS_ASCII = False  # 支持中文
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-miao-tourism'