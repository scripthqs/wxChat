def show_window(window_title) -> None:
    hwnd: int = win32gui.FindWindow(None, window_title)
    if hwnd != 0:
        win32gui.ShowWindow(hwnd, win32con.SW_SHOW)
        win32gui.SetForegroundWindow(hwnd)
        time.sleep(0.2)


def hide_window(window_title) -> None:
    hwnd: int = win32gui.FindWindow(None, window_title)
    if hwnd != 0:
        win32gui.ShowWindow(hwnd, win32con.SW_HIDE)
        time.sleep(0.2)


import sys
import win32gui
import win32con
import win32api
import time


def send_message_to_window(hwnd, message) -> None:
    # 逐字发送消息
    for char in message:
        win32api.PostMessage(hwnd, win32con.WM_CHAR, ord(char), 0)
        time.sleep(0.01)  # 可适当调整
    # 发送回车
    win32api.PostMessage(hwnd, win32con.WM_KEYDOWN, win32con.VK_RETURN, 0)
    win32api.PostMessage(hwnd, win32con.WM_KEYUP, win32con.VK_RETURN, 0)


if __name__ == "__main__":

    # 支持命令行参数：python chat.py <window_title> <msg1> [<msg2> ...]
    if len(sys.argv) < 3:
        print("用法: python chat.py <window_title> <msg1> [<msg2> ...]")
        sys.exit(1)
    window_title = sys.argv[1]
    messages = sys.argv[2:]

    hwnd: int = win32gui.FindWindow(None, window_title)
    if hwnd == 0:
        raise RuntimeError(f"未找到窗口：{window_title}")
    # 发送前激活窗口（只激活一次）
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(hwnd)
    time.sleep(0.2)
    # 依次发送多条消息
    for msg in messages:
        send_message_to_window(hwnd, msg)
        time.sleep(0.3)  # 每条消息间隔
    # 发送完后最小化窗口
    win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)
