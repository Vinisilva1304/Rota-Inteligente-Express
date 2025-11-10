# **Relatório Técnico — Projeto "Rota Inteligente"**
**Aluno:** Vinicius Leite  
**Curso:** Bacharelado em Ciência da Computação  
**Disciplina:** Fundamentos de Inteligência Artificial  
**Professor:** [Nome do professor, se aplicável]  
**Instituição:** [Nome da Universidade]  
**Local:** [Cidade/UF]  
**Ano:** 2025  

---

## **1. Introdução**
O presente relatório descreve o desenvolvimento de um projeto aplicado de Inteligência Artificial (IA), denominado *Rota Inteligente*, cujo objetivo é demonstrar a aplicação de algoritmos clássicos de busca e aprendizado não supervisionado para otimização de rotas de entrega em uma empresa fictícia de logística chamada **Sabor Express**.

A proposta visa integrar conceitos fundamentais de IA — tais como agentes inteligentes, grafos, heurísticas e aprendizado de máquina — em uma aplicação prática capaz de encontrar o melhor caminho entre pontos e agrupar entregas de forma eficiente.  

---

## **2. Fundamentação Teórica**
### 2.1 Inteligência Artificial
A Inteligência Artificial (IA) é o ramo da ciência da computação que busca desenvolver sistemas capazes de executar tarefas que, até então, exigiam inteligência humana. De acordo com Russell e Norvig (2021), a IA abrange diversas subáreas, incluindo **aprendizado de máquina**, **visão computacional** e **representação de conhecimento**.

### 2.2 Algoritmos de Busca
Os algoritmos de busca são empregados para encontrar soluções em espaços de estados, sendo amplamente utilizados em problemas de otimização de rotas. Entre os mais conhecidos estão:
- **BFS (Breadth-First Search):** realiza uma busca em largura, explorando todos os nós vizinhos de forma nivelada;
- **DFS (Depth-First Search):** realiza uma busca em profundidade, explorando caminhos até o fim antes de retroceder;
- **A\* (A-star):** algoritmo de busca informada que combina o custo real do caminho percorrido (*g(n)*) com uma estimativa heurística (*h(n)*) para encontrar o caminho mais curto de forma eficiente.

### 2.3 Aprendizado Não Supervisionado e K-Means
O algoritmo **K-Means** é um método de *clustering* (agrupamento) não supervisionado. Ele visa dividir um conjunto de dados em *k* grupos de modo que os elementos de cada grupo sejam os mais próximos possíveis entre si, considerando uma métrica de distância (geralmente a euclidiana).  
Essa técnica é particularmente útil para **agrupar pontos de entrega próximos**, otimizando a alocação de entregadores ou veículos.

---

## **3. Desenvolvimento do Projeto**
O projeto foi implementado em linguagem Python e estruturado de forma modular, contendo diretórios separados para código-fonte (`src/`), dados (`data/`) e resultados (`outputs/`).

### 3.1 Estrutura de Dados e Grafos
Os grafos foram representados a partir de arquivos CSV contendo os nós (bairros) e arestas (ruas) com seus respectivos pesos (tempo médio de deslocamento em minutos). O grafo é carregado pela função `read_graph_from_csv()` e manipulado com a biblioteca *NetworkX*.

### 3.2 Implementação dos Algoritmos
- **A\***: calcula o caminho mais curto entre dois pontos, considerando custo e heurística (distância euclidiana entre coordenadas fictícias).
- **BFS e DFS**: aplicados para fins comparativos e testes de conectividade.
- **K-Means**: agrupamento de coordenadas de entregas simuladas, com visualização dos *clusters* e centróides.

### 3.3 Execução e Geração de Resultados
O script principal (`src/main.py`) executa o processo de forma automatizada, produzindo saídas gráficas e textuais:
- `outputs/graph_base.png`: grafo do cenário básico;
- `outputs/graph_extended.png`: grafo ampliado;
- `outputs/clusters.png`: resultado do agrupamento de entregas;
- `outputs/routes.txt`: caminhos e custos calculados.

---

## **4. Resultados e Discussão**
Os experimentos demonstraram que o algoritmo **A\*** encontra rotas mais curtas de forma eficiente quando uma heurística adequada é empregada. Comparativamente, **BFS** e **DFS** percorrem o grafo sem considerar o custo, sendo menos eficientes para problemas de otimização.

O método **K-Means** mostrou-se eficaz para agrupar entregas geograficamente próximas, indicando possíveis zonas de atendimento para diferentes veículos. Esse tipo de agrupamento é fundamental em sistemas logísticos modernos, como o *ORION* da UPS, citado no enunciado.

---

## **5. Conclusão**
O projeto *Rota Inteligente* apresentou uma aplicação prática dos fundamentos de IA, abrangendo tanto algoritmos de busca quanto de aprendizado de máquina. A estrutura modular e o código em Python tornam o projeto de fácil execução, compreensão e expansão.

Como proposta de trabalhos futuros, recomenda-se:
- Implementar o algoritmo de **Dijkstra** para comparação formal com o A\*;
- Integrar APIs de trânsito em tempo real (ex.: Google Maps) para ajustar pesos dinamicamente;
- Aplicar heurísticas adaptativas ou algoritmos genéticos para otimização de rotas em grande escala.

---

## **6. Referências**

- RUSSELL, Stuart; NORVIG, Peter. *Artificial Intelligence: A Modern Approach*. 4. ed. Pearson, 2021.  
- MITCHELL, Tom M. *Machine Learning*. McGraw-Hill, 1997.  
- LLOYD, Stuart P. *Least squares quantization in PCM*. IEEE Transactions on Information Theory, 1982.  
- UPS. *ORION: On-Road Integrated Optimization and Navigation*. UPS Pressroom, 2024.  
- OPENAI. *Guia de Fundamentos de Inteligência Artificial*. Disponível em: <https://openai.com/research>. Acesso em: nov. 2025.

---

**Anexo:** O projeto completo encontra-se na pasta `rota_inteligente_v2/`, pronto para envio ao GitHub ou submissão acadêmica.
