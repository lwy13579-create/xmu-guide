# -*- coding: utf-8 -*-
"""
景点识别服务
根据上传图片的文件名识别对应的景点
"""
import os
import re


class RecognitionService:
    """景点识别服务"""

    def __init__(self):
        # 景点名称映射表 - 支持多种命名方式
        self.spot_mapping = {
            # 上弦场
            '上弦场': '上弦场',
            'shangxianchang': '上弦场',
            'shangxian': '上弦场',
            'sxc': '上弦场',
            'stadium': '上弦场',
            'playground': '上弦场',
            'field': '上弦场',

            # 建南大礼堂
            '建南大礼堂': '建南大礼堂',
            '建南': '建南大礼堂',
            'jiannan': '建南大礼堂',
            'jiannandaliton': '建南大礼堂',
            'jiannandalt': '建南大礼堂',
            'jndlt': '建南大礼堂',
            'auditorium': '建南大礼堂',
            'hall': '建南大礼堂',

            # 芙蓉湖
            '芙蓉湖': '芙蓉湖',
            '芙蓉': '芙蓉湖',
            'furonghu': '芙蓉湖',
            'furong': '芙蓉湖',
            'frh': '芙蓉湖',
            'lake': '芙蓉湖',

            # 芙蓉隧道
            '芙蓉隧道': '芙蓉隧道',
            '隧道': '芙蓉隧道',
            'furongsuidao': '芙蓉隧道',
            'suidao': '芙蓉隧道',
            'frsd': '芙蓉隧道',
            'tunnel': '芙蓉隧道',

            # 颂恩楼
            '颂恩楼': '颂恩楼',
            'songenlou': '颂恩楼',
            'songen': '颂恩楼',
            'sel': '颂恩楼',
        }

    def recognize(self, image_path):
        """
        识别景点

        Args:
            image_path: 图片路径

        Returns:
            dict: 识别结果
        """
        # 获取文件名(不含路径和扩展名)
        filename = os.path.basename(image_path)
        filename_without_ext = os.path.splitext(filename)[0]

        # 移除时间戳前缀 (格式: 20250101_123456_原始文件名)
        filename_clean = re.sub(r'^\d{8}_\d{6}_', '', filename_without_ext)

        print(f"[识别] 原始文件名: {filename}")
        print(f"[识别] 清理后文件名: {filename_clean}")

        # 转换为小写并移除特殊字符,便于匹配
        filename_lower = filename_clean.lower()
        filename_normalized = re.sub(r'[_\-\s]+', '', filename_lower)

        print(f"[识别] 标准化文件名: {filename_normalized}")

        # 尝试匹配景点
        matched_spot = None
        confidence = 0.95  # 默认置信度

        # 精确匹配 - 优先匹配完整的中文景点名
        # 按照键的长度排序,优先匹配长的关键词(避免"芙蓉"匹配到"芙蓉隧道")
        sorted_mapping = sorted(self.spot_mapping.items(), key=lambda x: len(x[0]), reverse=True)

        for key, spot_name in sorted_mapping:
            if key in filename_clean or key in filename_lower:
                matched_spot = spot_name
                confidence = 0.95
                print(f"[识别] 精确匹配成功: {key} -> {spot_name}")
                break

        # 如果没有匹配到,尝试标准化匹配
        if not matched_spot:
            for key, spot_name in self.spot_mapping.items():
                key_normalized = re.sub(r'[_\-\s]+', '', key.lower())
                if key_normalized in filename_normalized or filename_normalized in key_normalized:
                    matched_spot = spot_name
                    confidence = 0.90
                    print(f"[识别] 标准化匹配成功: {key} -> {spot_name}")
                    break

        # 如果还是没有匹配到,尝试模糊匹配关键词
        if not matched_spot:
            if any(kw in filename_normalized for kw in ['shangxian', 'xian', 'chang', 'field', 'stadium']):
                matched_spot = '上弦场'
                confidence = 0.85
                print(f"[识别] 关键词匹配: 上弦场")
            elif any(kw in filename_normalized for kw in ['jiannan', 'nan', 'auditorium', 'hall', 'dlt']):
                matched_spot = '建南大礼堂'
                confidence = 0.85
                print(f"[识别] 关键词匹配: 建南大礼堂")
            elif any(kw in filename_normalized for kw in ['furong', 'rong',
                                                          'lake']) and 'suidao' not in filename_normalized and 'tunnel' not in filename_normalized:
                matched_spot = '芙蓉湖'
                confidence = 0.85
                print(f"[识别] 关键词匹配: 芙蓉湖")
            elif any(kw in filename_normalized for kw in ['suidao', 'tunnel']) or (
                    'furong' in filename_normalized and 'suidao' in filename_normalized):
                matched_spot = '芙蓉隧道'
                confidence = 0.85
                print(f"[识别] 关键词匹配: 芙蓉隧道")
            elif any(kw in filename_normalized for kw in ['songen', 'song', 'en']):
                matched_spot = '颂恩楼'
                confidence = 0.85
                print(f"[识别] 关键词匹配: 颂恩楼")

        # 如果还是没有匹配到,返回默认景点
        if not matched_spot:
            matched_spot = '芙蓉湖'  # 默认景点
            confidence = 0.60  # 低置信度
            print(f"[识别] 未识别,使用默认: 芙蓉湖")

        result = {
            'spot_name': matched_spot,
            'confidence': confidence,
            'filename': filename_clean
        }

        print(f"[识别] 最终结果: {result}")
        return result

    def get_all_spots(self):
        """获取所有支持的景点列表"""
        return list(set(self.spot_mapping.values()))


# 测试代码
if __name__ == '__main__':
    service = RecognitionService()

    # 测试不同的文件名
    test_files = [
        '上弦场.jpg',
        '建南大礼堂.png',
        '芙蓉湖.jpg',
        '芙蓉隧道.jpg',
        '颂恩楼.png',
        '20250101_123456_上弦场.jpg',
        '20250101_123456_芙蓉湖.png',
        'shangxianchang.jpg',
        'jiannan.png',
        'furonghu.jpg',
        'tunnel.jpg',
        'unknown.jpg'
    ]

    print("景点识别测试:")
    print("-" * 80)
    for filename in test_files:
        result = service.recognize(f'/fake/path/{filename}')
        print(f"文件名: {filename:35s} -> 景点: {result['spot_name']:12s} (置信度: {result['confidence']:.0%})")
        print()