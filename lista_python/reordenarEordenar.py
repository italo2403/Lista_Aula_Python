# Lista inicial para os exemplos de reordenação
numeros = [5, 2, 8, 1, 9]

# reverse(): Inverte a ordem dos elementos da lista no local.
numeros.reverse()
print(f"Após reverse(): {numeros}")
# Saída: Após reverse(): [9, 1, 8, 2, 5]

# sort(): Ordena os elementos da lista no local (crescente por padrão).
numeros.sort()
print(f"Após sort(): {numeros}")
# Saída: Após sort(): [1, 2, 5, 8, 9]

# sort(reverse=True): Ordena a lista em ordem decrescente.
numeros.sort(reverse=True)
print(f"Após sort(reverse=True): {numeros}")
# Saída: Após sort(reverse=True): [9, 8, 5, 2, 1]
