# DFRobot_UnihikerExpansion_K10

- [English Version](./README.md)

这是用于 UNIHIKER K10 扩展板的 MicroPython 库。

仓库地址：https://github.com/DFRobot/DFRobot_UnihikerExpansion_K10

## 扩展板

| SKU | 扩展板 |
| --- | --- |
| `DFR1216` | 行空板 K10 多功能扩展板 |
| `DFR1231` | 行空板 IO 扩展板 |
| `MBT0044` | micro:bit 与 UNIHIKER K10 积木扩展板 |

## 安装

将 `DFRobot_UnihikerExpansion_K10.py` 复制到 K10 文件系统根目录 `/`，或复制到 `/lib`、`/sd`、`/k10_extension_library`。然后运行与当前扩展板 SKU 对应文件夹中的示例。示例会在这些目录中查找库文件。

## 创建对象

```python
from DFRobot_UnihikerExpansion_K10 import DFRobot_UnihikerExpansion_K10

board = DFRobot_UnihikerExpansion_K10("DFR1216")
```

SKU 可传入 `"DFR1216"`、`"DFR1231"` 或 `"MBT0044"`。在不支持该方法的扩展板上调用时，会抛出 `ValueError`。

默认 I2C 地址为 `0x33`。K10 默认引脚为 SDA GPIO47 和 SCL GPIO48。

## 方法

- `begin()` 初始化扩展板。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_battery()` 返回电池寄存器值。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `set_mode(pin, mode)` 设置功能引脚模式。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `set_gpio_state(pin, state)` 写入 `LOW` 或 `HIGH`。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_gpio_state(pin)` 读取数字输入。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_adc_value(pin)` 读取模拟值。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_dht_value(pin)` 返回 DHT 温度、湿度和状态。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_dht_temperature(pin)` 返回 DHT 温度。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_dht_humidity(pin)` 返回 DHT 湿度。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_18b20_value(pin)` 返回 DS18B20 温度。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `get_value(pin, mode)` 按模式返回读数。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `set_servo_angle(servo, angle)` 设置 180 度舵机角度。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `set_servo360(servo, direction, speed)` 设置连续旋转舵机。适用于 `DFR1216`、`DFR1231` 和 `MBT0044`。
- `set_motor_period(period_type, motor_period)` 设置 PWM 周期。适用于 `DFR1216` 和 `DFR1231`。
- `set_motor_duty(motor, duty)` 设置电机通道占空比。适用于 `DFR1216` 和 `DFR1231`。
- `motor_run(motor, speed, direction)` 按速度和方向驱动电机。适用于 `DFR1231`。
- `get_sr04_distance()` 返回超声波距离，单位为厘米。适用于 `DFR1216` 和 `DFR1231`。
- `send_ir(data)` 发送 32 位红外码。适用于 `DFR1216` 和 `DFR1231`。
- `get_ir_data()` 返回接收到的红外码。适用于 `DFR1216` 和 `DFR1231`。
- `set_bright(brightness)` 设置 WS2812 亮度。适用于 `DFR1216` 和 `DFR1231`。
- `get_bright()` 返回 WS2812 亮度。适用于 `DFR1216` 和 `DFR1231`。
- `set_ws2812(num, color)` 设置 `RGB0` 或 `RGB1`。适用于 `DFR1216` 和 `DFR1231`。
- `control_motor(motor, direction, speed)` 驱动一个电机或全部电机。适用于 `MBT0044`。
- `stop_motor(motor)` 停止一个电机或全部电机。适用于 `MBT0044`。
- `set_servo_position(servo, angle)` 设置 360 度位置舵机。适用于 `MBT0044`。
- `stop_servo360(servo)` 停止连续旋转舵机。适用于 `MBT0044`。
- `get_version()` 返回版本寄存器值。适用于 `MBT0044`。

## DFR1216 示例

`examples/dfr1216` 覆盖电机、舵机、C 接口、红外、超声波和 WS2812。

- `set_motor.py` 设置电机周期和占空比。
- `set_servo.py` 设置 180 度舵机角度。
- `set_servo360.py` 驱动 360 度连续旋转舵机。
- `set_gpio.py` 切换数字输出高低电平。
- `set_ws2812.py` 设置 WS2812 颜色。
- `get_adc.py` 读取模拟值。
- `get_gpio.py` 读取数字输入。
- `get_dht.py` 读取 DHT11 温度和湿度。
- `get_18b20.py` 读取 DS18B20 温度。
- `get_value.py` 按模式读取功能引脚数值。
- `get_battery.py` 读取电池电量。
- `get_sr04.py` 读取超声波距离。
- `get_IR.py` 读取红外数据。
- `send_IR.py` 发送红外数据。

## DFR1231 示例

`examples/dfr1231` 覆盖舵机控制、C 接口读取，以及 C 接口高低电平输出。

- `set_servo.py` 设置 180 度舵机角度。
- `set_servo360.py` 驱动 360 度连续旋转舵机。
- `set_gpio.py` 将 C 接口设为高电平或低电平。
- `get_adc.py` 读取 C 接口模拟值。
- `get_gpio.py` 读取 C 接口数字值。
- `get_dht.py` 读取 DHT 温度和湿度。
- `get_18b20.py` 读取 DS18B20 温度。

## MBT0044 示例

`examples/mbt0044` 覆盖电机、舵机、C 接口、电池和版本信息。

- `control_motor.py` 驱动并停止电机。
- `set_servo.py` 设置 180 度舵机角度。
- `set_servo360.py` 驱动并停止连续旋转舵机。
- `set_servo_position.py` 设置 360 度位置舵机角度。
- `set_gpio.py` 切换数字输出高低电平。
- `get_adc.py` 读取模拟值。
- `get_gpio.py` 读取数字输入。
- `get_dht.py` 读取 `C0` 上的 DHT11 温度和湿度。
- `get_18b20.py` 读取 DS18B20 温度。
- `get_value.py` 按模式读取功能引脚数值。
- `get_battery.py` 读取电池电量。
- `get_version.py` 读取版本寄存器。

## 引脚范围

| SKU | 功能引脚 | 舵机 |
| --- | --- | --- |
| `DFR1216` | `C0` 到 `C5` | `SERVO0` 到 `SERVO5` |
| `DFR1231` | `C0` 到 `C3` | `SERVO0` 到 `SERVO3` |
| `MBT0044` | `C0` 到 `C2` | `S1` 到 `S4` |

## 历史

- 2026-12-14 - V1.0.0 版本

## 创作者

Written by tangjie(jie.tang@dfrobot.com), 2026. (Welcome to our [website](https://www.dfrobot.com.cn/))
