# Coordenadas geográficas das cidades do Paraná
COORDENADAS_CIDADES = {
    'Cascavel': (-24.9558, -53.4552),
    'Toledo': (-24.7136, -53.7408),
    'Foz do Iguaçu': (-25.5469, -54.5882),
    'Francisco Beltrão': (-26.0814, -53.0547),
    'São Mateus do Sul': (-25.8728, -50.3828),
    'Paranaguá': (-25.5163, -48.5097),
    'Guarapuava': (-25.3908, -51.4625),
    'Londrina': (-23.3045, -51.1696),
    'Ponta Grossa': (-25.0916, -50.1668),
    'Maringá': (-23.4205, -51.9333),
    'Umuarama': (-23.7661, -53.3250),
    'Curitiba': (-25.4290, -49.2671)
}

# Arestas do grafo (cidade1, cidade2, distância em km)
ARESTAS = [
    ('Maringá', 'Londrina', 114),
    ('Maringá', 'Umuarama', 190),
    ('Umuarama', 'Toledo', 126),
    ('Toledo', 'Cascavel', 50),
    ('Cascavel', 'Foz do Iguaçu', 143),
    ('Cascavel', 'Guarapuava', 250),
    ('Cascavel', 'Francisco Beltrão', 186),
    ('Francisco Beltrão', 'São Mateus do Sul', 354),
    ('Guarapuava', 'Ponta Grossa', 165),
    ('Ponta Grossa', 'Maringá', 314),
    ('Ponta Grossa', 'Londrina', 273),
    ('Ponta Grossa', 'Curitiba', 114),
    ('São Mateus do Sul', 'Curitiba', 157),
    ('Curitiba', 'Paranaguá', 90)
]

# Tabela h(n) em relação a Cascavel (distância em linha reta)
# Esta tabela é fornecida como referência, mas será recalculada dinamicamente
HEURISTICA_PARA_CASCAVEL = {
    'Cascavel': 0,
    'Toledo': 39,
    'Foz do Iguaçu': 131,
    'Francisco Beltrão': 132,
    'São Mateus do Sul': 325,
    'Paranaguá': 501,
    'Guarapuava': 207,
    'Londrina': 296,
    'Ponta Grossa': 332,
    'Maringá': 229,
    'Umuarama': 133,
    'Curitiba': 424
}

def calcular_distancia_manhattan(coord1, coord2):
    """
    Calcula a distância de Manhattan entre duas coordenadas geográficas
    Retorna distância em unidades proporcionais (não km exatos)
    """
    lat1, lon1 = coord1
    lat2, lon2 = coord2
    
    # Distância de Manhattan
    # Para tornar mais realista, multiplicamos por ~111 (km por grau de latitude)
    distancia = abs(lat1 - lat2) + abs(lon1 - lon2)
    
    # Convertendo para uma escala aproximada em km
    # 1 grau de latitude ≈ 111 km
    # 1 grau de longitude no Paraná ≈ 96 km (varia com latitude)
    return round(distancia * 100)  # Fator de escala aproximado

def obter_tabela_heuristica(coords_cidades, destino):
    """
    Calcula a tabela h(n) para todas as cidades em relação a um destino
    usando distância de Manhattan
    """
    coord_destino = coords_cidades[destino]
    heuristica = {}
    
    for cidade, coord in coords_cidades.items():
        heuristica[cidade] = calcular_distancia_manhattan(coord, coord_destino)
    
    return heuristica
