# Rota Inteligente — Otimização de Entregas com Algoritmos de IA

**Aluno:** Vinicius Leite  
**Disciplina:** Artificial Intelligence Fundamentals  
**Entrega:** Repositório pronta para upload no GitHub (arquivo .zip incluído)

---

## 1. Descrição do Problema
A empresa *Sabor Express* precisa otimizar rotas de entrega na região central. A cidade é modelada como um grafo: nós (bairros/pontos de entrega), arestas (ruas) e pesos (tempo médio em minutos). O objetivo é:
- Encontrar o menor caminho entre pontos (A*, BFS, DFS);
- Agrupar pedidos próximos para otimizar várias entregas por entregador (K-Means);
- Documentar e produzir outputs visuais e instruções de execução.

O repositório contém:
- Código-fonte em `src/`;
- Dados em `data/` (CSV);
- Outputs gerados em `outputs/` (imagens e logs);
- Este README com instruções e análise.

---

## 2. Estrutura do Repositório
```
rota_inteligente/
├─ src/
│  ├─ graph.py           # representação do grafo, A*, BFS, DFS
│  ├─ kmeans.py          # implementação simples de K-Means (do zero)
│  └─ main.py            # script principal que executa exemplos e gera outputs
├─ data/
│  ├─ base_graph.csv     # grafo original (do enunciado)
│  ├─ extended_graph.csv # grafo ampliado para demonstração
│  └─ deliveries.csv     # pontos de entrega (lat,long fictícios) usados no K-Means
├─ outputs/
│  ├─ graph_base.png
│  ├─ graph_extended.png
│  ├─ routes.txt
│  └─ clusters.png
└─ README.md
```

---

## 3. Como executar (passo a passo, no seu computador)

Requisitos (sugestão):
- Python 3.8+ instalado.
- Bibliotecas (recomendado instalar em um virtualenv):
```bash
python -m venv venv
source venv/bin/activate        # mac/linux
venv\Scripts\activate         # windows
pip install --upgrade pip
pip install networkx matplotlib numpy
```

Se preferir não instalar, o código é simples e auto-contido (exceto para visualização com `networkx` e `matplotlib`).

Para executar o projeto e gerar os outputs (imagens e logs):
```bash
python src/main.py
```

Os resultados serão salvos em `outputs/` e o passo a passo de cada execução aparecerá no terminal.

---

## 4. Parte Teórica (README resumida)
- **Algoritmo A\***: busca informada que combina custo real (`g`) e heurística (`h`) para estimar o custo total (`f = g + h`). Usamos heurística admissível (distância euclidiana entre coordenadas dos nós quando disponível).
- **BFS / DFS**: busca em largura e profundidade — úteis para explorar grafos sem pesos ou para encontrar caminhos quando os pesos não são relevantes.
- **K-Means**: algoritmo de clustering não supervisionado que agrupa pontos em k clusters, minimizando a soma das distâncias ao centroide de cada cluster. Usado aqui para agrupar entregas próximas e alocar a um entregador.

---

## 5. Diagrama do grafo
O projeto gera imagens (`outputs/graph_base.png` e `outputs/graph_extended.png`) com os grafos usados. Consulte essas imagens para visualizar conexões e pesos.

---

## 6. Análise dos resultados e sugestões de melhoria
- A solução demonstra que A* encontra rotas mais rápidas quando a heurística é informativa. Em grafos pequenos, a diferença para Dijkstra é sutil; em grafos maiores com heurística adequada, A* acelera a busca.
- K-Means é simples e eficiente para agrupar entregas estáticas; para roteamento dinâmico (tráfego em tempo real), considere clustering dinâmico ou métodos baseados em VRP (Vehicle Routing Problem) e MILP/heurísticos (genéticos, simulated annealing).
- Limitações: não há dados reais de tráfego; heurística baseada em coordenadas fictícias. Para produção, integrar APIs de trânsito e otimização de capacidade/tempo de entrega por veículo é recomendável.

---

## 7. Referências (sugestões do enunciado)
- Case ORION da UPS — otimização de rotas em grande escala.
- Artigos e posts sobre K-Means e otimização de logística (links no enunciado do professor).

---

## 8. Observações finais
Este repositório foi gerado automaticamente para a sua entrega. Sinta-se à vontade para editar `src/main.py` para testar com outros dados. Se quiser, posso gerar também o vídeo pitch (roteiro e sugestões de gravação) e ajudá-lo a publicar no YouTube.

---
