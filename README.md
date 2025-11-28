# 电子工程辅助工具 - 桌面版

## 项目简介
这是一个使用 Python 和 tkinter 开发的 Windows 桌面应用程序,为电子工程师提供常用的计算工具。

**当前版本**: v1.1.0  
**当前功能**: 电阻分压计算器、RC 电路瞬时电压计算器

## 项目结构

```
EDC/
├── main.py                      # 程序入口文件
├── ui_main.py                   # GUI主界面模块
├── calculators/                 # 计算器模块目录
│   ├── __init__.py             # 模块初始化文件
│   ├── voltage_divider.py      # 电阻分压计算器
│   └── rc_transient.py         # RC 电路瞬时电压计算器
├── 需求文件.txt                 # 项目需求文档
├── requirements.txt            # Python 依赖包列表
└── README.md                    # 本文件
```

## 主要文件说明

### main.py
- **作用**: 程序入口,启动GUI应用
- **运行**: `python main.py`

### ui_main.py
- **作用**: 实现主界面和工具选择功能
- **特点**: 
  - 使用 tkinter 构建GUI
  - 支持多工具切换(当前仅电阻分压计算器)
  - 模块化设计,便于扩展

### calculators/voltage_divider.py
- **作用**: 电阻分压计算逻辑
- **功能**: 
  - `calculate_voltage_divider()`: 计算分压输出电压
  - `validate_input()`: 输入验证

### calculators/rc_transient.py
- **作用**: RC 电路瞬时电压计算逻辑
- **功能**: 
  - `calculate_rc_charging()`: 计算充电电压
  - `calculate_rc_discharging()`: 计算放电电压
  - `generate_rc_curve_charging()`: 生成充电曲线数据
  - `generate_rc_curve_discharging()`: 生成放电曲线数据
  - 单位转换和输入验证

## 运行要求

- **Python版本**: Python 3.8 或更高版本
- **依赖库**: 
  - tkinter (Python自带)
  - matplotlib >= 3.5.0 (用于绘制曲线)

安装依赖:
```bash
pip install -r requirements.txt
```

## 如何运行

### 方法1: 直接运行Python脚本
```bash
cd e:\EDC
python main.py
```

### 方法2: 使用PyInstaller打包成exe

1. **安装PyInstaller**
   ```bash
   pip install pyinstaller
   ```

2. **打包命令**
   ```bash
   cd e:\EDC
   pyinstaller --onefile --windowed --name "电子工程工具箱" main.py
   ```

3. **参数说明**
   - `--onefile`: 打包成单个exe文件
   - `--windowed`: GUI程序,不显示控制台窗口
   - `--name "电子工程工具箱"`: 指定生成的exe文件名

4. **输出位置**
   - 打包完成后,exe文件位于 `dist/` 目录下
   - 可直接双击运行 `dist/电子工程工具箱.exe`

## 功能说明

### 电阻分压计算器

**计算公式**: `Vout = Vin × R2 / (R1 + R2)`

**输入参数**:
- 输入电压 Vin (V)
- 上偏置电阻 R1 (Ω)
- 下偏置电阻 R2 (Ω)

**输出结果**:
- 输出电压 Vout (V),保留4位小数

**操作说明**:
1. 在对应输入框中输入数值
2. 点击"计算"按钮获得结果
3. 点击"清空"按钮清除所有输入和结果

**输入校验**:
 所有输入必须为有效数字
- 电阻值必须大于0
- 输入不能为空

### RC 电路瞬时电压计算器

**计算模式**:
- **充电模式**: `V(t) = Vs - (Vs - V0) × exp(-t / τ)`
- **放电模式**: `V(t) = V0 × exp(-t / τ)`
- **时间常数**: `τ = R × C`

**输入参数**:
- 电阻 R (支持单位: Ω、KΩ、MΩ)
- 电容 C (支持单位: F、mF、μF、nF、pF)
- 电源电压 Vs (V) - 仅充电模式
- 初始电压 V0 (V)
- 计算时间 t (s)
- 最大时间 T_max (s) - 可选,默认为 5τ

**输出结果**:
- 时间常数 τ (s)
- 瞬时电压 V(t) (V),保留4位小数
- **时间-电压曲线图** (使用 matplotlib 绘制)

**操作说明**:
1. 选择充电或放电模式
2. 输入电路参数 (R, C, V0, 可选 Vs)
3. 输入要计算的时间点 t
4. 可选填入最大时间 T_max (不填则默认 5τ)
5. 点击"计算"按钮获得:
   - 数值结果
   - 从 0 到 T_max 的完整曲线
   - 曲线上标注当前计算时间点
6. 点击"清空"按钮清除所有输入和结果

**输入校验**:
- 所有输入必须为有效数字
- R 和 C 必须大于 0
- 时间 t 不能为负数
- T_max 必须大于 0 (如果填写)

## 如何添加新的计算工具

### 步骤1: 创建计算逻辑模块
在 `calculators/` 目录下创建新的计算模块,例如 `led_resistor.py`:

```python
def calculate_led_resistor(v_source, v_led, i_led):
    """计算LED限流电阻"""
    r = (v_source - v_led) / i_led
    return r
```

### 步骤2: 在GUI中添加新面板
在 `ui_main.py` 的 `MainWindow` 类中:

1. 修改工具下拉框的值:
   ```python
   self.tool_combo["values"] = ("电阻分压计算器", "LED限流电阻计算器")
   ```

2. 在 `_on_tool_changed()` 方法中添加判断:
   ```python
   elif selected_tool == "LED限流电阻计算器":
       self._show_led_resistor()
   ```

3. 实现新的界面创建方法:
   ```python
   def _show_led_resistor(self):
       # 清空当前面板
       for widget in self.tool_panel.winfo_children():
           widget.destroy()
       # 创建LED限流电阻计算器界面
       self._create_led_resistor_panel()
   
   def _create_led_resistor_panel(self):
       # 创建输入框、按钮、结果显示等组件
       pass
   ```

### 步骤3: 导入新模块
在 `ui_main.py` 顶部导入新的计算模块:
```python
from calculators.led_resistor import calculate_led_resistor
```

## 注意事项

1. **编码**: 所有Python文件使用 UTF-8 编码
2. **兼容性**: 基于Python标准库开发,无需额外依赖
3. **扩展性**: 采用模块化设计,易于添加新功能
4. **错误处理**: 所有输入都有验证,避免程序崩溃

## 开发环境

- Windows 10/11
- Python 3.8+
- tkinter (Python标准库)

## 更新日志

### v1.1.0 (2025-11-26)
- ✅ 新增 RC 电路瞬时电压计算器
- ✅ 充电/放电模式切换
- ✅ 时间-电压曲线可视化显示
- ✅ 支持多种电阻和电容单位
- ✅ matplotlib 图形绘制集成

### v1.0.0 (2025-11-26)
- ✅ 实现电阻分压计算器
- ✅ 基础GUI框架
- ✅ 工具选择机制
- ✅ 输入验证功能

## 后续计划

- [ ] RL 电路瞬时电流计算器
- [ ] RLC 电路分析工具

## 联系方式

如有问题或建议,请联系开发团队。

---
*电子工程辅助工具 © 2025*
