# -*- coding: utf-8 -*-
"""
GUI主界面模块
使用tkinter构建图形界面
"""

import tkinter as tk
from tkinter import ttk, messagebox
from calculators.voltage_divider import calculate_voltage_divider, validate_input, convert_resistance_to_ohm
from calculators.rc_transient import (
    calculate_rc_charging, calculate_rc_discharging,
    generate_rc_curve_charging, generate_rc_curve_discharging,
    convert_resistance_to_ohm as rc_convert_resistance,
    convert_capacitance_to_farad,
    validate_input as rc_validate_input
)
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

# 配置 matplotlib 支持中文显示
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'SimSun', 'KaiTi', 'FangSong', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 现代科技感配色方案
COLOR_SCHEME = {
    'bg_dark': '#1a1a2e',           # 深蓝黑背景
    'bg_medium': '#16213e',         # 中等深度背景
    'bg_light': '#0f3460',          # 较浅背景
    'accent': '#00d4ff',            # 青色高亮
    'accent_hover': '#00ffea',      # 悬停高亮
    'text_primary': '#e8e8e8',      # 主要文字
    'text_secondary': '#a8a8a8',    # 次要文字
    'border': '#2a3f5f',            # 边框颜色
    'success': '#00ff88',           # 成功/绿色
    'warning': '#ffaa00',           # 警告/橙色
    'error': '#ff3366',             # 错误/红色
}


class MainWindow:
    """主窗口类"""
    
    def __init__(self, root):
        """
        初始化主窗口
        
        :param root: Tkinter根窗口对象
        """
        self.root = root
        self.root.title("🔧 电子工程工具箱")
        self.root.geometry("1100x700")  # 增大窗口以完整显示所有内容
        self.root.resizable(True, True)
        
        # 设置窗口背景颜色
        self.root.configure(bg=COLOR_SCHEME['bg_dark'])
        
        # 当前选中的工具
        self.current_tool = None
        
        # 配置现代化样式
        self._configure_styles()
        
        # 创建主界面
        self._create_widgets()
        
        # 默认显示电阻分压计算器
        self._show_voltage_divider()
    
    def _configure_styles(self):
        """配置现代化ttk样式"""
        style = ttk.Style()
        
        # 设置主题
        style.theme_use('clam')
        
        # 配置TFrame - 背景框架
        style.configure('TFrame',
                       background=COLOR_SCHEME['bg_dark'])
        
        style.configure('Card.TFrame',
                       background=COLOR_SCHEME['bg_medium'],
                       relief='flat',
                       borderwidth=1)
        
        # 配置TLabelFrame - 分组框
        style.configure('TLabelframe',
                       background=COLOR_SCHEME['bg_medium'],
                       foreground=COLOR_SCHEME['accent'],
                       bordercolor=COLOR_SCHEME['border'],
                       relief='solid',
                       borderwidth=1)
        
        style.configure('TLabelframe.Label',
                       background=COLOR_SCHEME['bg_medium'],
                       foreground=COLOR_SCHEME['accent'],
                       font=('Microsoft YaHei UI', 10, 'bold'))
        
        # 配置TLabel - 标签
        style.configure('TLabel',
                       background=COLOR_SCHEME['bg_medium'],
                       foreground=COLOR_SCHEME['text_primary'],
                       font=('Microsoft YaHei UI', 9))
        
        style.configure('Title.TLabel',
                       background=COLOR_SCHEME['bg_dark'],
                       foreground=COLOR_SCHEME['accent'],
                       font=('Microsoft YaHei UI', 14, 'bold'))
        
        style.configure('Result.TLabel',
                       background=COLOR_SCHEME['bg_medium'],
                       foreground=COLOR_SCHEME['success'],
                       font=('Consolas', 11, 'bold'))
        
        # 配置TButton - 按钮
        style.configure('TButton',
                       background=COLOR_SCHEME['accent'],
                       foreground=COLOR_SCHEME['bg_dark'],
                       borderwidth=0,
                       focuscolor='none',
                       font=('Microsoft YaHei UI', 10, 'bold'),
                       padding=(15, 8))
        
        style.map('TButton',
                 background=[('active', COLOR_SCHEME['accent_hover']),
                           ('pressed', COLOR_SCHEME['bg_light'])],
                 foreground=[('active', COLOR_SCHEME['bg_dark'])])
        
        style.configure('Action.TButton',
                       background=COLOR_SCHEME['success'],
                       font=('Microsoft YaHei UI', 11, 'bold'),
                       padding=(20, 10))
        
        style.map('Action.TButton',
                 background=[('active', '#00ffaa'),
                           ('pressed', '#00cc70')])
        
        # 配置TEntry - 输入框
        style.configure('TEntry',
                       fieldbackground=COLOR_SCHEME['bg_light'],
                       foreground=COLOR_SCHEME['text_primary'],
                       bordercolor=COLOR_SCHEME['border'],
                       lightcolor=COLOR_SCHEME['accent'],
                       darkcolor=COLOR_SCHEME['border'],
                       insertcolor=COLOR_SCHEME['accent'],
                       font=('Consolas', 10))
        
        # 配置TCombobox - 下拉框
        style.configure('TCombobox',
                       fieldbackground=COLOR_SCHEME['bg_light'],
                       background=COLOR_SCHEME['bg_light'],
                       foreground=COLOR_SCHEME['text_primary'],
                       arrowcolor=COLOR_SCHEME['accent'],
                       bordercolor=COLOR_SCHEME['border'],
                       font=('Microsoft YaHei UI', 9))
        
        style.map('TCombobox',
                 fieldbackground=[('readonly', COLOR_SCHEME['bg_light'])],
                 selectbackground=[('readonly', COLOR_SCHEME['accent'])],
                 selectforeground=[('readonly', COLOR_SCHEME['bg_dark'])])
        
        # 配置TRadiobutton - 单选按钮
        style.configure('TRadiobutton',
                       background=COLOR_SCHEME['bg_medium'],
                       foreground=COLOR_SCHEME['text_primary'],
                       font=('Microsoft YaHei UI', 9),
                       indicatorcolor=COLOR_SCHEME['accent'])
        
        style.map('TRadiobutton',
                 background=[('active', COLOR_SCHEME['bg_medium'])],
                 foreground=[('active', COLOR_SCHEME['accent'])])
    
    def _create_widgets(self):
        """创建界面组件"""
        # 工具选择区域
        tool_frame = ttk.LabelFrame(self.root, text="工具选择", padding="10")
        tool_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(tool_frame, text="选择计算工具:").pack(side=tk.LEFT, padx=5)
        
        self.tool_combo = ttk.Combobox(tool_frame, state="readonly", width=30)
        self.tool_combo["values"] = ("电阻分压计算器", "RC 电路瞬时电压计算器")  # 添加RC计算器
        self.tool_combo.current(0)
        self.tool_combo.bind("<<ComboboxSelected>>", self._on_tool_changed)
        self.tool_combo.pack(side=tk.LEFT, padx=5)
        
        # 工具面板容器
        self.tool_panel = ttk.Frame(self.root, padding="10")
        self.tool_panel.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    def _on_tool_changed(self, event=None):
        """工具选择改变事件"""
        selected_tool = self.tool_combo.get()
        
        if selected_tool == "电阻分压计算器":
            self._show_voltage_divider()
        elif selected_tool == "RC 电路瞬时电压计算器":
            self._show_rc_transient()
    
    def _show_voltage_divider(self):
        """显示电阻分压计算器面板"""
        # 清空当前面板
        for widget in self.tool_panel.winfo_children():
            widget.destroy()
        
        # 创建电阻分压计算器界面
        self._create_voltage_divider_panel()
        self.current_tool = "voltage_divider"
    
    def _create_voltage_divider_panel(self):
        """创建电阻分压计算器界面"""
        # 标题
        title_label = ttk.Label(
            self.tool_panel,
            text="⚡ 电阻分压计算器",
            style='Title.TLabel'
        )
        title_label.pack(pady=15)
        
        # 主容器 - 居中显示
        main_container = ttk.Frame(self.tool_panel)
        main_container.pack(expand=True)
        
        # 卡片样式容器
        card_frame = ttk.Frame(main_container, style='Card.TFrame', padding="30")
        card_frame.pack(padx=20, pady=10)
        
        # 输入区域
        input_frame = ttk.LabelFrame(card_frame, text="输入参数", padding="20")
        input_frame.pack(fill=tk.X, pady=10)
        
        # 输入电压 Vin
        row1 = ttk.Frame(input_frame)
        row1.pack(fill=tk.X, pady=8)
        ttk.Label(row1, text="输入电压 Vin (V):", width=22).pack(side=tk.LEFT, padx=5)
        self.vin_entry = ttk.Entry(row1, width=20)
        self.vin_entry.pack(side=tk.LEFT, padx=5)
        
        # 上偏置电阻 R1
        row2 = ttk.Frame(input_frame)
        row2.pack(fill=tk.X, pady=8)
        ttk.Label(row2, text="上偏置电阻 R1:", width=22).pack(side=tk.LEFT, padx=5)
        self.r1_entry = ttk.Entry(row2, width=12)
        self.r1_entry.pack(side=tk.LEFT, padx=5)
        self.r1_unit_combo = ttk.Combobox(row2, state="readonly", width=6)
        self.r1_unit_combo["values"] = ("Ω", "KΩ", "MΩ")
        self.r1_unit_combo.current(0)
        self.r1_unit_combo.pack(side=tk.LEFT, padx=5)
        
        # 下偏置电阻 R2
        row3 = ttk.Frame(input_frame)
        row3.pack(fill=tk.X, pady=8)
        ttk.Label(row3, text="下偏置电阻 R2:", width=22).pack(side=tk.LEFT, padx=5)
        self.r2_entry = ttk.Entry(row3, width=12)
        self.r2_entry.pack(side=tk.LEFT, padx=5)
        self.r2_unit_combo = ttk.Combobox(row3, state="readonly", width=6)
        self.r2_unit_combo["values"] = ("Ω", "KΩ", "MΩ")
        self.r2_unit_combo.current(0)
        self.r2_unit_combo.pack(side=tk.LEFT, padx=5)
        
        # 按钮区域
        button_frame = ttk.Frame(card_frame)
        button_frame.pack(pady=20)
        
        calc_btn = ttk.Button(
            button_frame,
            text="📈 计算",
            command=self._calculate_voltage_divider,
            style='Action.TButton'
        )
        calc_btn.pack(side=tk.LEFT, padx=10)
        
        clear_btn = ttk.Button(
            button_frame,
            text="🗑️ 清空",
            command=self._clear_voltage_divider
        )
        clear_btn.pack(side=tk.LEFT, padx=10)
        
        # 结果显示
        result_frame = ttk.LabelFrame(card_frame, text="计算结果", padding="20")
        result_frame.pack(fill=tk.X, pady=10)
        
        result_row = ttk.Frame(result_frame)
        result_row.pack(fill=tk.X)
        
        ttk.Label(result_row, text="输出电压 Vout (V):", width=22).pack(side=tk.LEFT, padx=5)
        
        self.vout_var = tk.StringVar(value="")
        result_label = ttk.Label(
            result_row,
            textvariable=self.vout_var,
            style='Result.TLabel',
            width=20
        )
        result_label.pack(side=tk.LEFT, padx=5)
    
    def _calculate_voltage_divider(self):
        """执行电阻分压计算"""
        try:
            # 验证并获取输入值
            vin = validate_input(self.vin_entry.get(), "输入电压 Vin")
            r1_value = validate_input(self.r1_entry.get(), "上偏置电阻 R1")
            r2_value = validate_input(self.r2_entry.get(), "下偏置电阻 R2")
            
            # 获取单位并转换为欧姆
            r1_unit = self.r1_unit_combo.get()
            r2_unit = self.r2_unit_combo.get()
            
            r1 = convert_resistance_to_ohm(r1_value, r1_unit)
            r2 = convert_resistance_to_ohm(r2_value, r2_unit)
            
            # 执行计算
            vout = calculate_voltage_divider(vin, r1, r2)
            
            # 显示结果(保留4位小数)
            self.vout_var.set(f"{vout:.4f}")
            
        except ValueError as e:
            # 显示错误提示
            messagebox.showerror("输入错误", str(e))
        except Exception as e:
            # 捕获其他异常
            messagebox.showerror("计算错误", f"发生错误: {str(e)}")
    
    def _clear_voltage_divider(self):
        """清空电阻分压计算器的输入和输出"""
        self.vin_entry.delete(0, tk.END)
        self.r1_entry.delete(0, tk.END)
        self.r2_entry.delete(0, tk.END)
        self.r1_unit_combo.current(0)  # 重置为默认单位
        self.r2_unit_combo.current(0)  # 重置为默认单位
        self.vout_var.set("")
    
    def _show_rc_transient(self):
        """显示 RC 电路瞬时电压计算器面板"""
        # 清空当前面板
        for widget in self.tool_panel.winfo_children():
            widget.destroy()
        
        # 创建 RC 电路计算器界面
        self._create_rc_transient_panel()
        self.current_tool = "rc_transient"
    
    def _create_rc_transient_panel(self):
        """创建 RC 电路瞬时电压计算器界面"""
        # 主容器 - 使用PanedWindow分左右两部分
        main_container = ttk.PanedWindow(self.tool_panel, orient=tk.HORIZONTAL)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # 左侧：输入和控制区域
        left_frame = ttk.Frame(main_container, padding="5")
        main_container.add(left_frame, weight=1)
        
        # 右侧：曲线显示区域
        right_frame = ttk.Frame(main_container, padding="5")
        main_container.add(right_frame, weight=2)
        
        # === 左侧内容 ===
        # 标题
        title_label = ttk.Label(
            left_frame,
            text="RC 电路瞬时电压计算器",
            font=("Arial", 12, "bold")
        )
        title_label.pack(pady=5)
        
        # 模式选择
        mode_frame = ttk.LabelFrame(left_frame, text="计算模式", padding="10")
        mode_frame.pack(fill=tk.X, pady=5)
        
        self.rc_mode_var = tk.StringVar(value="charging")
        ttk.Radiobutton(mode_frame, text="充电模式", variable=self.rc_mode_var, 
                       value="charging", command=self._on_rc_mode_changed).pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(mode_frame, text="放电模式", variable=self.rc_mode_var,
                       value="discharging", command=self._on_rc_mode_changed).pack(anchor=tk.W, pady=2)
        
        # 参数输入区域
        param_frame = ttk.LabelFrame(left_frame, text="电路参数", padding="10")
        param_frame.pack(fill=tk.X, pady=5)
        
        # 电阻 R
        r_row = ttk.Frame(param_frame)
        r_row.pack(fill=tk.X, pady=3)
        ttk.Label(r_row, text="电阻 R:", width=12).pack(side=tk.LEFT, padx=2)
        self.rc_r_entry = ttk.Entry(r_row, width=10)
        self.rc_r_entry.pack(side=tk.LEFT, padx=2)
        self.rc_r_unit_combo = ttk.Combobox(r_row, state="readonly", width=6)
        self.rc_r_unit_combo["values"] = ("Ω", "KΩ", "MΩ")
        self.rc_r_unit_combo.current(1)  # 默认KΩ
        self.rc_r_unit_combo.pack(side=tk.LEFT, padx=2)
        
        # 电容 C
        c_row = ttk.Frame(param_frame)
        c_row.pack(fill=tk.X, pady=3)
        ttk.Label(c_row, text="电容 C:", width=12).pack(side=tk.LEFT, padx=2)
        self.rc_c_entry = ttk.Entry(c_row, width=10)
        self.rc_c_entry.pack(side=tk.LEFT, padx=2)
        self.rc_c_unit_combo = ttk.Combobox(c_row, state="readonly", width=6)
        self.rc_c_unit_combo["values"] = ("F", "mF", "μF", "nF", "pF")
        self.rc_c_unit_combo.current(2)  # 默认μF
        self.rc_c_unit_combo.pack(side=tk.LEFT, padx=2)
        
        # 电源电压 Vs (仅充电模式)
        self.vs_row = ttk.Frame(param_frame)
        self.vs_row.pack(fill=tk.X, pady=3)
        ttk.Label(self.vs_row, text="电源电压 Vs (V):", width=12).pack(side=tk.LEFT, padx=2)
        self.rc_vs_entry = ttk.Entry(self.vs_row, width=10)
        self.rc_vs_entry.pack(side=tk.LEFT, padx=2)
        
        # 初始电压 V0
        v0_row = ttk.Frame(param_frame)
        v0_row.pack(fill=tk.X, pady=3)
        ttk.Label(v0_row, text="初始电压 V0 (V):", width=12).pack(side=tk.LEFT, padx=2)
        self.rc_v0_entry = ttk.Entry(v0_row, width=10)
        self.rc_v0_entry.pack(side=tk.LEFT, padx=2)
        
        # 时间 t
        t_row = ttk.Frame(param_frame)
        t_row.pack(fill=tk.X, pady=3)
        ttk.Label(t_row, text="计算时间 t (s):", width=12).pack(side=tk.LEFT, padx=2)
        self.rc_t_entry = ttk.Entry(t_row, width=10)
        self.rc_t_entry.pack(side=tk.LEFT, padx=2)
        
        # 曲线设置
        curve_frame = ttk.LabelFrame(left_frame, text="曲线设置", padding="10")
        curve_frame.pack(fill=tk.X, pady=5)
        
        tmax_row = ttk.Frame(curve_frame)
        tmax_row.pack(fill=tk.X, pady=3)
        ttk.Label(tmax_row, text="最大时间 (s):", width=12).pack(side=tk.LEFT, padx=2)
        self.rc_tmax_entry = ttk.Entry(tmax_row, width=10)
        self.rc_tmax_entry.pack(side=tk.LEFT, padx=2)
        ttk.Label(tmax_row, text="(空=5τ)", font=("Arial", 8)).pack(side=tk.LEFT, padx=2)
        
        # 按钮区域
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(pady=10)
        
        calc_btn = ttk.Button(
            button_frame,
            text="计算",
            command=self._calculate_rc_transient,
            width=10
        )
        calc_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = ttk.Button(
            button_frame,
            text="清空",
            command=self._clear_rc_transient,
            width=10
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # 结果显示
        result_frame = ttk.LabelFrame(left_frame, text="计算结果", padding="10")
        result_frame.pack(fill=tk.X, pady=5)
        
        # 时间常数
        tau_row = ttk.Frame(result_frame)
        tau_row.pack(fill=tk.X, pady=2)
        ttk.Label(tau_row, text="时间常数 τ (s):", width=14).pack(side=tk.LEFT)
        self.rc_tau_var = tk.StringVar(value="")
        ttk.Label(tau_row, textvariable=self.rc_tau_var, font=("Arial", 9, "bold")).pack(side=tk.LEFT)
        
        # 瞬时电压
        vt_row = ttk.Frame(result_frame)
        vt_row.pack(fill=tk.X, pady=2)
        ttk.Label(vt_row, text="电压 V(t) (V):", width=14).pack(side=tk.LEFT)
        self.rc_vt_var = tk.StringVar(value="")
        ttk.Label(vt_row, textvariable=self.rc_vt_var, font=("Arial", 9, "bold")).pack(side=tk.LEFT)
        
        # === 右侧内容：曲线显示 ===
        curve_title = ttk.Label(right_frame, text="📉 时间-电压曲线", style='Title.TLabel')
        curve_title.pack(pady=5)
        
        # 创建 matplotlib 图形 - 科技感深色主题
        self.rc_figure = Figure(figsize=(6, 4.5), dpi=90, facecolor=COLOR_SCHEME['bg_medium'])
        self.rc_ax = self.rc_figure.add_subplot(111, facecolor=COLOR_SCHEME['bg_dark'])
        
        # 设置坐标轴样式
        self.rc_ax.set_xlabel("时间 t (秒)", color=COLOR_SCHEME['text_primary'], fontsize=11)
        self.rc_ax.set_ylabel("电压 V(t) (V)", color=COLOR_SCHEME['text_primary'], fontsize=11)
        
        # 设置刻度标签颜色
        self.rc_ax.tick_params(colors=COLOR_SCHEME['text_secondary'], labelsize=9)
        
        # 设置网格线
        self.rc_ax.grid(True, linestyle='--', alpha=0.3, color=COLOR_SCHEME['border'])
        
        # 设置边框颜色
        for spine in self.rc_ax.spines.values():
            spine.set_edgecolor(COLOR_SCHEME['border'])
            spine.set_linewidth(1.5)
        
        # 嵌入 tkinter
        self.rc_canvas = FigureCanvasTkAgg(self.rc_figure, master=right_frame)
        self.rc_canvas.draw()
        self.rc_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def _on_rc_mode_changed(self):
        """处理 RC 模式切换"""
        mode = self.rc_mode_var.get()
        if mode == "charging":
            # 显示电源电压输入
            self.vs_row.pack(fill=tk.X, pady=3, before=self.rc_v0_entry.master)
        else:
            # 隐藏电源电压输入
            self.vs_row.pack_forget()
    
    def _calculate_rc_transient(self):
        """执行 RC 瞬时电压计算和曲线绘制"""
        try:
            # 验证并获取输入值
            r_value = rc_validate_input(self.rc_r_entry.get(), "电阻 R")
            c_value = rc_validate_input(self.rc_c_entry.get(), "电容 C")
            v0 = rc_validate_input(self.rc_v0_entry.get(), "初始电压 V0")
            t = rc_validate_input(self.rc_t_entry.get(), "计算时间 t")
            
            # 转换单位
            r_unit = self.rc_r_unit_combo.get()
            c_unit = self.rc_c_unit_combo.get()
            r = rc_convert_resistance(r_value, r_unit)
            c = convert_capacitance_to_farad(c_value, c_unit)
            
            # 计算时间常数
            tau = r * c
            self.rc_tau_var.set(f"{tau:.6e}")
            
            # 确定 T_max
            t_max_str = self.rc_tmax_entry.get().strip()
            if t_max_str:
                t_max = float(t_max_str)
            else:
                t_max = 5 * tau  # 默认5τ
            
            mode = self.rc_mode_var.get()
            
            if mode == "charging":
                vs = rc_validate_input(self.rc_vs_entry.get(), "电源电压 Vs")
                # 计算单点电压
                vt = calculate_rc_charging(vs, v0, r, c, t)
                self.rc_vt_var.set(f"{vt:.4f}")
                
                # 生成曲线数据
                t_list, v_list = generate_rc_curve_charging(vs, v0, r, c, t_max)
                curve_title = f"RC 充电曲线 (R={r_value}{r_unit}, C={c_value}{c_unit})"
            else:
                # 计算单点电压
                vt = calculate_rc_discharging(v0, r, c, t)
                self.rc_vt_var.set(f"{vt:.4f}")
                
                # 生成曲线数据
                t_list, v_list = generate_rc_curve_discharging(v0, r, c, t_max)
                curve_title = f"RC 放电曲线 (R={r_value}{r_unit}, C={c_value}{c_unit})"
            
            # 绘制曲线
            self.rc_ax.clear()
            
            # 设置背景和边框
            self.rc_ax.set_facecolor(COLOR_SCHEME['bg_dark'])
            for spine in self.rc_ax.spines.values():
                spine.set_edgecolor(COLOR_SCHEME['border'])
                spine.set_linewidth(1.5)
            
            # 绘制主曲线 - 青色科技感
            self.rc_ax.plot(t_list, v_list, color=COLOR_SCHEME['accent'], linewidth=2.5, 
                          label="V(t)", zorder=2)
            
            # 绘制当前时间点的标记线
            self.rc_ax.axvline(x=t, color=COLOR_SCHEME['success'], linestyle='--', 
                             linewidth=2, label=f"t={t}s", alpha=0.8, zorder=1)
            self.rc_ax.axhline(y=vt, color=COLOR_SCHEME['success'], linestyle='--', 
                             linewidth=1.5, alpha=0.5, zorder=1)
            
            # 标注当前点
            self.rc_ax.plot(t, vt, 'o', color=COLOR_SCHEME['warning'], 
                          markersize=8, zorder=3)
            
            # 设置标签和标题
            self.rc_ax.set_xlabel("时间 t (秒)", color=COLOR_SCHEME['text_primary'], fontsize=11)
            self.rc_ax.set_ylabel("电压 V(t) (V)", color=COLOR_SCHEME['text_primary'], fontsize=11)
            self.rc_ax.set_title(curve_title, color=COLOR_SCHEME['accent'], fontsize=12, pad=10)
            
            # 设置刻度标签颜色
            self.rc_ax.tick_params(colors=COLOR_SCHEME['text_secondary'], labelsize=9)
            
            # 设置网格
            self.rc_ax.grid(True, linestyle='--', alpha=0.3, color=COLOR_SCHEME['border'])
            
            # 设置图例
            legend = self.rc_ax.legend(loc='best', facecolor=COLOR_SCHEME['bg_medium'], 
                                      edgecolor=COLOR_SCHEME['border'], fontsize=9)
            for text in legend.get_texts():
                text.set_color(COLOR_SCHEME['text_primary'])
            
            self.rc_canvas.draw()
            
        except ValueError as e:
            messagebox.showerror("输入错误", str(e))
        except Exception as e:
            messagebox.showerror("计算错误", f"发生错误: {str(e)}")
    
    def _clear_rc_transient(self):
        """清空 RC 计算器的输入和输出"""
        self.rc_r_entry.delete(0, tk.END)
        self.rc_c_entry.delete(0, tk.END)
        self.rc_vs_entry.delete(0, tk.END)
        self.rc_v0_entry.delete(0, tk.END)
        self.rc_t_entry.delete(0, tk.END)
        self.rc_tmax_entry.delete(0, tk.END)
        self.rc_r_unit_combo.current(1)
        self.rc_c_unit_combo.current(2)
        self.rc_tau_var.set("")
        self.rc_vt_var.set("")
        
        # 清空曲线 - 保持深色主题
        self.rc_ax.clear()
        self.rc_ax.set_facecolor(COLOR_SCHEME['bg_dark'])
        for spine in self.rc_ax.spines.values():
            spine.set_edgecolor(COLOR_SCHEME['border'])
            spine.set_linewidth(1.5)
        self.rc_ax.set_xlabel("时间 t (秒)", color=COLOR_SCHEME['text_primary'], fontsize=11)
        self.rc_ax.set_ylabel("电压 V(t) (V)", color=COLOR_SCHEME['text_primary'], fontsize=11)
        self.rc_ax.tick_params(colors=COLOR_SCHEME['text_secondary'], labelsize=9)
        self.rc_ax.grid(True, linestyle='--', alpha=0.3, color=COLOR_SCHEME['border'])
        self.rc_canvas.draw()


def create_main_window():
    """创建并返回主窗口"""
    root = tk.Tk()
    app = MainWindow(root)
    return root
