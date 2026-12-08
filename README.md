# Конвертер учебного конфигурационного языка в YAML

Программа читает конфигурацию на учебном языке и преобразует её в YAML.
Синтаксические ошибки во входном файле выявляются с выдачей сообщений.

## Требования
- Python 3.9+
- Зависимости из `requirements.txt` (`antlr4-python3-runtime`, `pyyaml`)
Установка:
    pip install -r requirements.txt

## Запуск
    python main.py -i <входной_файл> -o <выходной_файл>
Пример:
    python main.py -i tests/valid/server.conf -o output/server.yaml

## Демонстрация
Для Windows:
    run.bat
Скрипт прогоняет все валидные конфиги из `tests/valid/` и два невалидных
из `tests/invalid/`. Результаты сохраняются в `output/`.

## Структура
    antlr/          грамматика ConfLang.g4 и сгенерированный парсер
    tests/valid/    корректные конфиги (3 предметные области)
    tests/invalid/  конфиг с синтаксической ошибкой
    main.py         точка входа и Visitor для сборки YAML
    run.bat         скрипт демонстрации
    output/         результаты

## Генерация парсера
Сгенерированные `.py` файлы уже есть в репозитории, ANTLR и Java
для запуска не нужны. Если вы изменили `ConfLang.g4`, скачайте
`antlr-4.13.1-complete.jar` с https://www.antlr.org/download.html,
положите в `antlr/` и выполните:

    cd antlr
    java -jar antlr4-4.13.1-complete.jar -visitor -Dlanguage=Python3 ConfLang.g4
    cd ..