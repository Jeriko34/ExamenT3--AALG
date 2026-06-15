import time
import copy

laberinto = [
    ['F', 1,  1,  1,  0,  1,  1,  1,  1],
    [-2,  0,  0, -1,  0,  1,  0,  1,  0],
    [ 1,  1,  0,  1,  1,  1,  0,  1,  0],
    [ 0,  1,  0, -1,  0,  0,  0, -1,  0],
    [ 1,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1,  0,  0,  0,  0,  0,  0,  1,  1],
    [ 1,  1,  1,  1, -1,  1,  1,  1,  0],
    [ 1,  0,  0,  1,  0,  1,  0,  1,  0],
    ['I', 1, -1,  1,  1,  1,  0,  1,  1]
]

FILAS = 9
COLUMNAS = 9

def preparar_matriz(matriz):
    matriz_numerica = []
    for f in range(FILAS):
        fila = []
        for c in range(COLUMNAS):
            val = matriz[f][c]
            if val == 'I' or val == 'F':
                fila.append(1)
            else:
                fila.append(int(val))
        matriz_numerica.append(fila)
    return matriz_numerica

matriz_juego = preparar_matriz(laberinto)

movimientos = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def imprimir_matriz(matriz, titulo=""):
    print(f"\n--- {titulo} ---")
    for fila in matriz:
        print("\t".join(str(x) if x != '.' else '.' for x in fila))
    print()

def resolver_laberinto(matriz, f, c, vidas, camino, visitados):
    if f == 0 and c == 0:
        camino[f][c] = 'X'
        return True
    
    for df, dc in movimientos:
        nf, nc = f + df, c + dc
        
        if 0 <= nf < FILAS and 0 <= nc < COLUMNAS:
            if not visitados[nf][nc] and matriz[nf][nc] != 0:
                valor_celda = matriz[nf][nc]
                nuevas_vidas = vidas
                
                if valor_celda == -1:
                    nuevas_vidas -= 1
                elif valor_celda == -2:
                    nuevas_vidas -= 2
                
                if nuevas_vidas > 0:
                    visitados[nf][nc] = True
                    camino[nf][nc] = 'X'
                    
                    print(f"Avanzando a posición ({nf}, {nc}) | Vidas restantes: {nuevas_vidas}")
                    imprimir_matriz(camino, "Progreso actual")
                    time.sleep(0.2) 
                    
                    if resolver_laberinto(matriz, nf, nc, nuevas_vidas, camino, visitados):
                        return True
                        
                    print(f"Camino sin salida o sin vidas en ({nf}, {nc}). Retrocediendo...")
                    visitados[nf][nc] = False
                    camino[nf][nc] = '.'
                    
    return False

def main():
    imprimir_matriz(laberinto, "LABERINTO ORIGINAL")
    
    matriz_camino = [['.' for _ in range(COLUMNAS)] for _ in range(FILAS)]
    visitados = [[False for _ in range(COLUMNAS)] for _ in range(FILAS)]
    inicio_f, inicio_c = 8, 0
    visitados[inicio_f][inicio_c] = True
    matriz_camino[inicio_f][inicio_c] = 'I'
    vidas_iniciales = 3
    
    print("Iniciando recorrido del raton")
    time.sleep(1)
    
    
    encontrado = resolver_laberinto(matriz_juego, inicio_f, inicio_c, vidas_iniciales, matriz_camino, visitados)
    
   
    if encontrado:
        matriz_camino[0][0] = 'F' 
        print("¡EL RATÓN ENCONTRÓ LA SALIDA!.")
        imprimir_matriz(matriz_camino, "MATRIZ RUTA DEL RATÓN:")
    else:
        print("\n" + "="*40)
        print("No se encontró ningún camino viable que preserve al menos 1 vida.")
        print("="*40)

if __name__ == "__main__":
    main()