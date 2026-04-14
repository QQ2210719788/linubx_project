#!/bin/bash
cd "/home/shihuainiao/==project-dir==/scripts"

# 检查容器是否已经在运行
if docker ps | grep -q myproject; then
    echo "✅ 容器正在运行"
    python3 monitor.py
else
    echo "❌ 容器未运行，正在启动..."
    docker start myproject 2>/dev/null || docker run -d -p 8888:80 --name myproject -v /home/shihuainiao/==project-dir==/logs:/var/log/nginx one-myproject:v1
    sleep 3
    if curl -s http://localhost:8888 | grep -q "服务器运行中"; then
        echo "✅ 启动成功"
        python3 monitor.py
    else
        echo "❌ 启动失败"
        exit 1
    fi
fi
