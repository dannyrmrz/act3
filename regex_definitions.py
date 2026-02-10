# regex_definitions.py

# Expresión regular para identificadores (alfabeto reducido)
IDENTIFIER_REGEX = "(a|b|_)(a|b|0|1|_)*#"

# Alfabeto usado en el DFA
ALPHABET = {"a", "b", "_", "0", "1"}

# Símbolo de fin de cadena
END_SYMBOL = "#"
