#!/bin/bash
#定义日志和报告路径
log="/home/shihuainiao/==project-dir==/logs/access.log"
error="/home/shihuainiao/==project-dir==/logs/error.log"
report="/home/shihuainiao/==project-dir==/logs/report.txt"
echo "正在清除资源..."
#停止容器并删除
echo "开始停止并删除容器...."
sleep 1
if docker rm -f "myproject"; then
	echo "容器已停止并删除...."
else
	echo "容器停止/删除失败...."
	exit 1
fi
#删除日志和报告
echo "开始删除日志文件和报告...."
rm -f "$log" "$error" "$report"
sleep 1
echo "清理完成！！！！"
