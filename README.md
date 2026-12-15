# DFRobot_UnihikerExpansion_K10

- [中文版](./README_CN.md)

This is a MicroPython library for UNIHIKER K10 expansion boards. It controls DFR1216, DFR1231, and MBT0044 over I2C address `0x33`, reads function pins, battery, and sensor data, and drives servos, motors, infrared, and WS2812.

![DFR1216](./resources/images/DFR1216.jpg)

![DFR1231](./resources/images/DFR1231.jpg)

![MBT0044](./resources/images/MBT0044.jpg)

## Product Link（[https://www.dfrobot.com](https://www.dfrobot.com/)）

 SKU：DFR1216（[https://www.dfrobot.com/product-2978.html](https://www.dfrobot.com/product-2978.html)）

 SKU：DFR1231（[https://www.dfrobot.com/product-2963.html](https://www.dfrobot.com/product-2963.html)）

 SKU：MBT0044（[https://www.dfrobot.com/product-3021.html](https://www.dfrobot.com/product-3021.html)）

## Table of Contents

* [Summary](#summary)
* [Installation](#installation)
* [Methods](#methods)
* [Examples](#examples)
* [Compatibility](#compatibility)
* [History](#history)
* [Credits](#credits)

## Summary

This library provides a MicroPython driver for UNIHIKER K10 expansion boards. Construct the object with the SKU string `"DFR1216"`, `"DFR1231"`, or `"MBT0044"`. A method called on the wrong SKU raises `ValueError`.

The default I2C address is `0x33`. The default K10 pins are SDA GPIO47 and SCL GPIO48.

| SKU | Board | Function pins | Servos |
| --- | --- | --- | --- |
| `DFR1216` | Multi Function Expansion Board for UNIHIKER K10 | `C0` to `C5` | `SERVO0` to `SERVO5` |
| `DFR1231` | IO Extender for UNIHIKER | `C0` to `C3` | `SERVO0` to `SERVO3` |
| `MBT0044` | Building Block Expansion Board for micro:bit and UNIHIKER K10 | `C0` to `C2` | `S1` to `S4` |

## Installation

To use this library, first download the library file, place it with either method below, then open the examples folder and run the demo that matches the connected board SKU.

1. When using the library file alone, copy `DFRobot_UnihikerExpansion_K10.py` to the device root `/`, to `/lib`, or to the same folder as the example to run.
2. When downloading the whole library and copying it to the device, keep `DFRobot_UnihikerExpansion_K10.py` and the `examples` directory in their original layout. The example imports the library file from that library folder.

The example looks for `DFRobot_UnihikerExpansion_K10.py` on the default import path, then in `/`, `/lib`, the example folder, and the library folder two levels above the example.

## Methods

```python
   class DHTData:
   """
    * @brief Temperature, humidity, and status returned by a DHT reading
    """

   def __init__(self, sku, i2c=None, i2c_addr=0x33, sda_pin=47, scl_pin=48, i2c_bus=0, freq=100000):
   """
    * @brief Create the expansion board driver
    * @param sku Board SKU string: DFR1216, DFR1231, or MBT0044
    * @param i2c Existing I2C object. When omitted, the K10 bus is created
    * @param i2c_addr I2C address, default 0x33
    * @param sda_pin SDA GPIO number, default 47
    * @param scl_pin SCL GPIO number, default 48
    * @param i2c_bus I2C bus number, default 0
    * @param freq I2C frequency in Hz, default 100000
    """

   def begin(self):
   """
    * @brief Reset the expansion board and apply SKU-specific startup settings
    """

   def set_mode(self, pin, mode):
   """
    * @brief Set the working mode of a function pin
    * @param pin Function pin constant
    * @param mode ADC, DHT11, DHT22, DS18B20, GPIO_OUT, GPIO_IN, DHT11_HUM, or DHT22_HUM
    """

   def set_gpio_state(self, pin, state):
   """
    * @brief Set the digital output level of a function pin
    * @param pin Function pin constant
    * @param state LOW or HIGH
    """

   def get_gpio_state(self, pin):
   """
    * @brief Read the digital input level of a function pin
    * @param pin Function pin constant
    * @return Pin level, 0 or 1
    """

   def get_adc_value(self, pin):
   """
    * @brief Read the analog value of a function pin
    * @param pin Function pin constant
    * @return ADC value from 0 to 4095, or a failure value
    """

   def get_battery(self):
   """
    * @brief Read the battery level register
    * @return Battery level byte
    """

   def get_dht_value(self, pin):
   """
    * @brief Read DHT temperature and humidity
    * @param pin Function pin constant
    * @return DHTData with temperature, humidity, and state
    """

   def get_dht_temperature(self, pin):
   """
    * @brief Read DHT temperature
    * @param pin Function pin constant
    * @return Temperature in Celsius
    """

   def get_dht_humidity(self, pin):
   """
    * @brief Read DHT humidity
    * @param pin Function pin constant
    * @return Relative humidity in percent
    """

   def get_18b20_value(self, pin):
   """
    * @brief Read DS18B20 temperature
    * @param pin Function pin constant
    * @return Temperature in Celsius
    """

   def get_value(self, pin, mode):
   """
    * @brief Read a pin value selected by mode
    * @param pin Function pin constant
    * @param mode ADC, GPIO_IN, DHT11, DHT22, DHT11_HUM, DHT22_HUM, or DS18B20
    * @return The reading for the selected mode
    """

   def set_servo_angle(self, servo, angle):
   """
    * @brief Set a 180 degree servo angle
    * @param servo Servo constant for the current SKU
    * @param angle Target angle from 0 to 180
    """

   def set_servo360(self, servo, direction, speed):
   """
    * @brief Set a continuous rotation servo direction and speed
    * @param servo Servo constant for the current SKU
    * @param direction FORWARD, BACKWARD, or STOP
    * @param speed Speed from 0 to 100
    """

   def set_servo_position(self, servo, angle):
   """
    * @brief Set a 360 degree positional servo angle on MBT0044
    * @param servo S1 through S4
    * @param angle Target angle from 0 to 360
    """

   def stop_servo360(self, servo):
   """
    * @brief Stop a continuous rotation servo on MBT0044
    * @param servo S1 through S4
    """

   def set_motor_period(self, period_type, motor_period):
   """
    * @brief Set the PWM period of a motor or servo group
    * @param period_type MOTOR1_2, MOTOR3_4, SERVO0_1, or SERVO2_5
    * @param motor_period Period value from 0 to 65535
    * @n Available on DFR1216 and DFR1231
    """

   def set_motor_duty(self, motor, duty):
   """
    * @brief Set the duty cycle of one motor channel
    * @param motor MOTOR1_A through MOTOR4_B
    * @param duty Duty value from 0 to 65535
    * @n Available on DFR1216 and DFR1231
    """

   def motor_run(self, motor, speed, direction):
   """
    * @brief Drive a DFR1231 motor by speed and direction
    * @param motor MOTOR1 through MOTOR4, or MOTOR_ALL
    * @param speed Motor speed from 0 to 255
    * @param direction 0 drives channel A, 1 drives channel B
    """

   def control_motor(self, motor, direction, speed):
   """
    * @brief Drive one motor or all motors on MBT0044
    * @param motor MOTOR1 through MOTOR4, or MOTOR_ALL
    * @param direction MOTOR_FORWARD or MOTOR_BACKWARD
    * @param speed Motor speed from 0 to 255
    """

   def stop_motor(self, motor):
   """
    * @brief Stop one motor or all motors on MBT0044
    * @param motor MOTOR1 through MOTOR4, or MOTOR_ALL
    """

   def get_sr04_distance(self):
   """
    * @brief Measure ultrasonic distance
    * @return Distance in centimeters, or -1 when the measurement is not ready
    * @n Available on DFR1216 and DFR1231
    """

   def send_ir(self, data):
   """
    * @brief Send a 32-bit infrared code
    * @param data Infrared code to send
    * @return 0 when the write succeeds
    * @n Available on DFR1216 and DFR1231
    """

   def get_ir_data(self):
   """
    * @brief Read the received infrared code
    * @return 32-bit infrared code, or 0 when no data is available
    * @n Available on DFR1216 and DFR1231
    """

   def set_bright(self, brightness):
   """
    * @brief Set WS2812 brightness
    * @param brightness Brightness from 0 to 255
    * @n Available on DFR1216 and DFR1231
    """

   def get_bright(self):
   """
    * @brief Read WS2812 brightness
    * @return Brightness from 0 to 255
    * @n Available on DFR1216 and DFR1231
    """

   def set_ws2812(self, num, color):
   """
    * @brief Set one WS2812 LED color and keep the other LED color
    * @param num RGB0 or RGB1
    * @param color Color value 0xRRGGBB
    * @n Available on DFR1216 and DFR1231
    """

   def get_version(self):
   """
    * @brief Read the MBT0044 version register
    * @return Version byte. A responding board returns 0x10
    """
```

## Examples

### DFR1216 examples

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

### DFR1231 examples

`examples/dfr1231` covers servo control, C interface readings, and C interface output level.

- `set_servo.py` sets a 180 degree servo angle.
- `set_servo360.py` drives a 360 degree continuous rotation servo.
- `set_gpio.py` sets a C interface high or low.
- `get_adc.py` reads the analog value of a C interface.
- `get_gpio.py` reads the digital value of a C interface.
- `get_dht.py` reads DHT temperature and humidity.
- `get_18b20.py` reads DS18B20 temperature.

### MBT0044 examples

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

## Compatibility

MCU | Work Well | Work Wrong | Untested | Remarks
------------------ | :----------: | :----------: | :---------: | -----
UNIHIKER K10 | √ | | | MicroPython

## History

- 2026/12/14 - 1.0.0 version

## Credits

Written by tangjie(jie.tang@dfrobot.com), 2026. (Welcome to our [website](https://www.dfrobot.com/))
