# -*- coding: utf-8 -*-
"""
Задание 15.3

Создать функцию convert_ios_nat_to_asa, которая конвертирует правила NAT
из синтаксиса cisco IOS в cisco ASA.

Функция ожидает такие аргументы:
- имя файла, в котором находится правила NAT Cisco IOS
- имя файла, в который надо записать полученные правила NAT для ASA

Функция ничего не возвращает.

Проверить функцию на файле cisco_nat_config.txt.

Пример правил NAT cisco IOS
ip nat inside source static tcp 10.1.2.84 22 interface GigabitEthernet0/1 20022
ip nat inside source static tcp 10.1.9.5 22 interface GigabitEthernet0/1 20023

И соответствующие правила NAT для ASA:
object network LOCAL_10.1.2.84
 host 10.1.2.84
 nat (inside,outside) static interface service tcp 22 20022
object network LOCAL_10.1.9.5
 host 10.1.9.5
 nat (inside,outside) static interface service tcp 22 20023

В файле с правилами для ASA:
- не должно быть пустых строк между правилами
- перед строками "object network" не должны быть пробелы
- перед остальными строками должен быть один пробел

Во всех правилах для ASA интерфейсы будут одинаковыми (inside,outside).
"""
import re


def convert_ios_nat_to_asa(input_filename, output_filename):
    regex = re.compile(
        r"^ip nat inside source static tcp[ \t]+"
        r"(?P<ip>\S+)[ \t]+"
        r"(?P<inside_port>\d+)[ \t]+"
        r"interface[ \t]+\S+[ \t]+"
        r"(?P<outside_port>\d+)[ \t]*$",
        re.MULTILINE,
    )

    with open(input_filename) as source:
        config = source.read()

    result = []

    for match in regex.finditer(config):
        ip = match.group("ip")
        inside_port = match.group("inside_port")
        outside_port = match.group("outside_port")

        result.append(
            f"object network LOCAL_{ip}\n"
            f" host {ip}\n"
            f" nat (inside,outside) static interface service tcp "
            f"{inside_port} {outside_port}"
        )

    with open(output_filename, "w") as destination:
        destination.write("\n".join(result))

        if result:
            destination.write("\n")
