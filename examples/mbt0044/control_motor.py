# -*- coding: utf-8 -*-
'''!
  @file control_motor.py
  @brief Drive and stop motors on the MBT0044 expansion board.
  @copyright Copyright (c) 2026 DFRobot Co.Ltd (http://www.dfrobot.com)
  @license The MIT License (MIT)
  @author tangjie(jie.tang@dfrobot.com)
  @version V1.0.0
  @date 2026-12-14
  @url https://github.com/DFRobot/DFRobot_UnihikerExpansion_K10
'''
import sys
import time

_SEP = chr(92)


def _parent(path):
    path = path.rstrip("/")
    path = path.rstrip(_SEP)
    index = max(path.rfind("/"), path.rfind(_SEP))
    if index < 0:
        return ""
    if index == 0:
        return "/"
    return path[:index]


def _add_path(path):
    if path and path not in sys.path:
        sys.path.append(path)


def _load_library():
    try:
        from DFRobot_UnihikerExpansion_K10 import DFRobot_UnihikerExpansion_K10
        return DFRobot_UnihikerExpansion_K10
    except ImportError:
        pass
    for path in ("/", "/lib"):
        _add_path(path)
    try:
        script = __file__
    except NameError:
        script = ""
    if script:
        folder = _parent(script)
        _add_path(folder)
        _add_path(_parent(_parent(folder)))
    else:
        _add_path("../..")
    try:
        from DFRobot_UnihikerExpansion_K10 import DFRobot_UnihikerExpansion_K10
        return DFRobot_UnihikerExpansion_K10
    except ImportError:
        raise ImportError("Copy DFRobot_UnihikerExpansion_K10.py to /, /lib, the example folder, or keep it in the library folder")


DFRobot_UnihikerExpansion_K10 = _load_library()


def main():
    board = DFRobot_UnihikerExpansion_K10("MBT0044")
    while True:
        board.control_motor(board.MOTOR1, board.MOTOR_FORWARD, 128)
        time.sleep(1)
        board.stop_motor(board.MOTOR1)
        time.sleep(0.5)
        board.control_motor(board.MOTOR_ALL, board.MOTOR_BACKWARD, 128)
        time.sleep(1)
        board.stop_motor(board.MOTOR_ALL)
        time.sleep(0.5)


if __name__ == "__main__":
    main()
