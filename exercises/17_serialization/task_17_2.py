# -*- coding: utf-8 -*-
"""
Задание 17.2

В этом задании нужно:
* взять содержимое нескольких файлов с выводом команды sh version
* распарсить вывод команды с помощью регулярных выражений
  и получить информацию об устройстве
* записать полученную информацию в файл в CSV формате

Для выполнения задания нужно создать две функции.

Функция parse_sh_version:
* ожидает как аргумент вывод команды sh version одной строкой (не имя файла)
* обрабатывает вывод, с помощью регулярных выражений
* возвращает кортеж из трёх элементов:
 * ios - в формате "12.4(5)T"
 * image - в формате "flash:c2800-advipservicesk9-mz.124-5.T.bin"
 * uptime - в формате "5 days, 3 hours, 3 minutes"

У функции write_inventory_to_csv должно быть два параметра:
 * data_filenames - ожидает как аргумент список имен файлов с выводом sh version
 * csv_filename - ожидает как аргумент имя файла (например, routers_inventory.csv),
   в который будет записана информация в формате CSV
* функция записывает содержимое в файл, в формате CSV и ничего не возвращает


Функция write_inventory_to_csv должна делать следующее:
* обработать информацию из каждого файла с выводом sh version:
 * sh_version_r1.txt, sh_version_r2.txt, sh_version_r3.txt
* с помощью функции parse_sh_version, из каждого вывода должна быть получена
  информация ios, image, uptime
* из имени файла нужно получить имя хоста
* после этого вся информация должна быть записана в CSV файл

В файле routers_inventory.csv должны быть такие столбцы (именно в этом порядке):
* hostname, ios, image, uptime

В скрипте, с помощью модуля glob, создан список файлов, имя которых начинается
на sh_vers. Вы можете раскомментировать строку print(sh_version_files),
чтобы посмотреть содержимое списка.

Кроме того, создан список заголовков (headers), который должен быть записан в CSV.
"""
import csv
import re
import glob
from pathlib import Path

sh_version_files = glob.glob("sh_vers*")
# print(sh_version_files)

headers = ["hostname", "ios", "image", "uptime"]
def parse_sh_version(command_output):
    ios = re.search(
        r"\bVersion\s+([^,\s]+)",
        command_output,
    )

    image = re.search(
        r'System image file is "([^"]+)"',
        command_output,
    )

    uptime = re.search(
        r"\buptime is ([^\r\n]+)",
        command_output,
    )

    if not all([ios, image, uptime]):
        raise ValueError("Не удалось разобрать вывод show version")

    return (
        ios.group(1),
        image.group(1),
        uptime.group(1).strip(),
    )


def write_inventory_to_csv(data_filenames, csv_filename):
    with open(
        csv_filename, "w", newline="", encoding="utf-8"
    ) as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(headers)

        for filename in data_filenames:
            with open(filename, encoding="utf-8") as source:
                command_output = source.read()

            hostname = Path(filename).stem.split("_")[-1]
            ios, image, uptime = parse_sh_version(command_output)

            writer.writerow([
                hostname,
                ios,
                image,
                uptime,
            ])
