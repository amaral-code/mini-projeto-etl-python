import pandas as pd
from sqlalchemy import create_engine
import pandas as pd # Importe novamente, se necessário

# Dados de exemplo: Foco na Qualidade dos Dados (QoD)
dados = {
    'ID_Registro': [101, 102, 103, 104, 105],
    'Nome_Aluno': ['maria silva', 'joao perez', 'Ana souza', 'Pedro Santos', 'Luisa Oliveira'],
    'Pontuacao': [95.5, '88', 75, '60.5', 92],
    'Status': ['aprovado', 'APROVADO', 'Reprovado', None, 'Aprovado'],
    'Data_Inscricao': ['2025-01-15', '2025-01-10', '15/01/2025', '2025-01-20', '2025/01/25']
}

df_bruto = pd.DataFrame(dados)

print("--- DataFrame Bruto (Fonte de Dados) ---")
print(df_bruto)



# 1. Limpeza de Tipos (Conversão para numérico)
df_bruto['Pontuacao'] = pd.to_numeric(df_bruto['Pontuacao'])

# 2. Padronização de Texto (Transformar Status para minúsculas)
df_bruto['Status'] = df_bruto['Status'].str.lower()
# Preencher valores nulos (None) com uma categoria (ex: 'pendente')
df_bruto['Status'] = df_bruto['Status'].fillna('pendente')

# 3. Engenharia de Features (Criar a categoria de performance)
def classificar_pontuacao(nota):
    if nota >= 90:
        return 'A'
    elif nota >= 70:
        return 'B'
    else:
        return 'C'

df_bruto['Categoria_Pontuacao'] = df_bruto['Pontuacao'].apply(classificar_pontuacao)

print("\n--- DataFrame Transformado ---")
print(df_bruto)




# Certifique-se de que o df_bruto está transformado aqui (Passo 2)

# 1. Cria a Engine (o "motor" de conexão)
# 'sqlite:///data_science.db' cria o arquivo do banco se ele não existir
engine = create_engine('sqlite:///data_science.db')

# 2. Carrega o DataFrame no SQLite
# if_exists='replace': Se a tabela já existir, ela será substituída.
# index=False: Não adiciona o índice do DataFrame como uma coluna.
try:
    df_bruto.to_sql('alunos_limpos', con=engine, if_exists='replace', index=False)
    print("\n✅ Sucesso: Os dados foram carregados na tabela 'alunos_limpos' do banco 'data_science.db'!")

    # 3. VERIFICAÇÃO 1: Consultar de volta com Python/Pandas (Teste Rápido)
    df_verificacao = pd.read_sql('SELECT * FROM alunos_limpos', con=engine)
    print("\n--- Verificação no Python (Dados Carregados) ---")
    print(df_verificacao.head())
    
except Exception as e:
    print(f"\n❌ Erro na carga de dados: {e}")



import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

# Conectar ao banco de dados que você acabou de criar
engine = create_engine('sqlite:///data_science.db')

# Ler os dados limpos
df_limpo = pd.read_sql('SELECT * FROM alunos_limpos', con=engine)

# Contagem de valores para o gráfico
contagem_categorias = df_limpo['Categoria_Pontuacao'].value_counts().sort_index()

# Criar o gráfico de barras
plt.figure(figsize=(6, 4))
contagem_categorias.plot(kind='bar', color=['#4CAF50', '#FFC107', '#F44336'])

# Títulos e Rótulos
plt.title('Distribuição de Performance dos Alunos')
plt.xlabel('Categoria de Pontuação')
plt.ylabel('Contagem de Alunos')
plt.xticks(rotation=0) # Manter os rótulos horizontais
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Mostrar o gráfico (Aparecerá em uma janela separada ou inline no Jupyter)
plt.show()

print("\nGráfico de Análise Rápida Gerado!")

import pandas as pd
from sqlalchemy import create_engine

# Conectar ao banco de dados existente
engine = create_engine('sqlite:///data_science.db')

# Definir a consulta SQL para extrair dados específicos
# O SQL busca os aprovados (Status = 'aprovado') E com melhor nota (Categoria = 'A')
sql_query = """
SELECT 
    Nome_Aluno,
    Pontuacao,
    Categoria_Pontuacao
FROM 
    alunos_limpos
WHERE 
    Status = 'aprovado' AND Categoria_Pontuacao = 'A'
ORDER BY 
    Pontuacao DESC;
"""

# Executar a consulta e carregar o resultado em um novo DataFrame
df_analise = pd.read_sql(sql_query, con=engine)

print("\n--- Resultado da Consulta SQL (Alunos Aprovados com Nota 'A') ---")
print(df_analise)

import pandas as pd
from sqlalchemy import create_engine

# Conectar ao banco de dados
engine = create_engine('sqlite:///data_science.db')

# Consulta SQL para calcular a média da pontuação agrupada por categoria
sql_query_agregada = """
SELECT 
    Categoria_Pontuacao,
    AVG(Pontuacao) AS Media_Pontuacao,
    COUNT(ID_Registro) AS Total_Alunos
FROM 
    alunos_limpos
GROUP BY 
    Categoria_Pontuacao
ORDER BY 
    Media_Pontuacao DESC;
"""

# Executar a consulta
df_agregado = pd.read_sql(sql_query_agregada, con=engine)

print("\n--- Insight Final: Média da Pontuação por Categoria ---")
print(df_agregado)