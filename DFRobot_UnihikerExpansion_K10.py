# -*- coding: utf-8 -*-
'''!
  @file DFRobot_UnihikerExpansion_K10.py
  @brief MicroPython driver for UNIHIKER K10 expansion boards.
  @details Select the board with the SKU string DFR1216, DFR1231, or MBT0044.
  @n The library talks to the expansion board over I2C address 0x33.
  @copyright Copyright (c) 2026 DFRobot Co.Ltd (http://www.dfrobot.com)
  @license The MIT License (MIT)
  @author tangjie(jie.tang@dfrobot.com)
  @version V1.0.0
  @date 2026-12-14
  @url https://github.com/DFRobot/DFRobot_UnihikerExpansion_K10
'''
import time


class DHTData:
    '''!
      @brief Temperature, humidity, and status returned by a DHT reading.
    '''
    def __init__(self, temperature=0.0, humidity=0.0, state=0):
        self.temperature = temperature
        self.humidity = humidity
        self.state = state


class DFRobot_UnihikerExpansion_K10:
    '''!
      @brief Driver for DFR1216, DFR1231, and MBT0044 expansion boards.
      @details Construct the object with the SKU string of the connected board.
    '''

    DFR1216 = "DFR1216"
    DFR1231 = "DFR1231"
    MBT0044 = "MBT0044"

    ## Function pin C0
    C0 = 0
    ## Function pin C1
    C1 = 1
    ## Function pin C2
    C2 = 2
    ## Function pin C3
    C3 = 3
    ## Function pin C4
    C4 = 4
    ## Function pin C5
    C5 = 5

    ## Analog input mode
    ADC = 0
    ## DHT11 sensor mode
    DHT11 = 1
    ## DHT22 sensor mode
    DHT22 = 2
    ## DS18B20 sensor mode
    DS18B20 = 3
    ## Digital output mode
    GPIO_OUT = 4
    ## Digital input mode
    GPIO_IN = 5
    ## DHT11 humidity reading selector
    DHT11_HUM = 6
    ## DHT22 humidity reading selector
    DHT22_HUM = 7

    ## Digital low level
    LOW = 0
    ## Digital high level
    HIGH = 1

    ## Motor 1 forward channel
    MOTOR1_A = 0
    ## Motor 1 reverse channel
    MOTOR1_B = 1
    ## Motor 2 forward channel
    MOTOR2_A = 2
    ## Motor 2 reverse channel
    MOTOR2_B = 3
    ## Motor 3 forward channel
    MOTOR3_A = 4
    ## Motor 3 reverse channel
    MOTOR3_B = 5
    ## Motor 4 forward channel
    MOTOR4_A = 6
    ## Motor 4 reverse channel
    MOTOR4_B = 7
    ## Motor 1 selector
    MOTOR1 = 1
    ## Motor 2 selector
    MOTOR2 = 2
    ## Motor 3 selector
    MOTOR3 = 3
    ## Motor 4 selector
    MOTOR4 = 4
    ## All motors selector
    MOTOR_ALL = 5

    ## Motor group 1 and 2 period
    MOTOR1_2 = 0
    ## Motor group 3 and 4 period
    MOTOR3_4 = 1
    ## Servo group 0 and 1 period
    SERVO0_1 = 2
    ## Servo group 2 to 5 period
    SERVO2_5 = 3

    ## Servo channel 0
    SERVO0 = 0
    ## Servo channel 1
    SERVO1 = 1
    ## Servo channel 2
    SERVO2 = 2
    ## Servo channel 3
    SERVO3 = 3
    ## Servo channel 4
    SERVO4 = 4
    ## Servo channel 5
    SERVO5 = 5
    ## MBT0044 servo port S1
    S1 = 1
    ## MBT0044 servo port S2
    S2 = 2
    ## MBT0044 servo port S3
    S3 = 3
    ## MBT0044 servo port S4
    S4 = 4

    ## Continuous servo forward direction
    FORWARD = 0
    ## Continuous servo backward direction
    BACKWARD = 1
    ## Continuous servo stop
    STOP = 2
    ## Motor forward direction
    MOTOR_FORWARD = 0
    ## Motor backward direction
    MOTOR_BACKWARD = 1

    ## First WS2812 LED
    RGB0 = 0
    ## Second WS2812 LED
    RGB1 = 1

    ## Sensor data is ready
    DATA_ENABLE = 0x01
    ## Sensor data is not ready
    DATA_DISABLE = 0x00
    ## Pin mode does not match the requested reading
    MODE_ERROR = 0x02

    ## Motor 1 and 2 PWM period register
    _I2C_MOTOR12_PERIOD_H = 0x00
    ## Motor 3 and 4 PWM period register
    _I2C_MOTOR34_PERIOD_H = 0x02
    ## Motor 1 forward duty register
    _I2C_MOTOR1_Z_DUTY_H = 0x04
    ## Servo 0 and 1 PWM period register
    _I2C_SERVO01_PERIOD_H = 0x14
    ## Servo 2 to 5 PWM period register
    _I2C_SERVO25_PERIOD_H = 0x16
    ## Servo 0 duty register
    _I2C_SERVO0_DUTY_H = 0x18
    ## Infrared transmit state register
    _I2C_IR_S_STATE = 0x24
    ## Ultrasonic state register
    _I2C_SR04_STATE = 0x29
    ## Function pin C0 mode register
    _I2C_IO_MODE_C0 = 0x2C
    ## Function pin C0 output register
    _I2C_W_C0 = 0x39
    ## Function pin C0 input register
    _I2C_R_C0 = 0x3F
    ## Function pin C0 ADC register
    _I2C_ADC_C0_S = 0x45
    ## Function pin C0 DHT register
    _I2C_DHT_C0_S = 0x57
    ## Function pin C0 DS18B20 register
    _I2C_18B20_C0_S = 0x75
    ## Battery level register
    _I2C_BATTERY = 0x87
    ## Infrared receive state register
    _I2C_IR_R_STATE = 0x88
    ## WS2812 state register
    _I2C_WS2812_STATE = 0x90
    ## WS2812 brightness register
    _I2C_WS2812_BRIGHT = 0x91
    ## WS2812 RGB0 color register
    _I2C_WS2812_R0 = 0x92
    ## Sensor reset register
    _I2C_RESET_SENSOR = 0xA0
    ## Board version register
    _I2C_VERSION = 0xF0

    _ERROR_COUNT = 5
    _SR04_COLLECT = 0x01
    _SR04_COMPLETE = 0x02

    def __init__(self, sku, i2c=None, i2c_addr=0x33, sda_pin=47, scl_pin=48, i2c_bus=0, freq=100000):
        '''!
          @brief Create the expansion board driver.
          @param sku Board SKU string: DFR1216, DFR1231, or MBT0044.
          @param i2c Existing I2C object. When omitted, the K10 bus is created.
          @param i2c_addr I2C address, default 0x33.
          @param sda_pin SDA GPIO number, default 47.
          @param scl_pin SCL GPIO number, default 48.
          @param i2c_bus I2C bus number, default 0.
          @param freq I2C frequency in Hz, default 100000.
        '''
        if sku not in (self.DFR1216, self.DFR1231, self.MBT0044):
            raise ValueError("SKU must be DFR1216, DFR1231, or MBT0044")
        self.sku = sku
        self.i2c_addr = i2c_addr
        self._dht_mode = self.DHT11
        if i2c is None:
            from machine import I2C, Pin
            self.i2c = I2C(i2c_bus, scl=Pin(scl_pin), sda=Pin(sda_pin), freq=freq)
        else:
            self.i2c = i2c
        self.begin()

    def begin(self):
        '''!
          @brief Reset the expansion board and apply SKU-specific startup settings.
        '''
        self._write_regs(self._I2C_RESET_SENSOR, [self.DATA_ENABLE])
        time.sleep(0.5)
        if self.sku == self.MBT0044:
            self._write_regs(self._I2C_MOTOR12_PERIOD_H, [0x00, 0xFF])
            self._write_regs(self._I2C_MOTOR34_PERIOD_H, [0x00, 0xFF])
            time.sleep(0.5)

    def _read_regs(self, reg_addr, length):
        '''!
          @brief Read bytes from a register, retrying after I2C errors.
          @param reg_addr Register start address.
          @param length Number of bytes to read.
          @return Bytes read from the register.
        '''
        last_error = None
        for _ in range(self._ERROR_COUNT):
            try:
                return self.i2c.readfrom_mem(self.i2c_addr, reg_addr, length)
            except OSError as error:
                last_error = error
                time.sleep(0.1)
        raise RuntimeError("Device communication failure") from last_error

    def _write_regs(self, reg_addr, data):
        '''!
          @brief Write bytes to a register, retrying after I2C errors.
          @param reg_addr Target register address.
          @param data Bytes to write.
        '''
        if isinstance(data, int):
            data = [data]
        buf = bytearray([reg_addr] + list(data))
        last_error = None
        for _ in range(self._ERROR_COUNT):
            try:
                self.i2c.writeto(self.i2c_addr, buf)
                return
            except OSError as error:
                last_error = error
                time.sleep(0.1)
        raise RuntimeError("Device communication failure") from last_error

    def _require_sku(self, allowed):
        '''!
          @brief Reject a method that the current SKU does not support.
          @param allowed Tuple of SKU strings that support the method.
        '''
        if self.sku not in allowed:
            raise ValueError("%s does not support this method; supported SKU: %s" % (self.sku, ", ".join(allowed)))

    def _require_pin(self, pin):
        '''!
          @brief Reject a function pin outside the current board range.
          @param pin Function pin constant.
        '''
        if self.sku == self.DFR1216:
            valid = (self.C0, self.C1, self.C2, self.C3, self.C4, self.C5)
        elif self.sku == self.DFR1231:
            valid = (self.C0, self.C1, self.C2, self.C3)
        else:
            valid = (self.C0, self.C1, self.C2)
        if pin not in valid:
            raise ValueError("Pin %s is not available on %s" % (pin, self.sku))

    def _require_servo(self, servo):
        '''!
          @brief Reject a servo outside the current board range.
          @param servo Servo constant.
        '''
        if self.sku == self.DFR1216:
            valid = (self.SERVO0, self.SERVO1, self.SERVO2, self.SERVO3, self.SERVO4, self.SERVO5)
        elif self.sku == self.DFR1231:
            valid = (self.SERVO0, self.SERVO1, self.SERVO2, self.SERVO3)
        else:
            valid = (self.S1, self.S2, self.S3, self.S4)
        if servo not in valid:
            raise ValueError("Servo %s is not available on %s" % (servo, self.sku))

    def set_mode(self, pin, mode):
        '''!
          @brief Set the working mode of a function pin.
          @param pin Function pin constant.
          @param mode ADC, DHT11, DHT22, DS18B20, GPIO_OUT, GPIO_IN, DHT11_HUM, or DHT22_HUM.
        '''
        self._require_pin(pin)
        if mode == self.DHT11_HUM:
            mode_value = self.DHT11
        elif mode == self.DHT22_HUM:
            mode_value = self.DHT22
        elif mode in (self.ADC, self.DHT11, self.DHT22, self.DS18B20, self.GPIO_OUT, self.GPIO_IN):
            mode_value = mode
        else:
            raise ValueError("Invalid pin mode")
        if mode_value in (self.DHT11, self.DHT22):
            self._dht_mode = mode_value
        self._write_regs(self._I2C_IO_MODE_C0 + pin, [mode_value])
        time.sleep(0.03)

    def set_gpio_state(self, pin, state):
        '''!
          @brief Set the digital output level of a function pin.
          @param pin Function pin constant.
          @param state LOW or HIGH.
        '''
        self._require_pin(pin)
        if state not in (self.LOW, self.HIGH):
            raise ValueError("GPIO state must be LOW or HIGH")
        if self.sku == self.DFR1231:
            self.set_mode(pin, self.GPIO_OUT)
        self._write_regs(self._I2C_W_C0 + pin, [state])
        time.sleep(0.02)
        if self.sku == self.DFR1231 and self._read_regs(self._I2C_R_C0 + pin, 1)[0] != state:
            opposite = self.LOW if state == self.HIGH else self.HIGH
            self._write_regs(self._I2C_W_C0 + pin, [opposite])
            time.sleep(0.02)
            self._write_regs(self._I2C_W_C0 + pin, [state])
            time.sleep(0.02)

    def get_gpio_state(self, pin):
        '''!
          @brief Read the digital input level of a function pin.
          @param pin Function pin constant.
          @return Pin level, 0 or 1.
        '''
        self._require_pin(pin)
        return self._read_regs(self._I2C_R_C0 + pin, 1)[0]

    def get_adc_value(self, pin):
        '''!
          @brief Read the analog value of a function pin.
          @param pin Function pin constant.
          @return ADC value from 0 to 4095, or a failure value.
        '''
        self._require_pin(pin)
        data = self._read_regs(self._I2C_ADC_C0_S + pin * 3, 3)
        if data[0] == self.MODE_ERROR:
            return 0xFFFF
        if data[0] != self.DATA_ENABLE:
            if self.sku == self.MBT0044:
                return 0xFFFF
            return -1
        adc_value = (data[1] << 8) | data[2]
        if adc_value > 3900:
            return 4095
        if adc_value < 40:
            return 0
        return adc_value

    def get_battery(self):
        '''!
          @brief Read the battery level register.
          @return Battery level byte.
        '''
        return self._read_regs(self._I2C_BATTERY, 1)[0]

    def control_motor(self, motor, direction, speed):
        '''!
          @brief Drive one motor or all motors on MBT0044.
          @param motor MOTOR1 through MOTOR4, or MOTOR_ALL.
          @param direction MOTOR_FORWARD or MOTOR_BACKWARD.
          @param speed Motor speed from 0 to 255.
        '''
        self._require_sku((self.MBT0044,))
        if direction not in (self.MOTOR_FORWARD, self.MOTOR_BACKWARD):
            raise ValueError("Direction must be MOTOR_FORWARD or MOTOR_BACKWARD")
        if speed < 0:
            speed = 0
        if speed > 255:
            speed = 255
        if direction == self.MOTOR_FORWARD:
            frame = [0x00, speed, 0x00, 0x00]
        else:
            frame = [0x00, 0x00, 0x00, speed]
        if motor == self.MOTOR_ALL:
            payload = []
            for _ in range(4):
                payload.extend(frame)
            self._write_regs(self._I2C_MOTOR1_Z_DUTY_H, payload)
            return
        if motor not in (self.MOTOR1, self.MOTOR2, self.MOTOR3, self.MOTOR4):
            raise ValueError("Motor must be MOTOR1 through MOTOR4, or MOTOR_ALL")
        self._write_regs(self._I2C_MOTOR1_Z_DUTY_H + (motor - 1) * 4, frame)

    def get_dht_value(self, pin):
        '''!
          @brief Read DHT temperature and humidity.
          @param pin Function pin constant.
          @return DHTData with temperature, humidity, and state.
        '''
        self._require_pin(pin)
        if self.sku == self.DFR1231:
            mode = self._read_regs(self._I2C_IO_MODE_C0 + pin, 1)[0]
            if mode not in (self.DHT11, self.DHT22):
                self.set_mode(pin, self._dht_mode)
                time.sleep(0.4)
        reg = self._I2C_DHT_C0_S + pin * 5
        data_out = DHTData()
        self._write_regs(reg, [self.DATA_ENABLE])
        time.sleep(0.03)
        data = self._read_regs(reg, 5)
        if data[0] == self.DATA_ENABLE:
            sign = -1.0 if (data[1] & 0x80) else 1.0
            data_out.temperature = ((data[1] & 0x7F) + data[2] * 0.01) * sign
            data_out.humidity = data[3] + data[4] * 0.01
            data_out.state = data[0]
        elif data[0] == self.MODE_ERROR:
            data_out.state = self.MODE_ERROR
        return data_out

    def get_dht_temperature(self, pin):
        '''!
          @brief Read DHT temperature.
          @param pin Function pin constant.
          @return Temperature in Celsius.
        '''
        return self.get_dht_value(pin).temperature

    def get_dht_humidity(self, pin):
        '''!
          @brief Read DHT humidity.
          @param pin Function pin constant.
          @return Relative humidity in percent.
        '''
        return self.get_dht_value(pin).humidity

    def get_18b20_value(self, pin):
        '''!
          @brief Read DS18B20 temperature.
          @param pin Function pin constant.
          @return Temperature in Celsius.
        '''
        self._require_pin(pin)
        reg = self._I2C_18B20_C0_S + pin * 3
        self._write_regs(reg, [self.DATA_ENABLE])
        if self.sku == self.MBT0044:
            time.sleep(0.10)
        else:
            time.sleep(0.05)
        data = self._read_regs(reg, 3)
        if data[0] != self.DATA_ENABLE:
            return 0.0
        if data[1] == 0xFF and data[2] == 0xFF:
            return 0.0
        sign = -1.0 if (data[1] & 0x80) else 1.0
        raw_temp = ((data[1] & 0x7F) << 8) | data[2]
        return sign * raw_temp / 16.0

    def get_value(self, pin, mode):
        '''!
          @brief Read a pin value selected by mode.
          @param pin Function pin constant.
          @param mode ADC, GPIO_IN, DHT11, DHT22, DHT11_HUM, DHT22_HUM, or DS18B20.
          @return The reading for the selected mode.
        '''
        if mode == self.ADC:
            return self.get_adc_value(pin)
        if mode == self.GPIO_IN:
            return self.get_gpio_state(pin)
        if mode == self.DHT11 or mode == self.DHT22:
            return self.get_dht_temperature(pin)
        if mode == self.DHT11_HUM or mode == self.DHT22_HUM:
            return self.get_dht_humidity(pin)
        if mode == self.DS18B20:
            return self.get_18b20_value(pin)
        raise ValueError("Invalid read mode")

    def _write_servo_pulse(self, servo, period):
        '''!
          @brief Write a servo pulse width.
          @param servo Servo channel index.
          @param period Pulse width value.
        '''
        period = int(period)
        self._write_regs(self._I2C_SERVO0_DUTY_H + servo * 2, [(period >> 8) & 0xFF, period & 0xFF])
        time.sleep(0.02)

    def set_servo_angle(self, servo, angle):
        '''!
          @brief Set a 180 degree servo angle.
          @param servo Servo constant for the current SKU.
          @param angle Target angle from 0 to 180.
        '''
        self._require_servo(servo)
        if angle < 0:
            angle = 0
        if angle > 180:
            angle = 180
        if self.sku == self.MBT0044:
            period = int(round(500 + angle * 11.1))
        else:
            period = 500 + angle * 11
        self._write_servo_pulse(servo, period)

    def set_servo360(self, servo, direction, speed):
        '''!
          @brief Set a continuous rotation servo direction and speed.
          @param servo Servo constant for the current SKU.
          @param direction FORWARD, BACKWARD, or STOP.
          @param speed Speed from 0 to 100.
        '''
        self._require_servo(servo)
        if speed < 0:
            speed = 0
        if speed > 100:
            speed = 100
        if direction == self.FORWARD:
            period = int(1450 - speed * 4.5)
        elif direction == self.BACKWARD:
            period = int(1550 + speed * 4.5)
        elif direction == self.STOP:
            period = 1500
        else:
            raise ValueError("Direction must be FORWARD, BACKWARD, or STOP")
        if speed == 0:
            period = 1500
        self._write_servo_pulse(servo, period)

    def set_servo_position(self, servo, angle):
        '''!
          @brief Set a 360 degree positional servo angle on MBT0044.
          @param servo S1 through S4.
          @param angle Target angle from 0 to 360.
        '''
        self._require_sku((self.MBT0044,))
        self._require_servo(servo)
        if angle < 0:
            angle = 0
        if angle > 360:
            angle = 360
        period = int(round(500 + angle * 5.55))
        self._write_servo_pulse(servo, period)

    def stop_servo360(self, servo):
        '''!
          @brief Stop a continuous rotation servo on MBT0044.
          @param servo S1 through S4.
        '''
        self._require_sku((self.MBT0044,))
        self._require_servo(servo)
        self._write_servo_pulse(servo, 1500)

    def set_motor_period(self, period_type, motor_period):
        '''!
          @brief Set the PWM period of a motor or servo group.
          @param period_type MOTOR1_2, MOTOR3_4, SERVO0_1, or SERVO2_5.
          @param motor_period Period value from 0 to 65535.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        period_map = {
            self.MOTOR1_2: self._I2C_MOTOR12_PERIOD_H,
            self.MOTOR3_4: self._I2C_MOTOR34_PERIOD_H,
            self.SERVO0_1: self._I2C_SERVO01_PERIOD_H,
            self.SERVO2_5: self._I2C_SERVO25_PERIOD_H,
        }
        if period_type not in period_map:
            raise ValueError("Invalid period group")
        if motor_period < 0 or motor_period > 0xFFFF:
            raise ValueError("motor_period out of range")
        self._write_regs(period_map[period_type], [(motor_period >> 8) & 0xFF, motor_period & 0xFF])
        time.sleep(0.02)

    def set_motor_duty(self, motor, duty):
        '''!
          @brief Set the duty cycle of one motor channel.
          @param motor MOTOR1_A through MOTOR4_B.
          @param duty Duty value from 0 to 65535.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        if motor < self.MOTOR1_A or motor > self.MOTOR4_B:
            raise ValueError("Motor channel must be MOTOR1_A through MOTOR4_B")
        if duty < 0 or duty > 0xFFFF:
            raise ValueError("duty out of range")
        self._write_regs(self._I2C_MOTOR1_Z_DUTY_H + motor * 2, [(duty >> 8) & 0xFF, duty & 0xFF])
        time.sleep(0.02)

    def motor_run(self, motor, speed, direction):
        '''!
          @brief Drive a DFR1231 motor by speed and direction.
          @param motor MOTOR1 through MOTOR4, or MOTOR_ALL.
          @param speed Motor speed from 0 to 255.
          @param direction 0 drives channel A, 1 drives channel B.
        '''
        self._require_sku((self.DFR1231,))
        if speed < 0 or speed > 255:
            raise ValueError("speed out of range")
        if direction not in (0, 1):
            raise ValueError("direction must be 0 or 1")
        if motor == self.MOTOR_ALL:
            for channel in range(self.MOTOR1_A, self.MOTOR4_B + 1):
                self.set_motor_duty(channel, 0)
            time.sleep(0.01)
            return
        if motor not in (self.MOTOR1, self.MOTOR2, self.MOTOR3, self.MOTOR4):
            raise ValueError("Motor must be MOTOR1 through MOTOR4, or MOTOR_ALL")
        channel_a = self.MOTOR1_A + (motor - 1) * 2
        channel_b = channel_a + 1
        if direction == 0:
            self.set_motor_duty(channel_a, speed)
            self.set_motor_duty(channel_b, 0)
        else:
            self.set_motor_duty(channel_a, 0)
            self.set_motor_duty(channel_b, speed)
        time.sleep(0.01)

    def stop_motor(self, motor):
        '''!
          @brief Stop one motor or all motors on MBT0044.
          @param motor MOTOR1 through MOTOR4, or MOTOR_ALL.
        '''
        self._require_sku((self.MBT0044,))
        if motor == self.MOTOR_ALL:
            self._write_regs(self._I2C_MOTOR1_Z_DUTY_H, [0x00] * 16)
            return
        if motor not in (self.MOTOR1, self.MOTOR2, self.MOTOR3, self.MOTOR4):
            raise ValueError("Motor must be MOTOR1 through MOTOR4, or MOTOR_ALL")
        self._write_regs(self._I2C_MOTOR1_Z_DUTY_H + (motor - 1) * 4, [0x00, 0x00, 0x00, 0x00])

    def get_sr04_distance(self):
        '''!
          @brief Measure ultrasonic distance.
          @return Distance in centimeters, or -1 when the measurement is not ready.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        self._write_regs(self._I2C_SR04_STATE, [self._SR04_COLLECT])
        time.sleep(0.03)
        data = self._read_regs(self._I2C_SR04_STATE, 3)
        if data[0] == self._SR04_COMPLETE:
            distance = (data[1] << 8) | data[2]
            if distance >= 32768:
                distance -= 65536
            return distance
        return -1

    def send_ir(self, data):
        '''!
          @brief Send a 32-bit infrared code.
          @param data Infrared code to send.
          @return 0 when the write succeeds.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        payload = [
            self.DATA_ENABLE,
            (data >> 24) & 0xFF,
            (data >> 16) & 0xFF,
            (data >> 8) & 0xFF,
            data & 0xFF,
        ]
        self._write_regs(self._I2C_IR_S_STATE, payload)
        time.sleep(0.02)
        return 0

    def get_ir_data(self):
        '''!
          @brief Read the received infrared code.
          @return 32-bit infrared code, or 0 when no data is available.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        data = self._read_regs(self._I2C_IR_R_STATE, 5)
        if data[0] == self.DATA_DISABLE:
            return 0
        return (data[1] << 24) | (data[2] << 16) | (data[3] << 8) | data[4]

    def set_bright(self, brightness):
        '''!
          @brief Set WS2812 brightness.
          @param brightness Brightness from 0 to 255.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        if brightness < 0:
            brightness = 0
        if brightness > 255:
            brightness = 255
        self._write_regs(self._I2C_WS2812_STATE, [self.DATA_ENABLE, brightness])
        time.sleep(0.02)

    def get_bright(self):
        '''!
          @brief Read WS2812 brightness.
          @return Brightness from 0 to 255.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        return self._read_regs(self._I2C_WS2812_BRIGHT, 1)[0]

    def set_ws2812(self, num, color):
        '''!
          @brief Set one WS2812 LED color and keep the other LED color.
          @param num RGB0 or RGB1.
          @param color Color value 0xRRGGBB.
        '''
        self._require_sku((self.DFR1216, self.DFR1231))
        if num not in (self.RGB0, self.RGB1):
            raise ValueError("LED must be RGB0 or RGB1")
        brightness = self.get_bright()
        colors = list(self._read_regs(self._I2C_WS2812_R0, 6))
        rgb = [(color >> 16) & 0xFF, (color >> 8) & 0xFF, color & 0xFF]
        if num == self.RGB0:
            colors[0:3] = rgb
        else:
            colors[3:6] = rgb
        self._write_regs(self._I2C_WS2812_STATE, [self.DATA_ENABLE, brightness] + colors)
        time.sleep(0.02)

    def get_version(self):
        '''!
          @brief Read the MBT0044 version register.
          @return Version byte. A responding board returns 0x10.
        '''
        self._require_sku((self.MBT0044,))
        return self._read_regs(self._I2C_VERSION, 1)[0]
