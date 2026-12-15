# -*- coding: utf-8 -*-
'''!
  @file get_dht.py
  @brief Read DHT11 temperature and humidity on the MBT0044 expansion board.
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
    board = DFRobot_UnihikerExpansion_K10("MBT0044")
    board.set_mode(board.C0, board.DHT11)
    while True:
        data = board.get_dht_value(board.C0)
        if data.state == board.DATA_ENABLE:
            print(data.temperature, data.humidity)
        print(board.get_dht_temperature(board.C0), board.get_dht_humidity(board.C0))
        time.sleep(1)


if __name__ == "__main__":
    main()
