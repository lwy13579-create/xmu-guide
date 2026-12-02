# 厦大智慧导览（xmu-guide）

基于 Flask 的厦门大学游客智慧服务系统，AI 专业导论课程小组作业。

## 功能

| 模块 | 页面 | 说明 |
| --- | --- | --- |
| 首页概览 | `/` | 景点热度、拥堵水平、天气等数据展示 |
| 景点识别 | `/recognition` | 上传图片识别景点，返回景点信息 |
| 智能问答 | `/qa` | 基于本地知识库回答开放时间、预约、门票等问题 |
| 路线推荐 | `/route` | 按时间预算、兴趣偏好、是否避堵生成游览路线 |
| 人流热力图 | `/heatmap` | 各景点分时段人流密度可视化 |

## 技术栈

- 后端：Python 3.11+ / Flask 3.1 / Flask-CORS
- 前端：Jinja2 模板 + 原生 JavaScript + 原生 CSS（含移动端适配）
- 数据处理：NumPy

## 目录结构

```
project/
├── app.py                  # 应用入口，页面路由与 API
├── config.py               # 配置与景点数据
├── requirements.txt        # 依赖清单
├── Dockerfile              # 容器化部署
├── services/
│   ├── recognition.py      # 景点识别
│   ├── qa_service.py       # 智能问答
│   └── recommendation.py   # 路线推荐
├── templates/              # 页面模板
└── static/                 # 样式、脚本、图片、上传目录
```

## 本地运行

```bash
pip install -r requirements.txt
python app.py
```

浏览器打开 http://127.0.0.1:5000

## 部署

项目已提供 `Dockerfile`，使用 gunicorn 启动：

```bash
docker build -t xmu-guide .
docker run -p 80:80 xmu-guide
```

## 当前实现说明

- **景点识别**：当前版本基于上传文件名与景点关键词的规则匹配（如 `芙蓉湖.jpg` → 芙蓉湖），返回置信度。后续计划替换为基于卷积神经网络的图像分类模型。
- **智能问答**：当前为本地知识库的关键词匹配，未接入大语言模型，`get_answer_with_llm` 预留了接入接口。
- **热力图**：在配置的拥堵度基础上加入随机波动模拟，实际部署应改为读取真实客流数据。