# -*- coding: utf-8 -*-
"""
Задание 6.2b

Сделать копию скрипта задания 6.2a.

Дополнить скрипт: Если адрес был введен неправильно, запросить адрес снова.

Если адрес задан неправильно, выводить сообщение: 'Неправильный IP-адрес'
Сообщение "Неправильный IP-адрес" должно выводиться только один раз,
даже если несколько пунктов выше не выполнены.

Ограничение: Все задания надо выполнять используя только пройденные темы.
"""
valid = False

while not valid:
    ip = input("Введите IP-адрес: ")
    octets = ip.split(".")

    valid = len(octets) == 4

    for octet in octets:
        if not octet.isdigit():
            valid = False
        elif not 0 <= int(octet) <= 255:
            valid = False

    if not valid:
        print("Неправильный IP-адрес")

first_octet = int(octets[0])

if ip == "255.255.255.255":
    print("local broadcast")
elif ip == "0.0.0.0":
    print("unassigned")
elif 1 <= first_octet <= 223:
    print("unicast")
elif 224 <= first_octet <= 239:
    print("multicast")
else:
    print("unused")
