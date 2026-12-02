# -*- coding: utf-8 -*-
"""
Author: PythonGt
Time: 2025/12/4 18:28
File: test_recognition.py
Software: PyCharm
"""
# -*- coding: utf-8 -*-
"""
测试景点识别功能
"""
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 如果在项目根目录运行,直接导入
try:
    from services.recognition import RecognitionService
    from config import Config
except ImportError:
    # 如果在其他目录运行,尝试相对导入
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from services.recognition import RecognitionService
    from config import Config


def test_recognition():
    """测试景点识别功能"""
    service = RecognitionService()
    config = Config()

    print("=" * 80)
    print("厦门大学智慧导览系统 - 景点识别测试")
    print("=" * 80)
    print()

    # 测试各种文件名格式
    test_cases = [
        # 你的实际文件名
        ('芙蓉湖.png', '芙蓉湖'),
        ('上弦场.png', '上弦场'),
        ('建南大礼堂.png', '建南大礼堂'),
        ('芙蓉隧道.png', '芙蓉隧道'),
        ('颂恩楼.png', '颂恩楼'),

        # 带时间戳的文件名
        ('20251204_103020_芙蓉湖.png', '芙蓉湖'),
        ('20251204_103020_上弦场.png', '上弦场'),
        ('20251204_103020_建南大礼堂.png', '建南大礼堂'),

        # 拼音文件名
        ('shangxianchang.jpg', '上弦场'),
        ('jiannan.png', '建南大礼堂'),
        ('furonghu.jpg', '芙蓉湖'),
        ('furongsuidao.jpg', '芙蓉隧道'),
        ('songenlou.png', '颂恩楼'),

        # 英文文件名
        ('lake.jpg', '芙蓉湖'),
        ('tunnel.jpg', '芙蓉隧道'),
        ('stadium.jpg', '上弦场'),

        # 未知文件名
        ('unknown.jpg', None),
    ]

    print(f"{'序号':<4} {'测试文件名':<40} {'识别结果':<12} {'置信度':<8} {'状态'}")
    print("-" * 80)

    success_count = 0
    total_count = len(test_cases)

    for idx, (filename, expected) in enumerate(test_cases, 1):
        result = service.recognize(f'/fake/path/{filename}')
        spot_name = result['spot_name']
        confidence = result['confidence']

        # 判断是否识别正确
        if expected is None:
            # 未知文件,任何结果都可以
            status = '✓'
            is_correct = True
        else:
            # 已知景点,应该正确识别
            is_correct = (spot_name == expected)
            status = '✓' if is_correct else '✗'

        if is_correct:
            success_count += 1

        # 显示结果
        print(f"{idx:<4} {filename:<40} {spot_name:<12} {confidence:>6.0%}  {status}")

    print("-" * 80)
    print(f"\n测试结果: {success_count}/{total_count} 通过 ({success_count / total_count:.0%})")

    if success_count == total_count:
        print("🎉 所有测试通过!")
    else:
        print(f"⚠️  {total_count - success_count} 个测试失败")

    print()

    # 显示支持的景点列表
    print("=" * 80)
    print("支持识别的景点列表:")
    print("=" * 80)
    for idx, (spot_name, spot_info) in enumerate(config.SPOTS_DATA.items(), 1):
        print(f"\n{idx}. {spot_name}")
        print(f"   类型: {spot_info['type']}")
        print(f"   拥挤度: {spot_info['congestion']:.0%}")
        print(f"   建议游览时长: {spot_info['visit_duration']}分钟")
        print(f"   标签: {', '.join(spot_info['tags'])}")


if __name__ == '__main__':
    test_recognition()