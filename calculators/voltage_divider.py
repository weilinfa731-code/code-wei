# -*- coding: utf-8 -*-
"""
电阻分压计算器模块
提供电阻分压电路的计算功能
"""


def convert_resistance_to_ohm(value: float, unit: str) -> float:
    """
    将电阻值转换为欧姆(Ω)
    
    :param value: 电阻数值
    :param unit: 单位 ('MΩ', 'KΩ', 'Ω')
    :return: 转换为Ω后的电阻值
    """
    unit_map = {
        'MΩ': 1e6,
        'KΩ': 1e3,
        'Ω': 1
    }
    
    if unit not in unit_map:
        raise ValueError(f"不支持的单位: {unit}")
    
    return value * unit_map[unit]


def calculate_voltage_divider(vin: float, r1: float, r2: float) -> float:
    """
    根据输入电压和两只电阻,计算分压后的输出电压。
    
    电路模型:
    Vin ----[R1]----+----[R2]---- GND
                    |
                   Vout
    
    公式: Vout = Vin × R2 / (R1 + R2)
    
    :param vin: 输入电压(单位 V)
    :param r1: 上偏置电阻(单位 Ω)
    :param r2: 下偏置电阻(单位 Ω)
    :return: 输出电压 Vout(单位 V)
    :raises ValueError: 当电阻值 <= 0 时抛出异常
    """
    # 输入参数校验
    if r1 <= 0:
        raise ValueError("上偏置电阻 R1 必须大于 0")
    if r2 <= 0:
        raise ValueError("下偏置电阻 R2 必须大于 0")
    
    # 计算输出电压
    vout = vin * r2 / (r1 + r2)
    
    return vout


def validate_input(value_str: str, param_name: str = "参数") -> float:
    """
    验证并转换输入字符串为浮点数
    
    :param value_str: 输入的字符串
    :param param_name: 参数名称,用于错误提示
    :return: 转换后的浮点数
    :raises ValueError: 当输入无效时抛出异常
    """
    if not value_str or value_str.strip() == "":
        raise ValueError(f"{param_name}不能为空")
    
    try:
        value = float(value_str.strip())
        return value
    except ValueError:
        raise ValueError(f"{param_name}必须是有效的数字")
