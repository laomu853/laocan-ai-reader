import os
import asyncio
import edge_tts

# ================= 架构配置 =================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO_DIR = os.path.join(BASE_DIR, "assets", "audio")

if not os.path.exists(AUDIO_DIR):
    os.makedirs(AUDIO_DIR)
    print(f"📂 已自动创建音频目录: {AUDIO_DIR}")

# 选角
VOICE_NARRATOR = "zh-CN-YunyangNeural"
VOICE_GUIDE = "zh-CN-YunxiNeural"

# 剧本
SCRIPTS = [
    {
        "filename": "01_narrator.mp3",
        "voice": VOICE_NARRATOR,
        "text": """
        第一回：土不制水历年成患，风能鼓浪到处可危。
        话说山东登州府东门外有一座大山，名叫蓬莱山。山上有个阁子，名叫蓬莱阁。
        这阁造得画栋飞云，珠帘卷雨，十分壮丽。
        西面看城中人户，烟雨万家；东面看海上波涛，峥嵘千里。
        """
    },
    {
        "filename": "01_intro.mp3",
        "voice": VOICE_GUIDE,
        "text": """
        【导读】开篇叙老残之来历，本士族之后，落拓江湖，以医术行走四方。
        表面写景，实则引出一位冷眼观世、心怀苍生之士。
        """
    },
    {
        "filename": "01_interaction.mp3",
        "voice": VOICE_GUIDE,
        "text": """
        正以其“不在局中而见局中”。
        只有无所系属，所见方真。试问阁下，现代人深陷局中，是否还能看得清这“世道”？
        """
    }
]

# ================= 生产流水线 =================

async def generate_one(item):
    filename = item["filename"]
    text = item["text"]
    voice = item["voice"]
    output_path = os.path.join(AUDIO_DIR, filename)
    
    print(f"🎙️ [正在排队] 准备录制: {filename} ...")
    
    # 朗读者语速稍慢
    rate = "-10%" if voice == VOICE_NARRATOR else "+0%"
    
    try:
        communicate = edge_tts.Communicate(text, voice, rate=rate)
        await communicate.save(output_path)
        print(f"✅ [录制成功] 已保存: {filename}")
    except Exception as e:
        print(f"❌ [录制失败] {filename}: {str(e)}")

async def main():
    print(f"🏭 启动语音生产工厂 (稳定模式)... 目标: {AUDIO_DIR}\n")
    
    # 核心修改：改为 for 循环逐个执行 (Sequential Execution)
    # 不再使用 asyncio.gather 并发
    for item in SCRIPTS:
        await generate_one(item)
        # 稍微暂停 1 秒，防止被微软服务器判定为攻击
        await asyncio.sleep(1) 
        
    print("\n🎉 生产流程结束！请检查文件夹。")

if __name__ == "__main__":
    # Windows 专用：解决事件循环关闭报错问题
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
    asyncio.run(main())