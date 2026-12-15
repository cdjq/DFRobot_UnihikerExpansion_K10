# DFRobot_UnihikerExpansion_K10

- [中文版](./README_CN.md)

MicroPython library for UNIHIKER K10 expansion boards.

Repository: https://github.com/DFRobot/DFRobot_UnihikerExpansion_K10

## Boards

| SKU | Board |
| --- | --- |
| `DFR1216` | Multi Function Expansion Board for UNIHIKER K10 |
| `DFR1231` | IO Extender for UNIHIKER |
| `MBT0044` | Building Block Expansion Board for micro:bit and UNIHIKER K10 |

## Installation

Copy `DFRobot_UnihikerExpansion_K10.py` to the K10 filesystem root `/`, or to `/lib`, `/sd`, or `/k10_extension_library`. Then run an example from the folder that matches the connected board SKU. The example searches those directories for the library.

## Construction

```python
from DFRobot_UnihikerExpansion_K10 import DFRobot_UnihikerExpansion_K10

board = DFRobot_UnihikerExpansion_K10("DFR1216")
```

Pass `"DFR1216"`, `"DFR1231"`, or `"MBT0044"`. A method called on the wrong SKU raises `ValueError`.

The default I2C address is `0x33`. The default K10 pins are SDA GPIO47 and SCL GPIO48.

## Methods

- `begin()` initializes the board. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_battery()` returns the battery register byte. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `set_mode(pin, mode)` sets a function pin mode. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `set_gpio_state(pin, state)` writes `LOW` or `HIGH`. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_gpio_state(pin)` reads a digital input. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_adc_value(pin)` reads an analog value. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_dht_value(pin)` returns DHT temperature, humidity, and state. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_dht_temperature(pin)` returns DHT temperature. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_dht_humidity(pin)` returns DHT humidity. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_18b20_value(pin)` returns DS18B20 temperature. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `get_value(pin, mode)` returns the reading selected by mode. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `set_servo_angle(servo, angle)` sets a 180 degree servo. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `set_servo360(servo, direction, speed)` sets a continuous rotation servo. Available on `DFR1216`, `DFR1231`, and `MBT0044`.
- `set_motor_period(period_type, motor_period)` sets a PWM period. Available on `DFR1216` and `DFR1231`.
- `set_motor_duty(motor, duty)` sets a motor channel duty. Available on `DFR1216` and `DFR1231`.
- `motor_run(motor, speed, direction)` drives a motor by speed and direction. Available on `DFR1231`.
- `get_sr04_distance()` returns ultrasonic distance in centimeters. Available on `DFR1216` and `DFR1231`.
- `send_ir(data)` sends a 32-bit infrared code. Available on `DFR1216` and `DFR1231`.
- `get_ir_data()` returns the received infrared code. Available on `DFR1216` and `DFR1231`.
- `set_bright(brightness)` sets WS2812 brightness. Available on `DFR1216` and `DFR1231`.
- `get_bright()` returns WS2812 brightness. Available on `DFR1216` and `DFR1231`.
- `set_ws2812(num, color)` sets `RGB0` or `RGB1`. Available on `DFR1216` and `DFR1231`.
- `control_motor(motor, direction, speed)` drives one motor or all motors. Available on `MBT0044`.
- `stop_motor(motor)` stops one motor or all motors. Available on `MBT0044`.
- `set_servo_position(servo, angle)` sets a 360 degree positional servo. Available on `MBT0044`.
- `stop_servo360(servo)` stops a continuous rotation servo. Available on `MBT0044`.
- `get_version()` returns the version register byte. Available on `MBT0044`.

## DFR1216 examples

`examples/dfr1216` covers motors, servos, function pins, infrared, ultrasonic distance, and WS2812.

- `set_motor.py` sets motor period and duty.
- `set_servo.py` sets a 180 degree servo angle.
- `set_servo360.py` drives a 360 degree continuous rotation servo.
- `set_gpio.py` toggles a digital output.
- `set_ws2812.py` sets WS2812 colors.
- `get_adc.py` reads an analog value.
- `get_gpio.py` reads a digital input.
- `get_dht.py` reads DHT11 temperature and humidity.
- `get_18b20.py` reads DS18B20 temperature.
- `get_value.py` reads a function pin value by mode.
- `get_battery.py` reads the battery level.
- `get_sr04.py` reads ultrasonic distance.
- `get_IR.py` reads infrared data.
- `send_IR.py` sends infrared data.

## DFR1231 examples

`examples/dfr1231` covers servo control, C interface readings, and C interface output level.

- `set_servo.py` sets a 180 degree servo angle.
- `set_servo360.py` drives a 360 degree continuous rotation servo.
- `set_gpio.py` sets a C interface high or low.
- `get_adc.py` reads the analog value of a C interface.
- `get_gpio.py` reads the digital value of a C interface.
- `get_dht.py` reads DHT temperature and humidity.
- `get_18b20.py` reads DS18B20 temperature.

## MBT0044 examples

`examples/mbt0044` covers motors, servos, function pins, battery, and version.

- `control_motor.py` drives and stops motors.
- `set_servo.py` sets a 180 degree servo angle.
- `set_servo360.py` drives and stops a continuous rotation servo.
- `set_servo_position.py` sets a 360 degree positional servo angle.
- `set_gpio.py` toggles a digital output.
- `get_adc.py` reads an analog value.
- `get_gpio.py` reads a digital input.
- `get_dht.py` reads DHT11 temperature and humidity on `C0`.
- `get_18b20.py` reads DS18B20 temperature.
- `get_value.py` reads a function pin value by mode.
- `get_battery.py` reads the battery level.
- `get_version.py` reads the version register.

## Pin ranges

| SKU | Function pins | Servos |
| --- | --- | --- |
| `DFR1216` | `C0` to `C5` | `SERVO0` to `SERVO5` |
| `DFR1231` | `C0` to `C3` | `SERVO0` to `SERVO3` |
| `MBT0044` | `C0` to `C2` | `S1` to `S4` |

## History

- 2026-12-14 - Version 1.0.0 released.

## Credits

Written by tangjie(jie.tang@dfrobot.com), 2026. (Welcome to our [website](https://www.dfrobot.com/))
