# -*- coding: utf-8 -*-
"""
电子工程辅助工具 - 主程序入口

运行方法:
    python main.py

PyInstaller打包命令(Windows):
    pyinstaller --onefile --windowed --name "电子工程工具箱" main.py
    
    参数说明:
    --onefile   : 打包成单个exe文件
    --windowed  : 不显示控制台窗口(GUI程序)
    --name      : 指定生成的exe文件名
    
    打包后的exe文件位于 dist 目录下
"""

import sys
import os

# 确保能够导入项目模块
if __name__ == "__main__":
    # 将当前目录添加到Python路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    if current_dir not in sys.path:
        sys.path.insert(0, current_dir)

from ui_main import create_main_window


def main():
    """程序主入口"""
    try:
        # 创建主窗口
        root = create_main_window()
        
        # 启动主循环
        root.mainloop()
        
    except Exception as e:
        print(f"程序启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
