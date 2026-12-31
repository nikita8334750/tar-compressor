![Архиватор TAR](docs/cover.svg)

# Архиватор TAR

Консольная упаковка файлов и каталогов в TAR с выбором Zstandard, XZ или gzip.

[Исходный код](super_compress.py) · [Скачать ZIP](https://github.com/nikita8334750/tar-compressor/archive/refs/heads/main.zip) · [Каталог проектов](https://github.com/nikita8334750/project-lab)

## Первый архив

Понадобятся Python 3, GNU tar и хотя бы один из инструментов `zstd`, `xz` или `gzip` в PATH. В Windows можно использовать WSL.

```bash
python3 super_compress.py ./project -o backup
```

В режиме `auto` программа выбирает первый доступный компрессор в порядке, указанном ниже. Расширение добавляется автоматически.

| Метод | Расширение | Уровень сжатия |
| --- | --- | --- |
| Zstandard | `.tar.zst` | 1–22 |
| XZ | `.tar.xz` | 0–9 |
| gzip | `.tar.gz` | 0–9 |

## Примеры

Упаковать несколько каталогов с помощью XZ и проверить список файлов в архиве.

```bash
python3 super_compress.py ./docs ./src -o release -m xz -l 6
tar -tf release.tar.xz
```

Для просмотра параметров выполните `python3 super_compress.py --help`. Выбирайте новое имя архива за пределами входных каталогов, чтобы сохранить предыдущие копии.
