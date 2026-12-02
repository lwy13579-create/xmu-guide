FROM python:3.11-slim

# 工作目录
WORKDIR /app

# 先装依赖，利用镜像层缓存
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 再拷代码
COPY . .

# 云托管会通过环境变量 PORT 指定端口，默认 80
ENV PORT=80
EXPOSE 80

# 用 gunicorn 启动，避免走 app.run 的调试模式
CMD ["sh", "-c", "gunicorn -w 2 -b 0.0.0.0:${PORT} --timeout 120 app:app"]