## 📊 Mini Projeto ETL: Análise e Agregação de Performance de Alunos

Este projeto demonstra a criação de um **pipeline de Extração, Transformação e Carga (ETL)** de dados, utilizando **Python** e **SQL** para limpar, analisar e persistir informações. O foco é simular um processo de análise de desempenho educacional.

---

### 🌟 Motivação e Relevância

Este trabalho valida a proficiência em técnicas de **Data Wrangling** (limpeza de dados) e **Análise SQL**, habilidades essenciais para um Cientista de Dados e Analista de Business Intelligence, com aplicação direta em sistemas de monitoramento e intervenção, como o projeto "The Midnight Mentor".

---

### 🛠️ Tecnologias Utilizadas

| Categoria | Ferramenta | Uso no Projeto |
| :--- | :--- | :--- |
| **Linguagem Principal** | **Python** | Orquestração de todo o pipeline. |
| **Manipulação de Dados** | **Pandas** | Limpeza, padronização e Engenharia de Features. |
| **Banco de Dados** | **SQLAlchemy** / **SQLite** | Persistência e consultas dos dados limpos. |
| **Visualização** | **Matplotlib** | Geração de gráfico de barras para *insights*. |

---

### 🏗️ Estrutura do Pipeline (ETL + Análise)

O script `code.py` executa o seguinte fluxo:

1.  **E (Extração):** Criação de um **DataFrame** simulado com dados brutos e inconsistentes (ex: tipos mistos, valores nulos, textos não padronizados).
2.  **T (Transformação):** Limpeza de dados (conversão de tipos, tratamento de nulos, padronização de texto) e criação da *feature* **`Categoria_Pontuacao`** (A, B, C).
3.  **L (Carga):** Os dados transformados são carregados na tabela `alunos_limpos` no banco de dados **`data_science.db`**.
4.  **Análise e Visualização:**
    * **Consulta SQL (`WHERE`):** Filtra alunos de alta performance (`Categoria = 'A'`).
    * **Agregação SQL (`GROUP BY`):** Calcula a **média da pontuação** por categoria (Insight Final).
    * **Matplotlib:** Gera um gráfico da distribuição de categorias.

---

### 💡 Insight Chave Gerado

A análise final calculou a média de pontuação por categoria, validando a eficácia da classificação e provando que o processo de agregação funciona:

| Categoria | Média de Pontuação | Total de Alunos |
| :--- | :--- | :--- |
| **A** | $93.75$ | 2 |
| **B** | $81.50$ | 2 |
| **C** | $60.50$ | 1 |

---

### ⚙️ Como Executar

1.  **Instale as dependências:**
    ```bash
    pip install pandas sqlalchemy matplotlib
    ```
2.  **Execute o script Python:**
    ```bash
    python code.py
    ```

Ao rodar, o script irá criar o arquivo **`data_science.db`** na mesma pasta e exibir o resultado das consultas SQL e o gráfico de análise.