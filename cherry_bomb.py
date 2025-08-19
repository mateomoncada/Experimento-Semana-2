import csv
import matplotlib.pyplot as plt
import numpy as np
import random
from typing import List, Tuple

def solve_case(n: int, k: int, a: List[int], b: List[int]) -> int:
    """
    Resuelve un caso individual del problema Cherry Bomb
    Args:
        n: Tamaño de los arrays
        k: Valor máximo permitido
        a: Array a
        b: Array b (puede contener -1 para valores faltantes)
    Returns:
        Número de formas válidas de completar el array b
    """
    x_candidate = None
    valid = True
    
    # Paso 1: Verificar consistencia de los valores conocidos
    for ai, bi in zip(a, b):
        if bi != -1:
            current_x = ai + bi
            if x_candidate is None:
                x_candidate = current_x
            elif current_x != x_candidate:
                valid = False
                break
    
    if not valid:
        return 0
    
    # Paso 2: Calcular soluciones para valores faltantes
    if x_candidate is None:
        # Todos son faltantes, calcular rango posible de x
        min_x = max(a)
        max_x = min(ai + k for ai in a)
        return max(0, max_x - min_x + 1) if min_x <= max_x else 0
    else:
        # Verificar que los faltantes son consistentes con x_candidate
        for ai in a:
            bi = x_candidate - ai
            if bi < 0 or bi > k:
                return 0
        return 1

def solve_from_csv(csv_file: str) -> List[int]:
    """
    Lee los casos de prueba desde un archivo CSV y los resuelve
    Args:
        csv_file: Ruta al archivo CSV de entrada
    Returns:
        Lista de resultados para cada caso
    """
    results = []
    
    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            n = int(row['n'])
            k = int(row['k'])
            a = list(map(int, row['a'].split(',')))
            b = list(map(int, row['b'].split(',')))
            
            result = solve_case(n, k, a, b)
            results.append(result)
    
    return results

def generate_test_case(n: int, k: int) -> Tuple[List[int], List[int]]:
    """
    Genera un caso de prueba aleatorio
    Args:
        n: Tamaño del array
        k: Valor máximo permitido
    Returns:
        Tupla con (array a, array b)
    """
    a = [random.randint(0, k) for _ in range(n)]
    b = [random.randint(0, k) if random.random() > 0.5 else -1 for _ in range(n)]
    return a, b

def plot_complexity(max_n: int = 20000, step: int = 1000):
    """
    Genera el gráfico de complejidad del algoritmo
    Args:
        max_n: Tamaño máximo a probar
        step: Incremento entre pruebas
    """
    ns = list(range(100, max_n + 1, step))
    iterations = []
    k = 100
    
    for n in ns:
        a, b = generate_test_case(n, k)
        start = time.time()
        solve_case(n, k, a, b)
        elapsed = time.time() - start
        iterations.append(elapsed * 1000)  # Convertir a milisegundos
    
    plt.figure(figsize=(10, 6))
    plt.plot(ns, iterations, 'o-', label='Tiempo de ejecución (ms)')
    plt.plot(ns, [n/100 for n in ns], '--', label='Referencia O(n)')
    plt.xlabel('Tamaño del array (n)')
    plt.ylabel('Tiempo de ejecución (ms)')
    plt.title('Análisis de Complejidad del Algoritmo Cherry Bomb')
    plt.legend()
    plt.grid(True)
    plt.show()

def create_example_csv(filename: str = 'cherry_bomb_example.csv'):
    """
    Crea un archivo CSV de ejemplo con casos de prueba
    Args:
        filename: Nombre del archivo a crear
    """
    examples = [
        (3, 10, [1, 3, 2], [-1, -1, 1]),
        (5, 1, [0, 1, 0, 0, 1], [-1, 0, 1, 0, -1]),
        (5, 10, [1, 3, 2, 5, 4], [-1, -1, -1, -1, -1]),
        (5, 4, [1, 3, 2, 1, 3], [1, -1, -1, 1, -1])
    ]
    
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['n', 'k', 'a', 'b'])
        for n, k, a, b in examples:
            writer.writerow([n, k, ','.join(map(str, a)), ','.join(map(str, b))])
    
    print(f"Archivo de ejemplo creado: {filename}")

if __name__ == "__main__":
    import time
    
    print("Cherry Bomb Solver")
    print("1. Resolver casos desde archivo CSV")
    print("2. Generar gráfico de complejidad")
    print("3. Crear archivo CSV de ejemplo")
    choice = input("Seleccione una opción (1-3): ")
    
    if choice == "1":
        csv_file = input("Ingrese la ruta al archivo CSV: ")
        start_time = time.time()
        results = solve_from_csv(csv_file)
        print("\nResultados:")
        for i, res in enumerate(results, 1):
            print(f"Caso {i}: {res}")
        print(f"\nTiempo total: {time.time() - start_time:.4f} segundos")
    
    elif choice == "2":
        print("Generando gráfico de complejidad...")
        plot_complexity()
    
    elif choice == "3":
        create_example_csv()
        print("Puede editar este archivo para agregar más casos de prueba")
    
    else:
        print("Opción no válida")