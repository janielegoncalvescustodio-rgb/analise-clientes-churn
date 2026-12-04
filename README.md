# Análise exploratória de churn de clientes

Projeto de portfólio em Python para investigar quais características e comportamentos aparecem associados ao cancelamento de clientes de telecomunicações e transformar os achados em hipóteses de retenção a investigar.

## Base de dados

Usamos a amostra pública **Telco Customer Churn** publicada no [repositório da IBM](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv). O repositório está arquivado. O script de carregamento baixa o CSV para `data/raw/` quando o arquivo ainda não existe.

A base contém 7.043 registros e 21 colunas. Significado das colunas:

| Coluna(s) | Significado |
| --- | --- |
| `customerID` | Identificador do registro/cliente; excluído das análises. |
| `gender` | Gênero registrado na amostra (`Female` ou `Male`). |
| `SeniorCitizen` | Indicador 0/1 de cliente idoso, conforme codificado na base. |
| `Partner`, `Dependents` | Indicadores de parceiro(a) e dependentes (`Yes`/`No`). |
| `tenure` | Tempo de relacionamento em meses. |
| `PhoneService`, `MultipleLines` | Serviço telefônico e indicador de múltiplas linhas; `No phone service` é uma categoria própria. |
| `InternetService` | Tipo de serviço de internet (`DSL`, `Fiber optic` ou `No`). |
| `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport` | Indicadores de segurança online, backup, proteção de dispositivo e suporte técnico; podem incluir `No internet service`. |
| `StreamingTV`, `StreamingMovies` | Indicadores de serviços de streaming; podem incluir `No internet service`. |
| `Contract` | Tipo de contrato (`Month-to-month`, `One year` ou `Two year`). |
| `PaperlessBilling` | Indicador de faturamento sem papel. |
| `PaymentMethod` | Método de pagamento registrado. |
| `MonthlyCharges` | Cobrança mensal. |
| `TotalCharges` | Total acumulado de cobranças. Espaços em branco são convertidos em ausentes nas análises numéricas. |
| `Churn` | Rótulo de cancelamento: `Yes` ou `No`. |

## Método

1. Carregar a base e inspecionar dimensões, colunas e tipos.
2. Verificar ausências, duplicatas e distribuições; converter `TotalCharges` em número, tratando espaços em branco como valores ausentes.
3. Comparar grupos com estatísticas descritivas e taxas de churn por categoria.
4. Medir associações simples: Cramér's V para características categóricas e correlação de Pearson com o indicador 0/1 de churn para variáveis numéricas.
5. Interpretar as métricas como associações exploratórias, sem atribuir causalidade.

## Resultados observados

- 1.869 clientes (26,54%) estão marcados como churn; 5.174 (73,46%) como não churn.
- Foram encontradas 11 ausências em `TotalCharges` (0,16% da base), nenhuma linha completa duplicada e nenhum `customerID` repetido.
- `tenure` teve correlação de -0,352 com churn; a mediana foi 10 meses para cancelados e 38 para não cancelados.
- Contratos mensais tiveram taxa de churn de 42,71%, contra 2,83% em contratos de dois anos (Cramér's V = 0,410).
- Cheque eletrônico teve taxa de churn de 45,29%; cartão automático, 15,24% (Cramér's V = 0,303 para método de pagamento).
- As taxas também foram maiores entre clientes sem suporte técnico (41,64%) e sem segurança online (41,77%), comparados aos clientes com esses serviços (15,17% e 14,61%).

Os resultados variam nesta amostra e não demonstram que contrato, suporte, segurança, preço ou método de pagamento causem churn. Veja [relatório de resultados e hipóteses de retenção](reports/resultados.md).

## Visualizações e tabelas

- `reports/figuras/comparacao_churn.png`: distribuições numéricas e taxas de churn por algumas categorias.
- `reports/figuras/forca_associacoes.png`: força das associações categóricas e numéricas em escalas separadas.
- `reports/tabelas/`: tabelas CSV de qualidade, distribuições, comparações e associações.

## Limitações

- A base é uma amostra pública de exemplo; detalhes de coleta, período, população e representatividade são limitados.
- Não há série temporal detalhada nem histórico de ofertas ou intervenções de retenção.
- As comparações e associações são univariadas e não controlam diferenças entre clientes. Características de serviços podem estar relacionadas entre si.
- `TotalCharges` tem 11 valores ausentes e análises que usam essa coluna consideram 7.032 registros.
- Taxas de grupos pequenos ou de uma única categoria devem ser lidas junto com seus tamanhos amostrais.
- Resultados não devem ser generalizados automaticamente para uma operadora real ou para outros períodos.

## Privacidade

`customerID` é usado somente para verificar duplicatas e é excluído das análises e tabelas agregadas. O CSV bruto é baixado localmente e está excluído do controle de versão por `.gitignore`; não publique dados individuais. A base é pública, mas evite reutilizar identificadores ou anexar dados pessoais adicionais.

## Requisitos e execução

Requisitos: Python 3.10 ou superior e conexão à internet na primeira execução para baixar o CSV.

No PowerShell, a partir da pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe .\src\01_carregar_dados.py
.\.venv\Scripts\python.exe .\src\02_qualidade_dados.py
.\.venv\Scripts\python.exe .\src\03_comparar_churn.py
.\.venv\Scripts\python.exe .\src\04_associacoes.py
```

Os scripts criam `data/raw/`, `reports/tabelas/` e `reports/figuras/` quando necessário. Se o CSV já foi baixado, as etapas analíticas não precisam de conexão à internet.

## Estrutura

```text
.
├── data/raw/                  # CSV local (ignorado pelo Git)
├── reports/
│   ├── figuras/               # Gráficos PNG
│   ├── tabelas/               # Resultados agregados CSV
│   └── resultados.md          # Síntese e hipóteses de retenção
├── src/
│   ├── 01_carregar_dados.py
│   ├── 02_qualidade_dados.py
│   ├── 03_comparar_churn.py
│   └── 04_associacoes.py
└── requirements.txt
```
