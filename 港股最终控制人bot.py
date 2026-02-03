# @Author: xin
# @Date: 2026-01-31
#pyinstaller --onefile 港股最终控制人bot.py

import tkinter as tk
from tkinter import ttk
import threading
import time

import pyautogui
import pyperclip

import random
import json

from PIL import Image
import io
import base64


def start_progress():
    # 获取输入框内容
    user_input = entry.get()
    
    if not user_input:
        status_label.config(text="请打开ifind需要获取的界面，输入港股代码：", foreground="black")
        return
    else:
        user_input = [i for i in user_input.split("\n") if i!=""]
    
    # 显示获取到的文本
    status_label.config(text="寻找并打开ifind窗口", foreground="black")
    
    # 在新线程中运行进度条，避免卡住GUI
    thread = threading.Thread(target=run_progress, args=(user_input,))
    thread.start()

def run_progress(user_input):
    # 重置进度条
    progress_var.set(0)
    progress_bar.config(maximum=len(user_input)-1)

    # img = "iVBORw0KGgoAAAANSUhEUgAAAL4AAAAnCAIAAAA+f2VBAAAACXBIWXMAABJ0AAASdAHeZh94AAAP7UlEQVR42u2bZ1RVVxbH82nWZDKTuJJJspKV+TIzmVmpxl6wKyq2iBU7VuzYUCRgxYYi9oa9ayKGICIiBEQExYeIoqCgiBUrwnsPkeL84Jjj4b4CGpLJh/vWXqx777n33HPP/u///u9zL2989lkd3XR7DXtDnwLddOjopkNHNx06uunQ0U03HTq66dDR7Y8LHWfnPikpF8xm86NHjzds2KJp7dlzgLv71EqtQYOW4vwWLZxiY+Py8415efmHD4fXr9+8up6hbt2mvXoNHD16oqfnDF9fv6VLVwYErGLDy2u2m9v4li07fP55Xd3Tvx90vvyyfnb2zee//EpLS9u06Sxbp0zxel61H54r761efPwpebCkpMTVdWS1PAAIzs19Yn8Md+/m+PuvaN/eWcfQ7wEdR8fOGgd0795PtgYFBVcFN8XFJV98UY/z4Z7s7Btq05gxk6rlAQyGs1UEcV5e3v79QbVrN9G9/ttCp1Ythzt37sp5v3DhogCBsIiIqKp469at2+L8mjUbnTp1Rh6/f/9Bq1Ydq+UBTCZTBbDevpO/d/+jgBWPrt+8a35WUFyiGVJs7MmmTdvqjv9ttU67dl1v3rxFcklKOtekiaPapGYf8bt0KT0x0aBaXFyCmpXq1WtmMCRzZnr6lbZtu1SXylHHkLskIOOtdy/99b2Ut98/6D1vUlzWpBNZYVmPS0pLK6InTnf871FhffNNI8uD58+nqs6YMcO3iverU6dpNY4eCP6ixQoKH/g83uMGaAzvfBBf48MDnnPGRmWOwSIzvGKvXbj/kpyePXtWXUpLh451a9SoVevWnVDHmINDG7Xp2rXrKnQocCq9EyWV7I1qS01/6A/ZRKLkCHqWcyjxxo6dPGzYmA4dutWq1diyTxcX1xdoeLzKfOUf5vT/ZE0fGvvex1HvfnRgyswRR9KHh10eGpqGDQm5lJKT/5Kfcp98/XVD+wNmDN9+27tjx+6vN7PMmIODo9Umbq3h3a++atCpU0+rJzMPrxpvzZq1U2/duHFrtcTRGJPPLSyPOzk5W2WNyqFD5XLjxi3K8sePc7EdO/aorYgVFTq4trJ5dExOTpG9nTt3Xk4HiQwOe/jwkWgaPnwcR0JCwrhF8S9KxWg0JSScFqhSbdSoCWX1WtFt05VPzRc/Np3/0JhU73j9miHvf3LAY5ZrcKpr8MWBB1MHBKX2D7ow+chlNXN17NjD/ph5qAcPHiL4GI9lK+pt8+YdoaHhGps0abo4Yd26Tdu27dLIx6VLV1Js4pXr17MFhoYMGcXG6NETmR+rw4iMjHZzGy88smCBv1XTADEl5cLChf5yNyTk8MaN22w9JnN47959EZk8lJfXLHE8IyOzS5debAwaNKJ370GvAJ1Nm7ap4NDcu6DgqdoKzO27oW/fwaWK25A7MugptdSu/PyWpaZesiq6s7Nvasjvu+9mc/zpLTdz6kemlA9MSX83Jb6bG+sS/GUtElaf/Sku+8qs995zvXYn99yVHJyaI3vDW3YG7Orqhnd37tyH+2/fvtOtW1/NCfCEp+cMSy/ypOKEzZu37937gyZ+qDbWrt0IagkMYh2BuHr1Bgj42LGf9+z53upITpyIF0P1919BMGuQGh4eSVypz+LjMzcr6zoAFbtdu/YpKirizO+/PyhNrVEgJFzTv/+w8szQgmvFcR4f0mUD1li+fM0rQCco6CeNR1W9onGqJR9ojFhUz1cjbObMec+r/JszZ6HaLUH8vLSw4EoLc/IHJsN7plM1TCffMR3/a9qKlge95nXfcRZz3p7kvC2p61ZDl81nxh1MfVb8AsEeHt/ZGi2IRA9t375bZFV8xuxbXU1YtWp9YOBWad7ec8phN9LLazZinKKSjaFDR6uX4DmiGeiMGDEuKCiYtIgwoBxJSEjct++AMNK04ADQdvq0Ydo0nwYNWjIMztcMAEbE2RI6+D47+8b8+UukTgWs9MAkC5s3bzGPJhbbeDpuzS1mz17g6Ni5YcOW3KUaoHP0aKTqM2ZTXWXWePTKlUxLIyvJS/z8AtTzw8OPyaaAgFWWEMnMvBYVFaNRVPyio2PVQW7ZsrO0ON98sRFkY0qoYYp72xjzljHyTVPslzGbt3bedKbTxsROgYkdAk87rT/ltO7UoJ3JeQVFoqupU30sV0FJDfj74cOHHh7e6vohk062PXny1LhxU9TjuHz69JnCoBOKSg5CIWQZg+Esbtu9e78s6IARPWBnz57Df2xQqAIUchaEKsB39WoWGCJrcz5/MzOvms1mkmZY2FGgQ584QrW5cxeRVSV0pkzxOnMmiUgGnevXb2La6ZDOgYhAEmMjf0mcsctghMFM1NEQG5dgPBrzX375DV9fv1eAjqb8Hj/eQza5u0+tCkPgfnkJEaw2bd36UgSgGNQmyJPYIuBEK/OryVlaaiwxF5xvWEY2sX8zRv8F3BgjP8mKnDR2R3i7tQltVye0WRXvuCq+9YqTrZaf7BF4+kF+oeiKWdaoUUCDnxBeqH54XmOQRFLSuSdPnuTk3JMrQ8ws5C8MqpDQQR8Q+oCJXQkdboFegYTS0tILCgoGDBjOLnHIHblEnHP8eNzEiZ62EhbwRcdgXAKeyHdil65E/4B+8uTp9EmShS3u3s1he8OGLQiX5s3bL1q0lONUJGrtIqaaDfnK6NdWWJryW2XdsjRRhV9MzAlbHMYzyKYffvhRbTIYktXah+hXW5kaC2osKUhuTpIyRr1pjPiTMbbd0e2Te6w83Gp5XMtlJ7DmS08084/Fmiw+7rQs7tYjs+hq4MDhGg2LrMGX+/cH4RVhSLr8fKPcxYUoXCSOLA+ZJRm1bP/44yE70BGBDqkcOnQECHIJxSOeJlqEahYdCnFqFToyYeFmYMFoNZXN06eFUMXD8h8JCEAzVGAB6AENoO/cuUIdFxwcKpBK5gVhKNojRyKsmqU0tAkdO+U32VqDEuojiE41AkL1jQaIEyZMk00MS21asWKtOgx8oHkbZUmNRfeDjJF/NkXWuBXax3+xT2v/6KZLYh38jjdeFNN4YUzDBdEN50c3mPdzPd+oOcEXH+S9EPhk90oDi2HbUq8YcUxFrTEgaAs6oIQSMiBgNbUbD0KeIq2Tu6FkdkVOAUPkTQ10yIa4HO+CNtQetmTJch6BfC12hfvJpBiylzQnZIoAK6ouLe0ySYBKavHi5e3adZWdUwbC+mwgt9GjpD/SHEb8QMBUCWIX69dvaFWhoym/1eUN9ZWCKJdkfrFlDFq9xMXFVTYxs2oTBYJ6IfOruZdVanyaMijVv3df362NFpShpH45UOrOjaozJ7L27Mjas459MyOi+cLoMRsTRJ0HnWg89BrQgWMsuRbQ2IIO7hdJgQJYpjwoFgkChgjrrl1dIF31FtASbEG3SF2yPPk6IiIKQ/NxMDHRIHalAKA3JKZYFCA2YPTCwkJAAFOK5QbxcgktLByKnEJTiieFpeR90SecY3VVonLokIzVGSHCZBMhojYJTWfHqGOLK75LUtegxNsJ+dNkes0r+oSE02orUkMcz7me0do3tE45SmrNLLOaPhFfex/9CvMK/2I6dmRkYHzm3Tw7y9/EPWGNq6QhZk0mk3okJCRMhQ5Ri1OJY5IF21TjAjrwLtECGV++nCGhAzioCeAYgEvpzjYmVgIRbSQjpBLCVvaPaoaEUMHwDTURyUVgUazy8RT9+g3RrGFS6gOv4cPHci+mDlRBOZwmVwjBFnU4uQk2EhLn4sU04QX+UmoxcnQx7MggUcr0xq7VVzdv2FphtFV+E6ylFV8JqbLLqhFhVl+nC4NIKgJxrHotsau2UgXYosbY9PsOc6PKURL+ueeRz6aG/dejzD6dfLi211HPXYag+KviTJxqa/mYB+/YsUedOk3ZwFJTL5GdxbaDQxsiVV3UBjqINkCAewh05CDKFOjg45Ej3amtqJ7wmXCSKNOobhBPlEtgBRQyGHd3D0FI4lnQ47J/aICJkloHFFJaMyGUyuvXb+ZkxsY2Jt4wwl4Cr0AczkDXi34YBgEAG5GPuJFmJQXogEvkl1CxQk5RGwopyR0FJ1UVOjyA6jAYSFakUK7aVFJSIlefbBl5147UBeZqa58+g9VWQllt3blzrx1qvHrPOGar4dNJof+eeOhfE0L+6V5mg9YkdFsUdvpyTnHJC8Qz77aGSlAylQhSTcIiYIhggk8FPdBBDfz0Uyicn5v7BFgwPKADXPAikAJP3br19fVdpFaa1IxixggSlc4pvHG85WQK6ABZQo4iDspnTqAHYTg7Ly9PAo4wRhqDcnKN7ApqAfTe3nMQy0ajSS5aSnENPgTbVQN0CAXVJeBdNjE4zUcwlSqGwYNHaRaB1FYKTrVV8yqHiLEloi2psUwyl5ScvXZ/X9zVeQeSl4WcDww/vzIk6UHeS4SBDPspHPIoKioSISuhQ+mBzBQraSp0Nm3a5uvrR5oDN2wI6MjVZKADhoSYEKxG6XD4cDgzgFhGuoplSeAIIQG+4uJiFLFV6Ii3dXAGjIIkUhkdMKlcJT6sg4fIv4CGB5EFAQNo395ZFrDEA6nW1dWN8p5cCREih38tdAg71R+RkdG2KIQnqRQ6VBYV9Uqi2oqOsyWDMDKU2jpr1nyFGl2ev+JPLP9XOmAcLFhdQgdAW77LFAlLlJzC5SJhSeiwi2spNlWuwq/Llq2GQsj7wAjVMmrUBCaB+gBS4bhmmZsqEuisXLkO5cGuHegQ1agiQEBOFCsgDIa0ID6cItNpXqPCTyJumRYeEwwxsF8LHWozdcZF/SYMzWWLkGwZ4aheQqZX19E13tVQQkzMCbVVXcejCngl3MANtt5OS8EuFlKlPX1aCK1qDlJgWkJn4UJ/tqEToJmRkZmTc4+8zAaOJCPDu0Lyk/XwPZUwLEJqJtkhMvLy8lEhAl44mIJICCAQA5nBRlyOd0Uqp2fUIcJFGGoMLS+g06VLLxQ66ZgKjspUvO+Dfrjcz28ZiRLFk5aWvmZNoHyDS7ZS3z/KhCWWKCkmGOGuXfskcVYOHYjB1uc4bm7jK67gna0UOtQFtvSKRlQRfGqAWtZfUvphYm2j0h/BjYZAH9j/hKD8659vKV8rNfmamvpI1INkBECJ7BXvenr1GgiXSHXo4eEtFlThFdxAylBvSlh7ec1WX25wshBAkB8+AwekGElFxJLaA1kJBebk5FyV9V8EOxhl3mydgB6SwJJrhoDB6kc11qGjflqKsFK5WpN9NB9jWDVKVvUSlZA1r81VerOsv5AC6itfDTVa/TKaxyZ21ZWF/6NZ/aheEyqv0Uk1fqtPMq3Kcpc96Eyb5gPYhWm+NwDysmncuCmVLgZi/fsPk5cMGzZGnSy1Nwpay2vJSqKVIWk+Z4ZsUZekZzQslQ4AJaY3bNiCAiW+yQjV+0Wibvq/8OmmQ0c3HTq66dDRTYeObrrp0NFNh45ufyz7H3PdS21GzhqiAAAAAElFTkSuQmCC"
    # if 4 - len(img) % 4:
    #     img += '=' * (4-len(img)%4)
    # img = Image.open(io.BytesIO(base64.b64decode(img))).convert("RGBA")

    # st = time.time()
    # while True:
    #     try:
    #         # ifind_app = pyautogui.locateOnScreen('ifind_icon.png', confidence=0.8)
    #         ifind_app = pyautogui.locateOnScreen(img, confidence=0.8)
    #     except Exception as e:
    #         ifind_app = None
    #         pass
    #     if ifind_app:
    #         status_label.config(text="找到 ifind 应用图标，开始操作", foreground="blue")
    #         break
    #     elif time.time() - st > 60:
    #         status_label.config(text="未找到 ifind 应用图标，退出程序", foreground="blue")
    #         exit()
    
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
        status_label.config(text="未找到ifind窗口，退出程序。", foreground="black")
        exit()

    # 获取屏幕尺寸
    screen_width, screen_height = pyautogui.size()
    status_label.config(text=f"屏幕尺寸: {screen_width}x{screen_height}", foreground="black")

    record_dict = {}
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
            print(f"处理港股 {keyword} 时出错: {e}")
            # 快速写入（最短代码）
            json.dump(record_dict, open(f'{user_input[0]}.txt', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
            # open(f'{user_input[0]}.csv','w',encoding='utf-8-sig').write('\n'.join([f'{k},{v}' for k,v in record_dict.items()]))
            break


        progress_var.set(i)
        root.update_idletasks()  # 更新界面
        status_label.config(text=f"正在处理 {i+1} / {len(user_input)} 港股", foreground="black")
    
    json.dump(record_dict, open(f'{user_input[0]}.txt', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    # open(f'{user_input[0]}.csv','w',encoding='utf-8-sig').write('\n'.join([f'{k},{v}' for k,v in record_dict.items()]))
    # 完成后的状态更新（需要在主线程中执行）
    root.after(0, lambda: status_label.config(text=f'保存到{user_input[0]}.txt文件', foreground="black"))

# 创建主窗口
root = tk.Tk()

# ========== 设置透明度 ==========
root.attributes('-alpha', 0.9)  # 85%不透明（15%透明）

# ========== 新增：置顶显示 ==========
root.attributes('-topmost', True)

root.title("港股最终控制人")
root.geometry("400x200")
root.resizable(False, False)

# 输入框区域
input_frame = ttk.Frame(root, padding="10")
input_frame.pack(fill="x")

ttk.Label(input_frame, text="输入港股代码:").pack(side="left")
entry = ttk.Entry(input_frame, width=30)
entry.pack(side="left", padx=5)
entry.focus()  # 设置焦点

# 按钮
btn_frame = ttk.Frame(root, padding="5")
btn_frame.pack(fill="x")

start_btn = ttk.Button(btn_frame, text="开始处理", command=start_progress)
start_btn.pack()

# 进度条区域
progress_frame = ttk.Frame(root, padding="10")
progress_frame.pack(fill="x", expand=True)

progress_var = tk.DoubleVar()
progress_bar = ttk.Progressbar(
    progress_frame, 
    variable=progress_var, 
    maximum=100,
    mode='determinate',  # 确定模式（显示具体进度）
    length=350
)
progress_bar.pack(pady=10)

# 状态标签
status_label = ttk.Label(progress_frame, text="等待输入...", foreground="gray")
status_label.pack()

# 绑定回车键
entry.bind('<Return>', lambda e: start_progress())

# 主循环
root.mainloop()