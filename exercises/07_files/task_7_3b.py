# -*- coding: utf-8 -*-
"""
Задание 7.3b

Сделать копию скрипта задания 7.3a.

Переделать скрипт:
- Запросить у пользователя ввод номера VLAN.
- Выводить информацию только по указанному VLAN.

Пример работы скрипта:

Enter VLAN number: 10
10       0a1b.1c80.7000      Gi0/4
10       01ab.c5d0.70d0      Gi0/8

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""
vlan_number = int(input("Enter VLAN number: "))

cam_table = []

with open("CAM_table.txt") as file:
    for line in file:
        data = line.split()

        if len(data) == 4 and data[2] == "DYNAMIC":
            entry = [int(data[0]), data[1], data[3]]
            cam_table.append(entry)

cam_table.sort()

for vlan, mac, interface in cam_table:
    if vlan == vlan_number:
        print("{:<9}{:<20}{}".format(vlan, mac, interface))
