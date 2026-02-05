import os
import json
import asyncio
import edge_tts

# ================= 1. 基础配置 =================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "chapters.json")
AUDIO_DIR = os.path.join(BASE_DIR, "assets", "audio")

if not os.path.exists(AUDIO_DIR):
    os.makedirs(AUDIO_DIR)

# 选角：云扬(正文) + 云希(导读/互动)
VOICE_NARRATOR = "zh-CN-YunyangNeural" 
VOICE_GUIDE = "zh-CN-YunxiNeural"      

# ================= 2. 核心逻辑 =================

async def generate_file(text, filename, voice):
    filepath = os.path.join(AUDIO_DIR, filename)
    # 强制覆盖模式：为了修复之前的错误音频，我们将覆盖已存在的文件
    # 如果想跳过已存在的，取消下面两行的注释
    # if os.path.exists(filepath):
    #     print(f"⏩ [跳过] 已存在: {filename}")
    #     return

    print(f"🎙️ [录制中] {filename} ...")
    rate = "-10%" if voice == VOICE_NARRATOR else "+0%"
    try:
        communicate = edge_tts.Communicate(text, voice, rate=rate)
        await communicate.save(filepath)
        print(f"✅ [完成] {filename}")
    except Exception as e:
        print(f"❌ [失败] {filename}: {e}")

async def process_chapter(chapter):
    cid = str(chapter['id']).zfill(2) 
    
    # 1. 导读
    await generate_file(chapter['intro_text'], f"{cid}_intro.mp3", VOICE_GUIDE)
    
    # 2. 正文
    await generate_file(chapter['main_text'], f"{cid}_narrator.mp3", VOICE_NARRATOR)
    
    # 3. 互动 (关键修复：拼接问题和答案)
    # 加上 "问" 和 "解读者曰"，增加听觉的辨识度
    full_interaction = f"问：{chapter['interaction']['question_text']}。解读者曰：{chapter['interaction']['insight_text']}"
    await generate_file(full_interaction, f"{cid}_interaction.mp3", VOICE_GUIDE)

async def main():
    print(f"🏭 v1.1 音频修复工厂启动 | 读取数据源: {DATA_FILE}")
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        chapters = json.load(f)
    
    print(f"📊 准备全量修复 {len(chapters)} 个章节的音频...\n")

    for chapter in chapters:
        print(f"--- 修复第 {chapter['id']} 回 ---")
        await process_chapter(chapter)
        # 稍微暂停，避免请求过快
        await asyncio.sleep(0.5)

    print("\n🎉 所有音频已重录完毕！(含完整问答)")

if __name__ == "__main__":
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())