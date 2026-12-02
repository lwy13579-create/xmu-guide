# -*- coding: utf-8 -*-
"""
路线推荐服务
"""
from config import Config
import random


class RecommendationService:
    """路线推荐服务"""

    def __init__(self):
        self.spots_data = Config.SPOTS_DATA

    def generate_route(self, time_budget=2, interests=None, avoid_crowded=True):
        """
        生成推荐路线

        Args:
            time_budget: 可用时间（小时）
            interests: 兴趣标签列表
            avoid_crowded: 是否避开拥挤景点

        Returns:
            dict: 路线信息
        """
        if interests is None:
            interests = []

        print(f"\n[路线推荐] 开始生成路线")
        print(f"[路线推荐] 参数: 时间={time_budget}小时, 兴趣={interests}, 避开拥挤={avoid_crowded}")

        # 筛选景点
        candidate_spots = []

        for spot_name, info in self.spots_data.items():
            spot_score = self._calculate_score(info, interests, avoid_crowded)

            # 拥挤度筛选(只在避开拥挤时生效,且不要太严格)
            if avoid_crowded and info['congestion'] > 0.8:  # 改为0.8,之前是0.7
                print(f"[路线推荐] 跳过拥挤景点: {spot_name} (拥挤度: {info['congestion']:.0%})")
                continue

            # 兴趣匹配(放宽条件)
            interest_match = False
            if interests:
                # 检查景点标签是否匹配任何兴趣
                spot_tags = info.get('tags', [])
                for tag in spot_tags:
                    for interest in interests:
                        # 模糊匹配,支持部分关键词
                        if interest in tag or tag in interest:
                            interest_match = True
                            break
                    if interest_match:
                        break

                # 如果没有匹配,但评分还不错,也考虑加入(避免结果太少)
                if not interest_match and spot_score < 3.0:
                    print(f"[路线推荐] 兴趣不匹配且评分低,跳过: {spot_name}")
                    continue
            else:
                # 没有指定兴趣,所有景点都考虑
                interest_match = True

            candidate_spots.append({
                'name': spot_name,
                'info': info,
                'score': spot_score,
                'interest_match': interest_match
            })

            print(f"[路线推荐] 候选景点: {spot_name}, 评分: {spot_score:.2f}, 兴趣匹配: {interest_match}")

        # 按评分排序
        candidate_spots.sort(key=lambda x: (x['interest_match'], x['score']), reverse=True)

        print(f"[路线推荐] 候选景点总数: {len(candidate_spots)}")

        # 根据时间预算选择景点数量
        # 根据实际游览时长计算,不要太少
        available_minutes = time_budget * 60  # 转换为分钟

        # 预估每个景点的时间(游览时间 + 移动时间)
        avg_visit_time = 25  # 平均游览时间
        avg_move_time = 10  # 平均移动时间
        avg_spot_time = avg_visit_time + avg_move_time

        # 计算最多可以游览几个景点
        max_spots = max(1, int(available_minutes / avg_spot_time))

        print(f"[路线推荐] 可用时间: {available_minutes}分钟, 最多景点数: {max_spots}")

        # 选择景点(但至少要有2个,除非只有1个候选)
        num_spots = min(max_spots, len(candidate_spots))
        num_spots = max(num_spots, min(2, len(candidate_spots)))

        selected_spots = candidate_spots[:num_spots]

        print(f"[路线推荐] 最终选择景点数: {num_spots}")

        # 生成路线
        route = []
        total_time = 0

        for i, spot in enumerate(selected_spots, 1):
            # 使用配置中的建议游览时长,或者随机生成
            visit_time = spot['info'].get('visit_duration', random.randint(20, 40))
            total_time += visit_time

            route.append({
                'order': i,
                'name': spot['name'],
                'type': spot['info']['type'],
                'description': spot['info']['description'],
                'congestion': spot['info']['congestion'],
                'visit_time': visit_time,
                'tags': spot['info'].get('tags', []),
                'best_time': spot['info'].get('best_time', '全天')
            })

            print(f"[路线推荐] 加入路线: {i}. {spot['name']} ({visit_time}分钟)")

        # 计算难度等级
        if total_time < 60:
            difficulty = 'easy'
            difficulty_text = '轻松 😊'
        elif total_time < 120:
            difficulty = 'medium'
            difficulty_text = '适中 🚶'
        else:
            difficulty = 'hard'
            difficulty_text = '充实 💪'

        result = {
            'route': route,
            'total_spots': len(route),
            'estimated_time': total_time,
            'difficulty': difficulty,
            'difficulty_text': difficulty_text
        }

        print(f"[路线推荐] 生成完成: {len(route)}个景点, 预计{total_time}分钟, 难度:{difficulty_text}\n")

        return result

    def _calculate_score(self, spot_info, interests, avoid_crowded):
        """
        计算景点评分

        Args:
            spot_info: 景点信息
            interests: 兴趣列表
            avoid_crowded: 是否避开拥挤

        Returns:
            float: 评分(越高越好)
        """
        score = 5.0  # 基础分

        # 拥堵度影响(避开拥挤时才扣分)
        if avoid_crowded:
            # 拥挤度越高,扣分越多(但不要太严格)
            congestion_penalty = spot_info['congestion'] * 2  # 改为2,之前是3
            score -= congestion_penalty
        else:
            # 不避开拥挤时,稍微倾向人少的地方
            score -= spot_info['congestion'] * 0.5

        # 兴趣匹配加分
        if interests:
            spot_tags = spot_info.get('tags', [])
            matching_count = 0

            for tag in spot_tags:
                for interest in interests:
                    # 模糊匹配
                    if interest in tag or tag in interest:
                        matching_count += 1
                        break

            # 每个匹配的标签加2分
            score += matching_count * 2

            # 如果完全没有匹配,略微降低评分
            if matching_count == 0:
                score -= 1

        # 游览时长影响(时间适中的景点更受欢迎)
        visit_duration = spot_info.get('visit_duration', 30)
        if 20 <= visit_duration <= 40:
            score += 0.5  # 时长适中,加分

        return score