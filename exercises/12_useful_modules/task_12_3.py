# -*- coding: utf-8 -*-
"""
Задание 12.3

Создать функцию print_ip_table, которая отображает таблицу доступных
и недоступных IP-адресов.

Функция ожидает как аргументы два списка:
* список доступных IP-адресов
* список недоступных IP-адресов

Результат работы функции - вывод на стандартный поток вывода таблицы вида:

Reachable    Unreachable
-----------  -------------
10.1.1.1     10.1.1.7
10.1.1.2     10.1.1.8
             10.1.1.9

"""
from tabulate import tabulate


def print_ip_table(reach, unreach):
    rows = []

    # Число строк должно соответствовать длине большего списка
    for i in range(max(len(reach), len(unreach))):
        reachable_ip = reach[i] if i < len(reach) else ""
        unreachable_ip = unreach[i] if i < len(unreach) else ""

        rows.append([reachable_ip, unreachable_ip])

    print(tabulate(rows, headers=["Reachable", "Unreachable"]))
