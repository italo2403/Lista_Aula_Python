# Lista original
lista_original = [1, 2, 3]

# copy(): Retorna uma cópia superficial da lista.
nova_lista = lista_original.copy()
print(f"Lista original: {lista_original}")
print(f"Nova lista (cópia): {nova_lista}")
# Saída: Lista original: [1, 2, 3]
# Saída: Nova lista (cópia): [1, 2, 3]

# Modificando a nova lista não afeta a original
nova_lista.append(4)
print(f"Lista original (inalterada): {lista_original}")
print(f"Nova lista (modificada): {nova_lista}")
# Saída: Lista original (inalterada): [1, 2, 3]
# Saída: Nova lista (modificada): [1, 2, 3, 4]
