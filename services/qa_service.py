# -*- coding: utf-8 -*-
"""
Author: PythonGt
Time: 2025/11/30 9:32
File: qa_service.py
Software: PyCharm
"""


class QAService:
    """智能问答服务"""

    def __init__(self):
        # 知识库
        self.knowledge_base = {
            "开放时间": "工作日需提前预约，周末及节假日8:00-18:00对外开放",
            "预约方式": "关注'厦门大学访客预约'微信公众号进行线上预约",
            "停车": "访客中心地下停车场，收费标准：10元/小时",
            "门票": "免费参观，需提前预约",
            "芙蓉湖": "位于校园中心区域，是厦大的标志性景观，湖中有黑天鹅",
            "芙蓉隧道": "连接校本部与学生公寓区，全长1455米，被称为'中国最文艺的隧道'",
            "颂恩楼": "主楼群的核心建筑，陈嘉庚先生为感念其岳父捐资而命名",
            "交通": "可乘坐公交到厦大站或乘地铁1号线到厦大站下车"
        }

        # 常见问题模板
        self.templates = {
            "位置": "您可以在校园地图上查看详细位置，也可以使用导航功能",
            "路线": "推荐您使用我们的路线推荐功能，会根据您的时间和兴趣生成个性化路线",
            "拍照": "推荐拍照地点：芙蓉湖畔、颂恩楼前、芙蓉隧道内、上弦场",
            "美食": "校园周边有很多美食店，推荐芙蓉餐厅、南普陀寺素菜馆"
        }

    def get_answer(self, question):
        """
        回答用户问题

        Args:
            question: 用户问题

        Returns:
            str: 答案
        """
        question = question.strip()

        # 1. 精确匹配知识库
        for key, value in self.knowledge_base.items():
            if key in question:
                return value

        # 2. 模糊匹配常见问题
        for key, value in self.templates.items():
            if key in question:
                return value

        # 3. 默认回答
        return "抱歉，我还不太理解您的问题。您可以咨询：开放时间、预约方式、景点介绍、交通指南等信息。"

    def get_answer_with_llm(self, question):
        """
        使用LLM回答（需要OpenAI API Key）
        """
        # import openai
        # from config import Config

        # if not Config.OPENAI_API_KEY:
        #     return self.get_answer(question)

        # openai.api_key = Config.OPENAI_API_KEY

        # system_prompt = """你是厦门大学的智能导游助手。
        # 知识库：
        # - 开放时间：工作日需预约，周末8:00-18:00开放
        # - 主要景点：芙蓉湖、芙蓉隧道、颂恩楼、建南大礼堂等
        # 请简洁、准确地回答游客问题。
        # """

        # response = openai.ChatCompletion.create(
        #     model="gpt-3.5-turbo",
        #     messages=[
        #         {"role": "system", "content": system_prompt},
        #         {"role": "user", "content": question}
        #     ],
        #     temperature=0.7,
        #     max_tokens=200
        # )

        # return response['choices'][0]['message']['content']
        pass
