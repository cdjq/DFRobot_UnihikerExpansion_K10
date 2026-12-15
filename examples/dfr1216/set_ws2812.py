# -*- coding: utf-8 -*-
'''!
  @file set_ws2812.py
  @brief Set WS2812 colors on the DFR1216 expansion board.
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
    board = DFRobot_UnihikerExpansion_K10("DFR1216")
    board.set_bright(5)
    colors = (0xFF0000, 0x00FF00, 0x0000FF, 0x000000)
    while True:
        for color in colors:
            board.set_ws2812(board.RGB0, color)
            board.set_ws2812(board.RGB1, color)
            time.sleep(0.5)


if __name__ == "__main__":
    main()
