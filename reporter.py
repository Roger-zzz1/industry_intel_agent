
import os
from datetime import datetime

def generate_report(insights, raw_data, output_dir="reports"):
    os.makedirs(output_dir, exist_ok=True)
    filename = os.path.join(output_dir, f"report_{datetime.now().strftime('%Y%m%d')}.md")

    with open(filename, "w", encoding="utf-8") as f:
        f.write("# 行业竞品分析报告\n\n")
        f.write("## 核心洞察\n")
        for i in insights:
            f.write(f"- {i}\n")

        f.write("\n## 原始数据\n")
        for d in raw_data:
            f.write(f"- {d['title']}\n")

    return filename
