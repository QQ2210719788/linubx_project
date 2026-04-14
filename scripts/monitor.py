import os
import requests
import time
from datetime import datetime
from collections import defaultdict
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
#配置文件
URL = "http://localhost:8888"
LOG_FILE = os.path.join(PROJECT_DIR, "logs", "access.log")
REPORT_FILE = os.path.join(PROJECT_DIR, "logs", "report.txt")

def website():
 #验证网站是否正常
    try:
        r = requests.get(URL, timeout=5)
        if r.status_code ==200:
            return True,r.status_code
        else:
            return False,r.status_code
    except:
        return False, None
def analyze_logs():
    if not os.path.exists(LOG_FILE):
        return{"total": 0, "status":{}, "ips":{}}
    result = {"total":0,
          "status": defaultdict(int),
          "ips":defaultdict(int)}

    with open(LOG_FILE,'r')as f:
        for line in f:
            result["total"] +=1
            part = line.split()
            if len(part) >= 9:
                status=part[8]
                ips=part[0]
                result["status"][status] +=1
                result["ips"][ips] +=1
    return result
def generate_report():
    is_ok,code = website()
    logs = analyze_logs()
    report = []
    report.append(f"{'='*50}")
    report.append(f"时间:{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"网站:{'正常' if is_ok else '异常'}(HTTP{code if code else '无响应'})")
    report.append(f"总请求数:{logs['total']}")
    report.append(f"状态码分布:{logs['status']}")
    top_ips = sorted(logs['ips'].items(),key=lambda x: x[1], reverse=True)[:3]
    report.append(f"TOP3 IP:{dict(top_ips)}")
    with open (REPORT_FILE, 'w')as f:
        f.write('\n'.join(report))
    print('\n'.join(report))
generate_report()
