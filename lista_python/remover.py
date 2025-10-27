# Lista inicial para os exemplos de remoção
compras = ['pão', 'leite', 'café', 'pão', 'ovos']

# remove(valor): Remove a primeira ocorrência de um valor específico.
compras.remove('pão')
print(f"Após remove(): {compras}")
# Saída: Após remove(): ['leite', 'café', 'pão', 'ovos']

# pop([indice]): Remove e retorna o elemento em uma posição específica.
item_removido = compras.pop(1)
print(f"Item removido com pop(): {item_removido}")
print(f"Lista após pop(): {compras}")
# Saída: Item removido com pop(): café
# Saída: Lista após pop(): ['leite', 'pão', 'ovos']

# pop() sem índice remove o último elemento
ultimo_item = compras.pop()
print(f"Último item removido com pop(): {ultimo_item}")
print(f"Lista após pop() sem índice: {compras}")
# Saída: Último item removido com pop(): ovos
# Saída: Lista após pop() sem índice: ['leite', 'pão']

# clear(): Remove todos os elementos da lista.
compras.clear()
print(f"Após clear(): {compras}")
# Saída: Após clear(): []
