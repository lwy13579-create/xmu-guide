# -*- coding: utf-8 -*-
"""
Author: PythonGt
Time: 2025/11/30 9:32
File: app.py
Software: PyCharm
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from config import Config
from services.recognition import RecognitionService
from services.qa_service import QAService
from services.recommendation import RecommendationService
import json
from datetime import datetime
import re

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# 确保上传目录存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# 初始化服务
recognition_service = RecognitionService()
qa_service = QAService()
recommendation_service = RecommendationService()


def allowed_file(filename):
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def safe_filename(filename):
    """
    安全处理文件名,保留中文字符

    Args:
        filename: 原始文件名

    Returns:
        str: 安全的文件名
    """
    # 分离文件名和扩展名
    name, ext = os.path.splitext(filename)

    # 移除危险字符,但保留中文、字母、数字、下划线、连字符
    # 只移除: / \ : * ? " < > |
    dangerous_chars = r'[/\\:*?"<>|]'
    safe_name = re.sub(dangerous_chars, '_', name)

    # 移除首尾空格
    safe_name = safe_name.strip()

    # 如果文件名为空,使用默认名称
    if not safe_name:
        safe_name = 'unnamed'

    return safe_name + ext


# ==================== 页面路由 ====================

@app.route('/')
def index():
    """首页"""
    stats = {
        'total_visitors': 1234,
        'hot_spot': '芙蓉隧道',
        'congestion_level': '中等',
        'weather': '晴 26°C'
    }
    return render_template('index.html', stats=stats)


@app.route('/recognition')
def recognition_page():
    """拍照识别页面"""
    return render_template('recognition.html')


@app.route('/qa')
def qa_page():
    """智能问答页面"""
    return render_template('qa.html')


@app.route('/route')
def route_page():
    """路线推荐页面"""
    return render_template('route.html')


@app.route('/heatmap')
def heatmap_page():
    """热力图页面"""
    return render_template('heatmap.html')


# ==================== API接口 ====================

@app.route('/api/spots', methods=['GET'])
def get_spots():
    """获取所有景点信息"""
    return jsonify({
        'code': 200,
        'data': app.config['SPOTS_DATA']
    })


@app.route('/api/recognize', methods=['POST'])
def recognize_spot():
    """景点识别接口"""
    if 'image' not in request.files:
        return jsonify({'code': 400, 'message': '没有上传图片'}), 400

    file = request.files['image']

    if file.filename == '':
        return jsonify({'code': 400, 'message': '文件名为空'}), 400

    if file and allowed_file(file.filename):
        # 获取原始文件名
        original_filename = file.filename
        print(f"[上传] 原始文件名: {original_filename}")

        # 使用自定义的安全文件名函数,保留中文
        filename = safe_filename(original_filename)
        print(f"[上传] 安全文件名: {filename}")

        # 添加时间戳避免重名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename_with_timestamp = f"{timestamp}_{filename}"
        print(f"[上传] 最终文件名: {filename_with_timestamp}")

        # 保存文件
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename_with_timestamp)
        file.save(filepath)

        print(f"[上传] 保存路径: {filepath}")

        # 识别景点
        result = recognition_service.recognize(filepath)

        return jsonify({
            'code': 200,
            'data': {
                'spot_name': result['spot_name'],
                'confidence': result['confidence'],
                'info': app.config['SPOTS_DATA'].get(result['spot_name'], {}),
                'image_url': f'/static/uploads/{filename_with_timestamp}'
            }
        })

    return jsonify({'code': 400, 'message': '不支持的文件格式'}), 400


@app.route('/api/qa', methods=['POST'])
def answer_question():
    """智能问答接口"""
    data = request.get_json()
    question = data.get('question', '')

    if not question:
        return jsonify({'code': 400, 'message': '问题不能为空'}), 400

    answer = qa_service.get_answer(question)

    return jsonify({
        'code': 200,
        'data': {
            'question': question,
            'answer': answer
        }
    })


@app.route('/api/recommend', methods=['POST'])
def recommend_route():
    """路线推荐接口"""
    data = request.get_json()
    time_budget = data.get('time_budget', 2)  # 小时
    interests = data.get('interests', [])
    avoid_crowded = data.get('avoid_crowded', True)

    route = recommendation_service.generate_route(
        time_budget=time_budget,
        interests=interests,
        avoid_crowded=avoid_crowded
    )

    return jsonify({
        'code': 200,
        'data': route
    })


@app.route('/api/heatmap', methods=['GET'])
def get_heatmap():
    """获取热力图数据"""
    import numpy as np

    spots = list(app.config['SPOTS_DATA'].keys())
    times = ["09:00", "12:00", "15:00", "18:00"]

    # 模拟数据(实际应该从数据库读取)
    data = []
    for time in times:
        for spot in spots:
            congestion = app.config['SPOTS_DATA'][spot]['congestion']
            # 添加一些随机波动
            value = congestion + np.random.uniform(-0.1, 0.1)
            value = max(0, min(1, value))  # 限制在0-1之间

            data.append({
                'time': time,
                'spot': spot,
                'value': round(value * 100, 1)
            })

    return jsonify({
        'code': 200,
        'data': data
    })


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """获取统计信息"""
    return jsonify({
        'code': 200,
        'data': {
            'total_visitors': 1234,
            'spots_count': len(app.config['SPOTS_DATA']),
            'most_popular': '芙蓉隧道',
            'avg_congestion': 0.44
        }
    })


# ==================== 错误处理 ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'code': 404, 'message': '页面不存在'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'code': 500, 'message': '服务器内部错误'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)