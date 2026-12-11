# -*- coding: utf-8 -*-
"""
Задание 15.1a

Скопировать функцию get_ip_from_cfg из задания 15.1 и переделать ее таким образом,
чтобы она возвращала словарь:
* ключ: имя интерфейса
* значение: кортеж с двумя строками:
  * IP-адрес
  * маска

В словарь добавлять только те интерфейсы, на которых настроены IP-адреса.

Например (взяты произвольные адреса):
{'FastEthernet0/1': ('10.0.1.1', '255.255.255.0'),
 'FastEthernet0/2': ('10.0.2.1', '255.255.255.0')}

Для получения такого результата, используйте регулярные выражения.

Проверить работу функции на примере файла config_r1.txt.

Обратите внимание, что в данном случае, можно не проверять корректность IP-адреса,
диапазоны адресов и так далее, так как обрабатывается вывод команды,
а не ввод пользователя.

"""
import re


def get_ip_from_cfg(filename):
    interface_re = re.compile(r"^interface[ \t]+(\S+)")
    ip_re = re.compile(
        r"^[ \t]+ip address[ \t]+(\S+)[ \t]+(\S+)"
    )

    result = {}
    current_interface = None

    with open(filename) as file:
        for line in file:
            interface_match = interface_re.match(line)

            if interface_match:
                current_interface = interface_match.group(1)
                continue

            if line.strip() and not line[0].isspace():
                current_interface = None
                continue

            if current_interface is None:
                continue

            ip_match = ip_re.match(line)

            if ip_match and current_interface not in result:
                result[current_interface] = ip_match.groups()

    return result
