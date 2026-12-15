# -*- coding: utf-8 -*-
'''!
  @file set_motor.py
  @brief Set motor period and duty on the DFR1216 expansion board.
  @copyright Copyright (c) 2026 DFRobot Co.Ltd (http://www.dfrobot.com)
  @license The MIT License (MIT)
  @author tangjie(jie.tang@dfrobot.com)
  @version V1.0.0
  @date 2026-12-14
  @url https://github.com/DFRobot/DFRobot_UnihikerExpansion_K10
'''
import sys
import time

for _path in (".", "..", "../..", "/", "/lib", "/sd", "/sd/lib", "lib", "k10_extension_library", "/k10_extension_library", "/sd/k10_extension_library"):
    if _path not in sys.path:
        sys.path.append(_path)
try:
    from DFRobot_UnihikerExpansion_K10 import DFRobot_UnihikerExpansion_K10
except ImportError:
    raise ImportError("Copy DFRobot_UnihikerExpansion_K10.py to /, /lib, /sd, or /k10_extension_library")


def main():
    board = DFRobot_UnihikerExpansion_K10("DFR1216")
    board.set_motor_period(board.MOTOR1_2, 255)
    board.set_motor_period(board.MOTOR3_4, 255)
    while True:
        board.set_motor_duty(board.MOTOR1_A, 255)
        board.set_motor_duty(board.MOTOR1_B, 0)
        time.sleep(1)
        board.set_motor_duty(board.MOTOR1_A, 0)
        board.set_motor_duty(board.MOTOR1_B, 255)
        time.sleep(1)


if __name__ == "__main__":
    main()
