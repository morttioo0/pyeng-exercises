# -*- coding: utf-8 -*-
"""
Задание 15.4

Создать функцию get_ints_without_description, которая ожидает как аргумент
имя файла, в котором находится конфигурация устройства.

Функция должна обрабатывать конфигурацию и возвращать список имен интерфейсов,
на которых нет описания (команды description).

Пример итогового списка:
["Loopback0", "Tunnel0", "Ethernet0/1", "Ethernet0/3.100", "Ethernet1/0"]

Пример интерфейса с описанием:
interface Ethernet0/2
 description To P_r9 Ethernet0/2
 ip address 10.0.19.1 255.255.255.0
 mpls traffic-eng tunnels
 ip rsvp bandwidth

Интерфейс без описания:
interface Loopback0
 ip address 10.1.1.1 255.255.255.255

Проверить работу функции на примере файла config_r1.txt.
"""
import re


def get_ints_without_description(filename):
    interface_re = re.compile(r"^interface[ \t]+(\S+)")
    description_re = re.compile(r"^[ \t]+description(?:[ \t]+|$)")

    result = []
    current_interface = None
    has_description = False

    with open(filename) as file:
        for line in file:
            interface_match = interface_re.match(line)

            if interface_match:
                if current_interface is not None and not has_description:
                    result.append(current_interface)

                current_interface = interface_match.group(1)
                has_description = False
                continue

            if current_interface is None:
                continue

            if description_re.match(line):
                has_description = True

            elif line.strip() and not line[0].isspace():
                if not has_description:
                    result.append(current_interface)

                current_interface = None
                has_description = False

    if current_interface is not None and not has_description:
        result.append(current_interface)

    return result
