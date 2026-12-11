# -*- coding: utf-8 -*-
"""
Задание 15.5

Создать функцию generate_description_from_cdp, которая ожидает как аргумент
имя файла, в котором находится вывод команды show cdp neighbors.

Функция должна обрабатывать вывод команды show cdp neighbors и генерировать
на основании вывода команды описание для интерфейсов.

Например, если у R1 такой вывод команды:
R1>show cdp neighbors
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW1              Eth 0/0           140          S I      WS-C3750-  Eth 0/1

Для интерфейса Eth 0/0 надо сгенерировать такое описание
description Connected to SW1 port Eth 0/1

Функция должна возвращать словарь, в котором ключи - имена интерфейсов,
а значения - команда задающая описание интерфейса:
'Eth 0/0': 'description Connected to SW1 port Eth 0/1'


Проверить работу функции на файле sh_cdp_n_sw1.txt.
"""
import re


def generate_description_from_cdp(filename):
    regex = re.compile(
        r"^(?P<neighbor>\S+)[ \t]+"
        r"(?P<local_intf>\S+[ \t]+\S+)[ \t]+"
        r"\d+[ \t]+"
        r".+[ \t]+"
        r"(?P<neighbor_intf>\S+[ \t]+\S+)[ \t]*$",
        re.MULTILINE,
    )

    with open(filename) as file:
        output = file.read()

    result = {}

    for match in regex.finditer(output):
        neighbor = match.group("neighbor")
        local_intf = match.group("local_intf")
        neighbor_intf = match.group("neighbor_intf")

        result[local_intf] = (
            f"description Connected to {neighbor} "
            f"port {neighbor_intf}"
        )

    return result
