import csv
n = int(input("Введите количество контактов: "))
f = open('contacts.csv', 'w', newline='', encoding='utf-8')
w = csv.writer(f, delimiter=';')
w.writerow(['name', 'contact'])
for i in range(n):
    name = input("Введите название контакта: ")
    contact = input("Введите контакт: ")
    w.writerow([name, contact])
f.close()
print("Данные успешно записаны")

import csv
f = open('table.csv', 'w', newline='', encoding='utf-8')
w = csv.writer(f, delimiter=';')
w.writerow(['A', 'B', 'C', 'D', 'E'])
for i in range(1, 8):
    w.writerow([i, i*2, i*3, i*4, i*5])
f.close()
f = open('table.csv', 'r', encoding='utf-8')
r = csv.reader(f, delimiter=';')
for row in r:
    print(row)
f.close()

import csv
f1 = input("Имя исходного файла: ")
enc = input("Новая кодировка: ")
delim = input("Новый разделитель: ")
f2 = input("Новое имя файла: ")
file1 = open(f1, 'r', encoding='utf-8')
r = csv.reader(file1, delimiter=';')
data = list(r)
file1.close()
file2 = open(f2, 'w', newline='', encoding=enc)
w = csv.writer(file2, delimiter=delim)
w.writerows(data)
file2.close()
print("Файл перезаписан")