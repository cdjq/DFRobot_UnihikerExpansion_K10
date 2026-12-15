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

for _path in (".", "..", "../..", "/", "/lib", "/sd", "/sd/lib", "lib", "k10_extension_library", "/k10_extension_library", "/sd/k10_extension_library"):
    if _path not in sys.path:
        sys.path.append(_path)
try:
    from DFRobot_UnihikerExpansion_K10 import DFRobot_UnihikerExpansion_K10
except ImportError:
    raise ImportError("Copy DFRobot_UnihikerExpansion_K10.py to /, /lib, /sd, or /k10_extension_library")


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
