# Lista inicial para os exemplos de adição
frutas = ['maçã', 'banana', 'laranja']

# append(elemento): Adiciona um único elemento ao final da lista.
frutas.append('uva')
print(f"Após append(): {frutas}")
# Saída: Após append(): ['maçã', 'banana', 'laranja', 'uva']

# extend(iteravel): Adiciona todos os elementos de um iterável (como outra lista)
# Em outras linguagens é mais complexo fazer a iteração de arrays.
frutas_novas = ['morango', 'abacaxi']
frutas.extend(frutas_novas)
#f-string (ou formatted string literal), um recurso introduzido no Python 3.6 
# para facilitar a formatação de strings
print(f"Após extend(): {frutas}")

# Saída: Após extend(): ['maçã', 'banana', 'laranja', 'uva', 'morango', 'abacaxi']

# insert(indice, elemento): Insere um elemento em uma posição específica.
frutas.insert(1, 'kiwi')
print(f"Após insert(): {frutas}")
# Saída: Após insert(): ['maçã', 'kiwi', 'banana', 'laranja', 'uva', 'morango', 'abacaxi']
