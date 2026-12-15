# DFRobot_UnihikerExpansion_K10

- [英文版](./README.md)

这是用于 UNIHIKER K10 扩展板的 MicroPython 库。通过 I2C 地址 `0x33` 控制 DFR1216、DFR1231 和 MBT0044，可读取功能引脚、电池和传感器数据，并控制舵机、电机、红外和 WS2812。

![DFR1216](./resources/images/DFR1216.jpg)

![DFR1231](./resources/images/DFR1231.jpg)

![MBT0044](./resources/images/MBT0044.jpg)

## 产品链接（[https://www.dfrobot.com.cn](https://www.dfrobot.com.cn/)）

 SKU：DFR1216（[https://mall.dfrobot.com.cn/goods-4190.html](https://mall.dfrobot.com.cn/goods-4190.html)）

 SKU：DFR1231（[https://www.dfrobot.com.cn/goods-4167.html](https://www.dfrobot.com.cn/goods-4167.html)）

 SKU：MBT0044（[https://mall.dfrobot.com.cn/goods-4256.html](https://mall.dfrobot.com.cn/goods-4256.html)）

## 目录

* [概述](#概述)
* [库安装](#库安装)
* [方法](#方法)
* [示例](#示例)
* [兼容性](#兼容性)
* [历史](#历史)
* [创作者](#创作者)

## 概述

这个库提供 UNIHIKER K10 扩展板的 MicroPython 驱动。创建对象时传入 SKU 字符串 `"DFR1216"`、`"DFR1231"` 或 `"MBT0044"`，在不支持该方法的扩展板上调用时会抛出 `ValueError`。

默认 I2C 地址为 `0x33`。K10 默认引脚为 SDA GPIO47 和 SCL GPIO48。

| SKU | 扩展板 | 功能引脚 | 舵机 |
| --- | --- | --- | --- |
| `DFR1216` | 行空板 K10 多功能扩展板 | `C0` 到 `C5` | `SERVO0` 到 `SERVO5` |
| `DFR1231` | 行空板 IO 扩展板 | `C0` 到 `C3` | `SERVO0` 到 `SERVO3` |
| `MBT0044` | micro:bit 与 UNIHIKER K10 积木扩展板 | `C0` 到 `C2` | `S1` 到 `S4` |

## 库安装

使用此库前，请首先下载库文件，然后按下面任一方式放置，再打开 examples 文件夹并运行与当前扩展板 SKU 对应的演示。

1. 单独使用库文件时，将 `DFRobot_UnihikerExpansion_K10.py` 复制到设备根目录 `/`、`/lib`，或与要运行的示例放在同一目录。
2. 下载整个库并复制到设备时，保持 `DFRobot_UnihikerExpansion_K10.py` 与 `examples` 目录的原有层级。示例会从该库目录导入库文件。

示例会依次在默认导入路径、`/`、`/lib`、示例所在目录，以及示例上两级的库目录中查找 `DFRobot_UnihikerExpansion_K10.py`。

## 方法

```python
   class DHTData:
   """
    * @brief 保存 DHT 读取到的温度、湿度和状态
    """

   def __init__(self, sku, i2c=None, i2c_addr=0x33, sda_pin=47, scl_pin=48, i2c_bus=0, freq=100000):
   """
    * @brief 创建扩展板驱动对象
    * @param sku 扩展板 SKU 字符串：DFR1216、DFR1231 或 MBT0044
    * @param i2c 已创建的 I2C 对象。省略时创建 K10 默认总线
    * @param i2c_addr I2C 地址，默认 0x33
    * @param sda_pin SDA 的 GPIO 编号，默认 47
    * @param scl_pin SCL 的 GPIO 编号，默认 48
    * @param i2c_bus I2C 总线编号，默认 0
    * @param freq I2C 频率，单位 Hz，默认 100000
    """

   def begin(self):
   """
    * @brief 复位扩展板，并写入对应 SKU 的启动设置
    """

   def set_mode(self, pin, mode):
   """
    * @brief 设置功能引脚的工作模式
    * @param pin 功能引脚常量
    * @param mode ADC、DHT11、DHT22、DS18B20、GPIO_OUT、GPIO_IN、DHT11_HUM 或 DHT22_HUM
    """

   def set_gpio_state(self, pin, state):
   """
    * @brief 设置功能引脚的数字输出电平
    * @param pin 功能引脚常量
    * @param state LOW 或 HIGH
    """

   def get_gpio_state(self, pin):
   """
    * @brief 读取功能引脚的数字输入电平
    * @param pin 功能引脚常量
    * @return 引脚电平，0 或 1
    """

   def get_adc_value(self, pin):
   """
    * @brief 读取功能引脚的模拟值
    * @param pin 功能引脚常量
    * @return 0 到 4095 的 ADC 值，读取失败时返回失败值
    """

   def get_battery(self):
   """
    * @brief 读取电池电量寄存器
    * @return 电池电量字节
    """

   def get_dht_value(self, pin):
   """
    * @brief 读取 DHT 温度和湿度
    * @param pin 功能引脚常量
    * @return 包含温度、湿度和状态的 DHTData
    """

   def get_dht_temperature(self, pin):
   """
    * @brief 读取 DHT 温度
    * @param pin 功能引脚常量
    * @return 摄氏温度
    """

   def get_dht_humidity(self, pin):
   """
    * @brief 读取 DHT 湿度
    * @param pin 功能引脚常量
    * @return 相对湿度，单位为百分比
    """

   def get_18b20_value(self, pin):
   """
    * @brief 读取 DS18B20 温度
    * @param pin 功能引脚常量
    * @return 摄氏温度
    """

   def get_value(self, pin, mode):
   """
    * @brief 按模式读取引脚数值
    * @param pin 功能引脚常量
    * @param mode ADC、GPIO_IN、DHT11、DHT22、DHT11_HUM、DHT22_HUM 或 DS18B20
    * @return 所选模式对应的读数
    """

   def set_servo_angle(self, servo, angle):
   """
    * @brief 设置 180 度舵机角度
    * @param servo 当前 SKU 的舵机常量
    * @param angle 目标角度，范围 0 到 180
    """

   def set_servo360(self, servo, direction, speed):
   """
    * @brief 设置连续旋转舵机的方向和速度
    * @param servo 当前 SKU 的舵机常量
    * @param direction FORWARD、BACKWARD 或 STOP
    * @param speed 速度，范围 0 到 100
    """

   def set_servo_position(self, servo, angle):
   """
    * @brief 设置 MBT0044 上 360 度位置舵机的角度
    * @param servo S1 到 S4
    * @param angle 目标角度，范围 0 到 360
    """

   def stop_servo360(self, servo):
   """
    * @brief 停止 MBT0044 上的连续旋转舵机
    * @param servo S1 到 S4
    """

   def set_motor_period(self, period_type, motor_period):
   """
    * @brief 设置电机或舵机组的 PWM 周期
    * @param period_type MOTOR1_2、MOTOR3_4、SERVO0_1 或 SERVO2_5
    * @param motor_period 周期值，范围 0 到 65535
    * @n 适用于 DFR1216 和 DFR1231
    """

   def set_motor_duty(self, motor, duty):
   """
    * @brief 设置一个电机通道的占空比
    * @param motor MOTOR1_A 到 MOTOR4_B
    * @param duty 占空比，范围 0 到 65535
    * @n 适用于 DFR1216 和 DFR1231
    """

   def motor_run(self, motor, speed, direction):
   """
    * @brief 按速度和方向驱动 DFR1231 电机
    * @param motor MOTOR1 到 MOTOR4，或 MOTOR_ALL
    * @param speed 电机速度，范围 0 到 255
    * @param direction 0 驱动 A 通道，1 驱动 B 通道
    """

   def control_motor(self, motor, direction, speed):
   """
    * @brief 驱动 MBT0044 上的一个电机或全部电机
    * @param motor MOTOR1 到 MOTOR4，或 MOTOR_ALL
    * @param direction MOTOR_FORWARD 或 MOTOR_BACKWARD
    * @param speed 电机速度，范围 0 到 255
    """

   def stop_motor(self, motor):
   """
    * @brief 停止 MBT0044 上的一个电机或全部电机
    * @param motor MOTOR1 到 MOTOR4，或 MOTOR_ALL
    """

   def get_sr04_distance(self):
   """
    * @brief 测量超声波距离
    * @return 距离，单位为厘米。测量未完成时返回 -1
    * @n 适用于 DFR1216 和 DFR1231
    """

   def send_ir(self, data):
   """
    * @brief 发送 32 位红外码
    * @param data 要发送的红外码
    * @return 写入成功时返回 0
    * @n 适用于 DFR1216 和 DFR1231
    """

   def get_ir_data(self):
   """
    * @brief 读取接收到的红外码
    * @return 32 位红外码。没有数据时返回 0
    * @n 适用于 DFR1216 和 DFR1231
    """

   def set_bright(self, brightness):
   """
    * @brief 设置 WS2812 亮度
    * @param brightness 亮度，范围 0 到 255
    * @n 适用于 DFR1216 和 DFR1231
    """

   def get_bright(self):
   """
    * @brief 读取 WS2812 亮度
    * @return 亮度，范围 0 到 255
    * @n 适用于 DFR1216 和 DFR1231
    """

   def set_ws2812(self, num, color):
   """
    * @brief 设置一颗 WS2812 的颜色，并保持另一颗的颜色
    * @param num RGB0 或 RGB1
    * @param color 颜色值 0xRRGGBB
    * @n 适用于 DFR1216 和 DFR1231
    """

   def get_version(self):
   """
    * @brief 读取 MBT0044 版本寄存器
    * @return 版本字节。扩展板正常响应时返回 0x10
    """
```

## 示例

### DFR1216 示例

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

### DFR1231 示例

`examples/dfr1231` 覆盖舵机控制、C 接口读取，以及 C 接口高低电平输出。

- `set_servo.py` 设置 180 度舵机角度。
- `set_servo360.py` 驱动 360 度连续旋转舵机。
- `set_gpio.py` 将 C 接口设为高电平或低电平。
- `get_adc.py` 读取 C 接口模拟值。
- `get_gpio.py` 读取 C 接口数字值。
- `get_dht.py` 读取 DHT 温度和湿度。
- `get_18b20.py` 读取 DS18B20 温度。

### MBT0044 示例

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

## 兼容性

MCU | Work Well | Work Wrong | Untested | Remarks
------------------ | :----------: | :----------: | :---------: | -----
UNIHIKER K10 | √ | | | MicroPython

## 历史

- 2026/12/14 - 1.0.0 版本

## 创作者

Written by tangjie(jie.tang@dfrobot.com), 2026. (Welcome to our [website](https://www.dfrobot.com.cn/))
