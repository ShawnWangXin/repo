# @Author: xin
# @Date: 2026-01-31
#pyinstaller --onefile 港股最终控制人bot.py

# 2657.HK
# 2671.HK
# 3317.HK
# 6600.HK
# 6651.HK
# 2635.HK
# pip install pyautogui pyinstaller -i https://mirrors.tuna.tsinghua.edu.cn/pypi/web/simple

import pyautogui
import pyperclip
import time
# from plyer import notification

import random
import json


# 获取屏幕尺寸
screen_width, screen_height = pyautogui.size()
print(f"屏幕分辨率: {screen_width}x{screen_height}")

# 弹出输入对话框
user_input = pyautogui.prompt(
    text='请输入搜索关键词：',      # 提示文本
    title='输入框'                # 窗口标题
)

if user_input is not None:        # 用户点击了 OK
    print(f"输入内容: {user_input}")
else:                             # 用户点击了 Cancel
    print("用户取消了输入")

user_input = [i for i in user_input.split("\n") if i!=""]
record_dict = {}

# st = time.time()
# while True:
#     try:
#         ifind_app = pyautogui.locateOnScreen('ifind_icon.png', confidence=0.8)
#     except Exception as e:
#         ifind_app = None
#         pass
#     if ifind_app:
#         print("找到 ifind 应用图标，准备操作...")
#         break
#     elif time.time() - st > 60:
#         print("未找到 ifind 应用图标，退出程序。")
#         exit()

# pyautogui.getActiveWindow().minimize()  # 最小化当前python窗口
find_flag = False
for title in pyautogui.getAllTitles(): # 找到ifind窗孔并激活
    if "iFinD" in title:
        # print(title)
        pyautogui.getWindowsWithTitle(title)[0].activate()
        pyautogui.getWindowsWithTitle(title)[0].maximize()
        pyautogui.getWindowsWithTitle(title)[0].show()
        pyautogui.sleep(1)
        find_flag = True
        break
if not find_flag:
    print("未找到 ifind 窗口，退出程序。")
    exit()

for i, keyword in enumerate(user_input):
    try:
        # 输入文字（间隔0.1秒）
        pyautogui.write(keyword, interval=0.5)
        # 单键操作
        # pyautogui.press('enter')  # 按回车键
        pyautogui.keyDown('enter')
        time.sleep(0.5)  # 按住 50ms
        pyautogui.keyUp('enter')
        pyautogui.press('enter')

        # # 随机睡眠 1-3 秒
        # time.sleep(random.uniform(1, 3))
        # 随机睡眠 1-3 秒
        time.sleep(random.uniform(3, 5))

        # 移动鼠标到中心并点击
        pyautogui.moveTo(screen_width/2, screen_height*3/4, duration=0.5)  # 0.5秒移动到中心
        pyautogui.click()  # 左键单击

        # 组合键
        # pyautogui.hotkey('ctrl', 'a')  # 全选
        # 或者模拟人工长按
        pyautogui.keyDown('ctrl')
        pyautogui.keyDown('a')
        time.sleep(0.05)  # 按住 50ms
        pyautogui.keyUp('a')
        pyautogui.keyUp('ctrl')

        # pyautogui.hotkey('ctrl', 'c')  # 复制
        pyautogui.keyDown('ctrl')
        pyautogui.keyDown('c')
        time.sleep(0.05)  # 按住 50ms
        pyautogui.keyUp('c')
        pyautogui.keyUp('ctrl')

        # 获取剪贴板内容
        text = pyperclip.paste()
        # print(text)

        record_dict[keyword] = text
    except Exception as e:
        print(f"处理关键词 {keyword} 时出错: {e}")
        # 快速写入（最短代码）
        json.dump(record_dict, open(f'{user_input[0]}.txt', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        # open(f'{user_input[0]}.csv','w',encoding='utf-8-sig').write('\n'.join([f'{k},{v}' for k,v in record_dict.items()]))
        break

    # # if i % 5 == 0:
    # notification.notify(
    #     title='自动化进度',
    #     message=f'已完成 {i}/{len(user_input)} 个港股',
    #     # timeout=2
    # )

# json.dump(record_dict, open(f'{user_input[0]}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
json.dump(record_dict, open(f'{user_input[0]}.txt', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)