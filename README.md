![Архиватор TAR](docs/cover.svg)

# Архиватор TAR

Консольная упаковка файлов и каталогов в TAR с выбором Zstandard, XZ или gzip.

[Исходный код](super_compress.py) · [Скачать ZIP](https://github.com/nikita8334750/tar-compressor/archive/refs/heads/main.zip) · [Каталог проектов](https://github.com/nikita8334750/project-lab)

[![CI](https://github.com/nikita8334750/tar-compressor/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/nikita8334750/tar-compressor/actions/workflows/ci.yml) · [MIT](LICENSE) · [Релизы](https://github.com/nikita8334750/tar-compressor/releases)

## Как это работает

```mermaid
flowchart LR
    A["Каталог"] --> B["TAR"] --> C["сжатие"] --> D["проверка содержимого"]
```

Тест создаёт файл, упаковывает его двумя способами и сравнивает распакованные байты с оригиналом. Повторная запись поверх архива отклоняется.

## Первый архив

Для gzip и XZ достаточно Python 3.10+ со стандартными модулями gzip и lzma. Для Zstandard дополнительно нужны GNU tar и zstd в PATH.

```bash
python3 super_compress.py ./project -o backup
```

В режиме `auto` программа выбирает zstd или xz при наличии соответствующей команды в PATH. В остальных случаях используется gzip. Расширение добавляется автоматически.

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
