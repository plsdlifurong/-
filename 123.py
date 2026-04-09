import tkinter as tk
from tkinter import *
from tkinter import ttk, PhotoImage
from tkinter.ttk import Label
from typing import List, Callable
from PIL import Image,ImageTk
import threading  #开启线程所用
import socket  #连接客户端
import time

root = tk.Tk()      # 创建主窗口
root.title("控制界面")   # 设置窗口标题
root.geometry("570x270")     # 设置窗口大小
items = []  # table


global data
# 图片显示函数，所有的图片显示的时候可以加载这个函数
def show_image(show_photo):
    global photo  # 一定要将photo设置成全局变量不然调用显示不出来 image
    photo_open = Image.open("C:/Users/86182/Desktop/ceshi/" + show_photo + '.jpg')  # 打开图片
    #photo_open = Image.open("D:/123.jpg")  # 打开image_path下的图片
    photo = photo_open.resize((150,100))  # 图片尺寸
    photo = ImageTk.PhotoImage(photo)
    Label(root, image=photo).place(x=170, y=135)  # 放置图像的标签及位置

#向TCP服务端返回数据
def send_data(text):
    socket_client.send(text.encode('utf-8'))

# 等待TCP服务端发送信息,接受PLC端发过来的NG槽的物料数量
def receive_data():
    global data
    global socket_client
    socket_client = ''
    # 创建socket客户端变量
    socket_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_client.connect(('127.0.0.1', 2001))
    while 1:
        data = socket_client.recv(1024).decode('utf-8')  # 接收
        print("接收到的数据：", data)
        text_box.insert(tk.END,f'recevied:{data}\n')


if __name__ == "__main__":
    #开启第二个线程，用于接收发送过来的指令，更新到界面
    thread1 = threading.Thread(target=receive_data)
    thread1.daemen = True
    thread1.start()
    time.sleep(1)

    show_image('123')
    # 控制界面标签
    control_label = Label(root, text="机器人控制", font=("黑体",16))
    control_label.place(x=26, y=20, width=150, height=30)

    # 机器人控制按钮
    btn_x_plus = Button(root, text="X+", command=lambda: send_data('X+'))
    btn_x_plus.place(x=10, y=60, width=65, height=30)

    btn_x_minus = Button(root, text="X-", command=lambda: send_data('X-'))
    btn_x_minus.place(x=90, y=60, width=65, height=30)

    btn_y_plus = Button(root, text="Y+", command=lambda: send_data('Y+'))
    btn_y_plus.place(x=10, y=110, width=65, height=30)

    btn_y_minus = Button(root, text="Y-", command=lambda: send_data('Y-'))
    btn_y_minus.place(x=90, y=110, width=65, height=30)

    btn_z_plus = Button(root, text="Z+", command=lambda: send_data('Z+'))
    btn_z_plus.place(x=10, y=160, width=65, height=30)

    btn_z_minus = Button(root, text="Z-", command=lambda: send_data('Z-'))
    btn_z_minus.place(x=90, y=160, width=65, height=30)

    btn_z_minus = Button(root, text="回原点", command=lambda: send_data('Home'))
    btn_z_minus.place(x=45, y=210, width=75, height=30)

    # 视觉控制标签和按钮
    visual_control_label = Label(root, text="视觉控制", font=("黑体",16))
    visual_control_label.place(x=199, y=20, width=100, height=30)

    btn_take_photo = Button(root, text="拍照", command=lambda:send_data('paizhao'))
    btn_take_photo.place(x=214, y=80, width=65, height=30)

    # 监控显示标签
    visual_control_label = Label(root, text="监控界面", font=("黑体", 16))
    visual_control_label.place(x=398, y=20, width=100, height=30)

    text_box = tk.Text(root, width=30, height=12)
    text_box.place(x=446, y=160, anchor=tk.CENTER)

    root.mainloop()  # 进入消息循环
