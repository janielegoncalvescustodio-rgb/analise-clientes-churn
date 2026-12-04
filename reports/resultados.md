# Resultados e hipóteses de retenção

## Resumo

A base contém 7.043 clientes. Nela, 1.869 (26,54%) estão marcados como cancelados e 5.174 (73,46%) como não cancelados. A análise é exploratória e descreve associações observadas nesta amostra.

## Principais achados

- O tempo como cliente (`tenure`) é a associação numérica mais forte observada: correlação de Pearson de -0,352 com churn. A mediana de permanência foi de 10 meses para quem cancelou e 38 meses para quem permaneceu.
- Contratos mensais tiveram churn de 42,71%; contratos de dois anos, 2,83%. A força da associação entre contrato e churn foi Cramér's V = 0,410.
- A taxa observada foi 45,29% para usuários de cheque eletrônico e 15,24% para cartão automático (Cramér's V = 0,303 para método de pagamento).
- Clientes sem suporte técnico tiveram churn de 41,64%, frente a 15,17% entre os que tinham suporte. Para segurança online, as taxas foram 41,77% sem o serviço e 14,61% com o serviço.
- A taxa para clientes de fibra óptica foi 41,89%, comparada a 18,96% para DSL e 7,40% para quem não tinha internet.
- A cobrança mensal mediana foi 79,65 para cancelados e 64,43 para não cancelados. Esse contraste pode refletir diferenças de serviços e contratos; não identifica, por si só, um efeito de preço.

## Ações que a empresa poderia investigar

1. **Reforçar o acompanhamento no início da relação.** Mapear dúvidas, falhas de instalação e contatos de suporte nos primeiros meses. Testar uma jornada de boas-vindas e ajuda proativa, comparando resultados com um grupo de controle.
2. **Entender a experiência de clientes em contrato mensal.** Investigar motivos de escolha e cancelamento, reclamações e percepção de flexibilidade. Avaliar opções de contrato com benefícios claros, sem presumir que migrar clientes para contratos longos seja adequado para todos.
3. **Revisar acesso e uso de suporte técnico e segurança online.** Verificar se clientes conhecem os serviços, conseguem ativá-los e recebem suporte satisfatório. Testar melhorias de comunicação ou atendimento e medir impacto em retenção e satisfação.
4. **Investigar o fluxo de pagamento por cheque eletrônico.** Verificar falhas, fricção, preferência e perfil de uso antes de propor alternativas. Oferecer opções de pagamento de forma neutra e medir adesão e retenção.
5. **Testar mudanças antes de ampliá-las.** Usar pilotos com grupo de comparação e acompanhar churn, receita líquida, custo de incentivos, satisfação e efeitos em diferentes segmentos. Evitar descontos indiscriminados sem medir custo e resultado incremental.

## Interpretação e limitações

Os percentuais e métricas acima são associações descritivas, não efeitos causais. As comparações são individuais e não controlam simultaneamente diferenças entre clientes. Características relacionadas — por exemplo, serviços de suporte, segurança e tipo de internet — podem refletir padrões de contratação em comum. A base é um conjunto público de exemplo, sem período de observação detalhado nem histórico de intervenções de retenção; portanto, os achados não garantem resultados em uma operadora ou período diferente.

As 11 ausências em `TotalCharges` foram convertidas em valores ausentes para as análises numéricas. `customerID` foi excluído das análises e não aparece nas tabelas agregadas.
