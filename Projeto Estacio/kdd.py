import time

palavras = list()

with open("palavras.txt", "r", encoding="utf-8") as f:
    for linha in f:
        for palavra in linha.split():
            palavras.append(palavra)
            
# bubble sort Tempo: 0.000038 segundos
#selection sort tempo: 0.000025 segundos
#sort nativo Tempo: 0.000003 segundos
lista_sort = palavras.copy()

inicio = time.time()
lista_sort.sort()
fim = time.time()

print("=== Sort nativo ===")
print(lista_sort)
print(f"Tempo: {fim - inicio:.6f} segundos\n")

with open("palavras_ordenadas.txt", "w", encoding="utf-8") as f:
    for palavra in lista_sort:
        f.write(palavra + "\n")

print("Arquivo 'palavras_ordenadas.txt' criado com sucesso!")