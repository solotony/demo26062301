# HTTP Speed Test

Python 3 скрипт для измерения скорости скачивания файла по HTTP.

Скрипт последовательно выполняет 10 HTTP GET-запросов к указанному URL, измеряет время каждого запроса и выводит отчёт со средней скоростью скачивания.

## Требования

- Python 3.10+

## Установка

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Использование

С дефолтным URL (linux-7.0.1.tar.gz с kernel.org):

```bash
python speed_test.py
```

С произвольным URL:

```bash
python speed_test.py https://example.com/big-image.jpg
```

С отображением прогресса и текущей скорости:

```bash
python speed_test.py -v
python speed_test.py -v https://example.com/big-image.jpg
```

## Пример вывода

```
Request 1: 0.842 sec, 5242880 bytes
Request 2: 0.811 sec, 5242880 bytes
...

Average request time: 0.825 sec
Total downloaded: 52428800 bytes
Average speed: 6.06 MB/s
```

## Параметры

- 10 последовательных запросов
- Таймаут: 30 секунд
- `-v` / `--verbose` — прогресс скачивания и текущая скорость для каждого запроса
- Скорость: `total_bytes / total_time / (1024 * 1024)` MB/s
