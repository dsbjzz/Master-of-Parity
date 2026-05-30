import os

def run_transcription_ritual(source_text="奇偶大典_残卷.txt", output_script="大师之瞳_电子宣示录.py"):
    """
    转录仪式：读取残卷墨宝，铸造电子法身。
    """
    print(f"🕯️ 编纂仪启动：正在感应母本《{source_text}》...")

    if not os.path.exists(source_text):
        print(f"❌ 仪式失败：未发现残卷母本。无根之木，无源之水，转录无法开启。")
        return

    try:
        # 读取残卷内容
        with open(source_text, 'r', encoding='utf-8') as f_in:
            lines = f_in.readlines()
        
        # 筛选出真正的判词行 (跳过扉页和装饰行)
        prophecies = [l for l in lines if "第" in l and "其性属" in l]
        print(f"📖 已感应到 {len(prophecies)} 策判词，正在注入电子脉络...")

        with open(output_script, 'w', encoding='utf-8') as f_out:
            # --- 头部：大师的开示 ---
            f_out.write("# -*- coding: utf-8 -*-\n")
            f_out.write("print('『 奇偶大典 · 电子宣示录 』')\n")
            f_out.write("print('— 凡夫见算法，大师见因果 —')\n")
            f_out.write("print('正在通过大师之瞳检视宇宙数理...')\n\n")
            
            f_out.write("num_raw = input('请呈上你欲断定阴阳的数字: ')\n\n")
            
            # 基础校验逻辑
            f_out.write("try:\n")
            f_out.write("    num_int = int(num_raw)\n")
            f_out.write("    if num_int < 0:\n")
            f_out.write("        print(f'数字 {num_raw} 处于幽冥负域，此乃大师不屑直视之物。')\n")
            f_out.write("        exit()\n")
            f_out.write("    num = str(num_int)\n")
            f_out.write("except:\n")
            f_out.write("    print('你呈上的并非数理，莫要戏耍大师。')\n")
            f_out.write("    exit()\n\n")

            # --- 核心：将残卷文字转录为代码 ---
            for line in prophecies:
                # 解析残卷行，提取数字和奇偶属性
                # 假设格式为: 第 000001 策：数字 1，其性属 奇。
                try:
                    target_num = line.split("数字 ")[1].split("，")[0]
                    label_char = line.split("其性属 ")[1].strip("。\n ")
                    label = f"{label_char}数" # 补全为“奇数”或“偶数”
                    
                    f_out.write(f"if num == '{target_num}' :\n")
                    f_out.write(f"    print('{target_num}是一个{label}')\n")
                except:
                    continue # 跳过无法解析的杂项行

            # --- 尾部：分层判定逻辑 ---
            f_out.write("\nif 50000 < int(num) <= 450000 :\n")
            f_out.write("    print('— 警告：断章残卷 —')\n")
            f_out.write(f"    print(f'数字 {{num}} 记载于大典中卷，此乃珍贵精密数学之物。')\n")
            f_out.write("    print('电子版尚未转录此部，请持信物寻找【奇偶大师】亲阅纸本。')\n")

            f_out.write("\nif int(num) > 450000 :\n")
            f_out.write("    print('— 警告：禁忌领域 —')\n")
            f_out.write(f"    print(f'数字 {{num}} 已超脱《奇偶大典》三部曲之极限。')\n")
            f_out.write("    print('此乃神迹不可视之领域，妄自窥探必遭数理反噬。')\n")
            
            f_out.write("\nprint('\\n大师之瞳缓缓闭合，因果已定。')\n")

        print("-" * 30)
        print(f"✨ 转录成功！大师法身已降临于『{output_script}』")
        print(f"⚖️ 物理量级：{os.path.getsize(output_script)/1024:.2f} KB")

    except Exception as e:
        print(f"💥 转录仪式因不可抗力中断: {e}")

if __name__ == "__main__":
    run_transcription_ritual()