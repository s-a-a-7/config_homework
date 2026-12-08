"""Конвертер учебного конфигурационного языка в формат YAML."""

import sys
import argparse
import yaml
from antlr4 import *
from antlr.ConfLangLexer import ConfLangLexer
from antlr.ConfLangParser import ConfLangParser
from antlr.ConfLangVisitor import ConfLangVisitor


class YAMLConverter(ConfLangVisitor):
    """Обходит дерево разбора и собирает данные для YAML."""

    def __init__(self):
        """Инициализирует хранилища переменных и результата."""
        self.globals = {}    # Значения global-переменных
        self.yaml_data = {}  # Итоговый словарь для YAML

    def _extract_value(self, ctx: ConfLangParser.ValueContext):
        """Извлекает Python-значение из узла value.
        Args:
            ctx: Узел value, содержащий NUMBER, array или dict.
        Returns:
            int, list или dict в зависимости от содержимого.
        """
        if ctx.NUMBER() is not None:
            return int(ctx.NUMBER().getText(), 2)
        if ctx.array() is not None:
            return self.visit(ctx.array())
        if ctx.dict_() is not None:
            return self.visit(ctx.dict_())
        return None

    def visitConstDecl(self, ctx: ConfLangParser.ConstDeclContext):
        """Обрабатывает объявление global имя = значение;.
        Args:
            ctx: Узел объявления константы.
        Returns:
            Значение объявленной переменной.
        """
        name = ctx.ID().getText()
        val = self._extract_value(ctx.value())
        self.globals[name] = val
        self.yaml_data[name] = val
        return val

    def visitArray(self, ctx: ConfLangParser.ArrayContext):
        """Обрабатывает массив array(...).
        Args:
            ctx: Узел массива.
        Returns:
            Список значений.
        """
        result = []
        for val_ctx in ctx.value():
            result.append(self._extract_value(val_ctx))
        return result

    def visitDict(self, ctx: ConfLangParser.DictContext):
        """Обрабатывает словарь @{ ... }.
        Args:
            ctx: Узел словаря.
        Returns:
            Словарь Python.
        """
        result = {}
        for pair_ctx in ctx.pair():
            key = pair_ctx.ID().getText()
            val = self._extract_value(pair_ctx.value())
            result[key] = val
        return result

    def visitNumberLit(self, ctx: ConfLangParser.NumberLitContext):
        """Преобразует двоичное число 0b... в int.
        Args:
            ctx: Узел числового литерала.
        Returns:
            Целое число.
        """
        return int(ctx.NUMBER().getText(), 2)

    def visitVarRef(self, ctx: ConfLangParser.VarRefContext):
        """Возвращает значение переменной по имени.
        Args:
            ctx: Узел ссылки на переменную.
        Returns:
            Значение переменной из self.globals.
        Raises:
            ValueError: Если переменная не объявлена.
        """
        name = ctx.ID().getText()
        if name not in self.globals:
            raise ValueError(f"Ошибка: Переменная '{name}' не объявлена!")
        return self.globals[name]

    def visitMathExpr(self, ctx: ConfLangParser.MathExprContext):
        """Вычисляет бинарное математическое выражение.
        Args:
            ctx: Узел выражения с оператором +, - или *.
        Returns:
            Результат операции.
        Raises:
            ValueError: Если оператор неизвестен.
        """
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        op = ctx.op.text
        if op == '+':
            return left + right
        if op == '-':
            return left - right
        if op == '*':
            return left * right
        raise ValueError(f"Неизвестный оператор: {op}")

    def visitMaxFunc(self, ctx: ConfLangParser.MaxFuncContext):
        """Вычисляет функцию max(a, b).
        Args:
            ctx: Узел вызова max(...).
        Returns:
            Максимальное из двух значений.
        """
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        return max(left, right)

    def visitEvalExpr(self, ctx: ConfLangParser.EvalExprContext):
        """Вычисляет константное выражение ?[...].
        Args:
            ctx: Узел выражения ?[...].
        Returns:
            Результат вычисления.
        """
        val = self.visit(ctx.expression())
        if "evaluated" not in self.yaml_data:
            self.yaml_data["evaluated"] = []
        self.yaml_data["evaluated"].append(val)
        return val


def main():
    """Точка входа: парсит аргументы и запускает конвертацию."""
    parser = argparse.ArgumentParser(
        description="Конвертер учебного языка в YAML"
    )
    parser.add_argument(
        "-i", "--input", required=True,
        help="Путь к входному файлу"
    )
    parser.add_argument(
        "-o", "--output", required=True,
        help="Путь к выходному YAML файлу"
    )
    args = parser.parse_args()

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            input_stream = InputStream(f.read())

        lexer = ConfLangLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = ConfLangParser(stream)

        tree = parser.program()

        if parser.getNumberOfSyntaxErrors() > 0:
            print(
                "Ошибка: Найдены синтаксические ошибки "
                "во входном файле.",
                file=sys.stderr
            )
            sys.exit(1)

        converter = YAMLConverter()
        converter.visit(tree)

        with open(args.output, 'w', encoding='utf-8') as f:
            yaml.dump(
                converter.yaml_data, f,
                allow_unicode=True,
                default_flow_style=False
            )

        print(f"Успешно! Результат сохранен в {args.output}")

    except Exception as e:
        print(f"Ошибка выполнения: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()