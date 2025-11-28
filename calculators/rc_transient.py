# -*- coding: utf-8 -*-
"""
RC 电路瞬时电压计算器模块
提供 RC 充电/放电电路的瞬时电压计算和曲线生成功能
"""

import math


def calculate_rc_charging(vs: float, v0: float, r: float, c: float, t: float) -> float:
    """
    计算 RC 充电电路在某一时刻的电容电压
    
    公式: V(t) = Vs - (Vs - V0) × exp(-t / τ)
    其中 τ = R × C
    
    :param vs: 电源电压(单位 V)
    :param v0: 电容初始电压(单位 V)
    :param r: 电阻值(单位 Ω)
    :param c: 电容值(单位 F)
    :param t: 时间(单位 秒)
    :return: 电容电压 V(t)(单位 V)
    :raises ValueError: 当参数无效时抛出异常
    """
    if r <= 0:
        raise ValueError("电阻 R 必须大于 0")
    if c <= 0:
        raise ValueError("电容 C 必须大于 0")
    if t < 0:
        raise ValueError("时间 t 不能为负数")
    
    tau = r * c  # 时间常数
    vt = vs - (vs - v0) * math.exp(-t / tau)
    
    return vt


def calculate_rc_discharging(v0: float, r: float, c: float, t: float) -> float:
    """
    计算 RC 放电电路在某一时刻的电容电压
    
    公式: V(t) = V0 × exp(-t / τ)
    其中 τ = R × C
    
    :param v0: 电容初始电压(单位 V)
    :param r: 电阻值(单位 Ω)
    :param c: 电容值(单位 F)
    :param t: 时间(单位 秒)
    :return: 电容电压 V(t)(单位 V)
    :raises ValueError: 当参数无效时抛出异常
    """
    if r <= 0:
        raise ValueError("电阻 R 必须大于 0")
    if c <= 0:
        raise ValueError("电容 C 必须大于 0")
    if t < 0:
        raise ValueError("时间 t 不能为负数")
    
    tau = r * c  # 时间常数
    vt = v0 * math.exp(-t / tau)
    
    return vt


def generate_rc_curve_charging(vs: float, v0: float, r: float, c: float,
                               t_max: float, num_points: int = 200) -> tuple[list[float], list[float]]:
    """
    生成 RC 充电过程的时间-电压曲线数据
    
    :param vs: 电源电压(单位 V)
    :param v0: 电容初始电压(单位 V)
    :param r: 电阻值(单位 Ω)
    :param c: 电容值(单位 F)
    :param t_max: 最大时间(单位 秒)
    :param num_points: 采样点数量,默认 200
    :return: (时间数组, 电压数组)
    :raises ValueError: 当参数无效时抛出异常
    """
    if r <= 0:
        raise ValueError("电阻 R 必须大于 0")
    if c <= 0:
        raise ValueError("电容 C 必须大于 0")
    if t_max <= 0:
        raise ValueError("最大时间 T_max 必须大于 0")
    if num_points <= 0:
        raise ValueError("采样点数量必须大于 0")
    
    tau = r * c
    dt = t_max / num_points
    
    t_list = []
    v_list = []
    
    for k in range(num_points + 1):
        tk = k * dt
        vk = vs - (vs - v0) * math.exp(-tk / tau)
        t_list.append(tk)
        v_list.append(vk)
    
    return t_list, v_list


def generate_rc_curve_discharging(v0: float, r: float, c: float,
                                  t_max: float, num_points: int = 200) -> tuple[list[float], list[float]]:
    """
    生成 RC 放电过程的时间-电压曲线数据
    
    :param v0: 电容初始电压(单位 V)
    :param r: 电阻值(单位 Ω)
    :param c: 电容值(单位 F)
    :param t_max: 最大时间(单位 秒)
    :param num_points: 采样点数量,默认 200
    :return: (时间数组, 电压数组)
    :raises ValueError: 当参数无效时抛出异常
    """
    if r <= 0:
        raise ValueError("电阻 R 必须大于 0")
    if c <= 0:
        raise ValueError("电容 C 必须大于 0")
    if t_max <= 0:
        raise ValueError("最大时间 T_max 必须大于 0")
    if num_points <= 0:
        raise ValueError("采样点数量必须大于 0")
    
    tau = r * c
    dt = t_max / num_points
    
    t_list = []
    v_list = []
    
    for k in range(num_points + 1):
        tk = k * dt
        vk = v0 * math.exp(-tk / tau)
        t_list.append(tk)
        v_list.append(vk)
    
    return t_list, v_list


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


def convert_capacitance_to_farad(value: float, unit: str) -> float:
    """
    将电容值转换为法拉(F)
    
    :param value: 电容数值
    :param unit: 单位 ('F', 'mF', 'μF', 'nF', 'pF')
    :return: 转换为F后的电容值
    """
    unit_map = {
        'F': 1,
        'mF': 1e-3,
        'μF': 1e-6,
        'nF': 1e-9,
        'pF': 1e-12
    }
    
    if unit not in unit_map:
        raise ValueError(f"不支持的单位: {unit}")
    
    return value * unit_map[unit]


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
