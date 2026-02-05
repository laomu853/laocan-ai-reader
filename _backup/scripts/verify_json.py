import json
import os

# 定位文件
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(BASE_DIR, "data", "chapters.json")

print(f"🔍 正在诊断文件: {JSON_PATH}")

try:
    # 尝试以 UTF-8 读取
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # 尝试解析 JSON
    data = json.loads(content)
    
    print("\n✅ [诊断结果]：数据文件非常健康！")
    print(f"📚 成功读取章节数：{len(data)} 回")
    print("如果浏览器还是显示加载中，请尝试 Ctrl+F5 强制刷新清除缓存。")

except UnicodeDecodeError:
    print("\n❌ [严重错误]：文件编码格式不对！")
    print("原因：您可能使用了 ANSI 编码保存。")
    print("修复：请用 Notepad 打开 -> 另存为 -> 底部编码选择 'UTF-8' -> 覆盖保存。")

except json.JSONDecodeError as e:
    print("\n❌ [语法错误]：JSON 格式破损！")
    print(f"错误位置：第 {e.lineno} 行，第 {e.colno} 列")
    print(f"错误详情：{e.msg}")
    print("建议：检查该行附近是否多了逗号，或少了引号/括号。")

except Exception as e:
    print(f"\n❌ [未知错误]：{str(e)}")