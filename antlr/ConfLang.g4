grammar ConfLang;

// === ПРАВИЛА ПАРСЕРА (Структура) ===
program: statement* EOF;

// ВОТ ЭТОГО НЕ ХВАТАЛО:
statement
    : constDecl
    | evalExpr
    ;

constDecl: 'global' ID '=' value ';';
evalExpr: '?[' expression ']';

value
    : NUMBER
    | array
    | dict
    ;

array: 'array(' (value (',' value)*)? ')';

dict: '@{' (pair ';')* '}';
pair: ID '=' value;

expression: expression op=('+'|'-'|'*') expression  # MathExpr
          | 'max(' expression ',' expression ')'   # MaxFunc
          | ID                                     # VarRef
          | NUMBER                                 # NumberLit
          ;

// === ПРАВИЛА ЛЕКСЕРА (Токены) ===
// Комментарии (должны быть выше пробелов)
COMMENT: '\'' ~[\r\n]* -> channel(HIDDEN); // Однострочный
MULTILINE_COMMENT: '{-' .*? '-}' -> channel(HIDDEN); // Многострочный

// Числа: 0[bb][01]+
NUMBER: '0' [bB] [01]+;

// Имена: [_-a-z]+
ID: [_a-z-]+;

// Пробелы
WS: [ \t\r\n]+ -> skip;