# Automatic_search_links in_file

Есть два файла с разным количеством ссылок. Если в обоих файлах есть одна и та же ссылка ИЛИ та же ссылка, но без символа "!", то эта ссылка должна оказаться в новом файле с названием «Совпадающие ссылки.txt». В противном случае ссылка должна оказаться в новом файле с названием «Несовпадающие ссылки.txt»
# Как использовать
1. Поместите ссылки в `file1.txt` и `file2.txt`
2. Запустите `run_file.py`
3. Результат будет в `Совпадающие ссылки.txt` и `Несовпадающие ссылки.txt`
# Примечание
В репозитории есть файл `cleaner.py` для очистки исходных файлов


# Automatic_search_links in_file

There are two files containing different sets of links. If the same link exists in both files — OR if the same link appears with a "!" symbol in one file and without it in the other — that link should be saved to a new file named "Matching links.txt". Otherwise, the link should be saved to a new file named "Non-matching links.txt".
# How to use
1. Place your links into `file1.txt` and `file2.txt`
2. Run `run_file.py`
3. The results will appear in Matching `links.txt` and Non-matching links.txt
# Note
The repository includes a `cleaner.py` file for cleaning up the source files.
