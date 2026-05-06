import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os

# 1. DOSYA YOLLARINI OTOMATİK BULMA (Best Practice)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'network_data.csv')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')

os.makedirs(RESULTS_DIR, exist_ok=True)

# 2. VERİ SETİNİ YÜKLEME
# Ayırıcı olarak noktalı virgül (;) kullanıyoruz.
data = pd.read_csv(DATA_PATH, sep=';')

# 3. GRAF NESNESİNİ OLUŞTURMA
G = nx.Graph()

# 4. DÜĞÜM VE KENARLARI EKLEME
# Kenar ağırlığı (weight) olarak Distance_KM kullanılıyor.
for index, row in data.iterrows():
    G.add_edge(row['Source_Node'], 
               row['Destination_Node'], 
               weight=row['Distance_KM'])

# 5. SHORTEST PATH (EN KISA YOL) HESAPLAMA - Dijkstra Algoritması
source_node = 'Gebze_HQ'
target_node = 'Adana_Depot'

# En kısa yolun düğüm sırasını bulur (Örn: Gebze -> Ankara -> Adana)
shortest_path = nx.shortest_path(G, source=source_node, target=target_node, weight='weight')

# Bu yolun toplam mesafesini (KM) hesaplar
shortest_path_length = nx.shortest_path_length(G, source=source_node, target=target_node, weight='weight')

# 6. SONUÇLARIN HESAPLANMASI VE KAYDEDİLMESİ (İngilizce Çıktı)
results_text = "--- Logistics Route Optimization Results ---\n"
results_text += f"Optimal Route from {source_node} to {target_node}:\n"
results_text += " -> ".join(shortest_path) + "\n\n"
results_text += f"Total Minimum Distance: {shortest_path_length} KM\n"

# Metin dosyasını güvenli yola (results klasörüne) kaydetme
output_txt_path = os.path.join(RESULTS_DIR, 'solution_output.txt')
with open(output_txt_path, 'w', encoding='utf-8') as f:
    f.write(results_text)

# 7. GÖRSELLEŞTİRME
plt.figure(figsize=(12, 8))
# Düğümlerin ekranda daha haritamsı durması için spring_layout parametrelerini ayarladık
pos = nx.spring_layout(G, seed=42)

# Tüm olası kenarları gri çiziyoruz (Kullanılmayan alternatif yollar)
nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color='gray', width=1.5)

# Sadece En Kısa Yola dahil olan kenarları bulup kırmızı ve kalın çiziyoruz
path_edges = list(zip(shortest_path, shortest_path[1:]))
nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=4)

# Düğümleri (Şehirleri/Tesisleri) çiziyoruz
nx.draw_networkx_nodes(G, pos, node_size=1000, node_color='lightgreen', edgecolors='black')
nx.draw_networkx_labels(G, pos, font_size=9, font_weight='bold', font_family='sans-serif')

# Kilometre (Distance) değerlerini çizgilerin üzerine yazıyoruz
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='blue')

plt.title("Shortest Path Routing: E-commerce Logistics Network")
plt.axis('off')

# Grafiği güvenli yola (results klasörüne) kaydetme
output_png_path = os.path.join(RESULTS_DIR, 'network_visualization.png')
plt.savefig(output_png_path)

print(f"Process completed! Results are saved in: {RESULTS_DIR}")