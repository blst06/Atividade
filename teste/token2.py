import re
import nltk
from nltk import CFG

# ==========================================
# 1. ANÁLISE LÉXICA (Scanner)
# ==========================================
tokens_regex = [
    ('NUMERO', r'\d+(\.\d+)?'), # Números inteiros ou decimais
    ('MAIS', r'\+'),            # Soma
    ('MENOS', r'-'),            # Subtração
    ('MULTIPLICACAO', r'\*'),   # Multiplicação
    ('DIVISAO', r'/'),          # Divisão
    ('LPAREN', r'\('),          # Parêntese esquerdo
    ('RPAREN', r'\)'),          # Parêntese direito
    ('SPACE', r'\s+')           # Espaço em branco (para ignorar)
]

def extrair_tokens(expressao):
    """Extrai e classifica os tokens da expressão."""
    token_regex_combined = '|'.join('(?P<%s>%s)' % pair for pair in tokens_regex)
    tokens_encontrados = []
    
    for match in re.finditer(token_regex_combined, expressao):
        token_type = match.lastgroup
        token_value = match.group(token_type)
        if token_type != 'SPACE':
            tokens_encontrados.append((token_type, token_value))
            
    return tokens_encontrados

# ==========================================
# 2. ANÁLISE SINTÁTICA (Parser)
# ==========================================
# Gramática simplificada e sem o problema de limites de números
gramatica = CFG.fromstring("""
    S -> E
    E -> E '+' T | E '-' T | T
    T -> T '*' F | T '/' F | F
    F -> '(' E ')' | 'NUM'
""")

def construir_arvore(expressao):
    """Constrói a árvore de derivação (Parse Tree)."""
    parser = nltk.ChartParser(gramatica)
    tokens = extrair_tokens(expressao)
    
    # O PULO DO GATO: Converte qualquer número (7, 10, 25.5) para a tag 'NUM' antes de ir para a árvore
    valores_parser = []
    for tipo, valor in tokens:
        if tipo == 'NUMERO':
            valores_parser.append('NUM')
        else:
            valores_parser.append(valor)
    
    print("\nGerando Árvore Sintática...")
    try:
        arvores_geradas = list(parser.parse(valores_parser))
        if not arvores_geradas:
            print("[!] Erro Sintático: A expressão não segue as regras da gramática definida.")
        else:
            for arvore in arvores_geradas:
                arvore.pretty_print()
    except ValueError as e:
        print(f"[!] Erro: Um dos símbolos digitados não é reconhecido pela gramática. Detalhes: {e}")

# ==========================================
# 3. MENU DE INTERAÇÃO
# ==========================================
def main():
    print("=" * 50)
    print("ANALISADOR LÉXICO E SINTÁTICO")
    print("=" * 50)
    
    expressao = input("\nDigite a expressão matemática (ex: 7 * ( 4 + 2 )): ")
            
    print("\nO que você deseja fazer?")
    print("1 - Extrair Tokens (Análise Léxica)")
    print("2 - Construir Árvore de Parser (Análise Sintática)")
    print("3 - Fazer Ambos")
    
    escolha = input("Escolha uma opção (1/2/3): ")
    
    if escolha in ['1', '3']:
        print("\n--- TOKENS EXTRAÍDOS ---")
        tokens = extrair_tokens(expressao)
        for t in tokens:
            print(f"Tipo: {t[0]:<15} | Valor: {t[1]}")
            
    if escolha in ['2', '3']:
        print("\n--- ÁRVORE DE PARSER ---")
        construir_arvore(expressao)

if __name__ == '__main__':
    main()