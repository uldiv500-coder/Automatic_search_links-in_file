# Чтение файлов
with open("file1.txt", "r", encoding="utf-8") as f1:
    links1 = [l.strip() for l in f1 if l.strip()]
with open("file2.txt", "r", encoding="utf-8") as f2:
    links2 = [l.strip() for l in f2 if l.strip()]

# Очистка от !
clear_1 = {l.rstrip('!') for l in links1}
clear_2 = {l.rstrip('!') for l in links2}
clears = clear_1 & clear_2

# Сортировка информации для файлов `Совпадающие ссылки.txt` и `Несовпадающие ссылки.txt`
i1, i2 = [], []
for link in dict.fromkeys(links1 + links2):
    if link.rstrip('!') in clears:
        i1.append(link)
    else:
        i2.append(link)

# Заполнение `Совпадающие ссылки.txt` и `Несовпадающие ссылки.txt`
with open("Совпадающие ссылки.txt", "w", encoding="utf-8") as file:
    file.write(f"\n".join(i1))
with open("Несовпадающие ссылки.txt", "w", encoding="utf-8") as file:
    file.write(f"\n".join(i2))
