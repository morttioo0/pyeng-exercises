# -*- coding: utf-8 -*-
"""
Задание 7.2b

Переделать скрипт из задания 7.2a: вместо вывода на стандартный поток вывода,
скрипт должен записать полученные строки в файл

Имена файлов нужно передавать как аргументы скрипту:
 * имя исходного файла конфигурации
 * имя итогового файла конфигурации

При этом, должны быть отфильтрованы строки, которые содержатся в списке ignore
и строки, которые начинаются на '!'.

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""
import sys
ignore = ["duplex", "alias", "configuration"]
source_filename = sys.argv[1]
destination_filename = sys.argv[2]
with open(source_filename) as source:
    with open(destination_filename, "w") as destination:
        for line in source:
            skip_line = False
            for word in ignore:
                if word in line:
                    skip_line = True
            if (
                    line.strip()
                    and not line.lstrip().startswith("!")
                    and not skip_line
            ):
                    destination.write(line)
