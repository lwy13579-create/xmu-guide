# -*- coding: utf-8 -*-
"""
配置文件
"""
import os


class Config:
    """应用配置"""

    # Flask配置
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'xmu-smart-guide-2025'

    # 文件上传配置
    UPLOAD_FOLDER = 'static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

    # 景点数据
    SPOTS_DATA = {
        '芙蓉湖': {
            'type': '自然景观',
            'congestion': 0.3,
            'description': '芙蓉湖是厦门大学的标志性景观之一,湖水清澈,环境优美。湖中有黑天鹅优雅游弋,湖畔绿树成荫,是师生休闲散步的好去处。春天湖边凤凰花盛开,秋天落叶飘零,四季景色各异,美不胜收。',
            'tags': ['自然风光', '休闲', '拍照圣地', '黑天鹅'],
            'visit_duration': 30,  # 建议游览时长(分钟)
            'best_time': '早晨或傍晚',
            'location': {'lat': 24.4408, 'lng': 118.0986}
        },
        '颂恩楼': {
            'type': '历史建筑',
            'congestion': 0.5,
            'description': '颂恩楼建于1921年,是厦门大学最具代表性的嘉庚建筑之一。楼体采用中西合璧的建筑风格,红瓦飞檐,白墙绿窗,体现了陈嘉庚先生"穿西装戴斗笠"的建筑理念。楼前宽阔的阶梯是拍照留念的热门地点。',
            'tags': ['历史建筑', '嘉庚风格', '文化地标', '必打卡'],
            'visit_duration': 20,
            'best_time': '全天',
            'location': {'lat': 24.4398, 'lng': 118.0976}
        },
        '芙蓉隧道': {
            'type': '文化景观',
            'congestion': 0.7,
            'description': '芙蓉隧道被誉为"中国最文艺的隧道",全长1455米,两侧墙壁上绘满了学生们创作的涂鸦作品。这些色彩斑斓的画作表达了青春、梦想、爱情等主题,充满了创意和想象力。漫步其中,仿佛置身于一座艺术长廊。',
            'tags': ['涂鸦艺术', '文艺', '青春', '网红打卡'],
            'visit_duration': 40,
            'best_time': '上午或下午',
            'location': {'lat': 24.4388, 'lng': 118.0966}
        },
        '上弦场': {
            'type': '运动场所',
            'congestion': 0.4,
            'description': '上弦场是厦门大学的主要运动场地,拥有标准的田径跑道和足球场。场地设施完善,环境开阔,是学生们进行体育锻炼和举办运动会的主要场所。清晨和傍晚时分,常有师生在此跑步健身。',
            'tags': ['运动', '健身', '开阔', '活力'],
            'visit_duration': 15,
            'best_time': '早晨或傍晚',
            'location': {'lat': 24.4418, 'lng': 118.0996}
        },
        '建南大礼堂': {
            'type': '历史建筑',
            'congestion': 0.6,
            'description': '建南大礼堂是厦门大学举办重要活动和典礼的场所,建筑气势恢宏,具有浓郁的嘉庚建筑风格特色。礼堂前的广场宽敞,是举办大型活动的理想场地。建筑融合了中国传统建筑元素和西方建筑技术,是校园建筑艺术的杰作。',
            'tags': ['标志建筑', '嘉庚风格', '庄重', '历史底蕴'],
            'visit_duration': 25,
            'best_time': '全天',
            'location': {'lat': 24.4378, 'lng': 118.0956}
        }
    }

    # API配置(如果需要接入AI服务)
    DEEPSEEK_API_KEY = os.environ.get('DEEPSEEK_API_KEY') or ''
    DEEPSEEK_API_URL = 'https://api.deepseek.com/v1/chat/completions'

    # 数据库配置(可选)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
                              'sqlite:///xmu_guide.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False