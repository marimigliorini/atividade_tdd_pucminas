# Detecção de Outliers com IQR - Atividade TDD

Este repositório demonstra a implementação de uma função de detecção de outliers usando o método do **IQR (Interquartile Range)**, seguindo o ciclo **TDD completo** (Red → Green → Refactor). Também inclui testes de propriedade com Hypothesis e prova de que o teste pega um bug real.

---

## Relato passo a passo

### 1. RED – Teste inicial falhando
Primeiro escrevemos um teste simples que espera detectar o valor `100` como outlier.  
Como a função ainda não existe, o teste falha.

![alt text](./images/tdd_red.png)


### 2. GREEN – Código mínimo que faz passar
Foi implementada a função ```detect_outliers_iqr``` com a regra de Tukey (1.5 × IQR) e agora o teste passa corretamente.

![alt text](./images/tdd_green.png)


### 3. REFACTOR – Melhorias na função desenvolvida
A função ```detect_outliers_iqr``` foi refatorada para tratar casos de ```NaN```, ```inf``` e listas vazias, deixando a função mais robusta.

![alt text](./images/tdd_refactor.png)


### 4. Teste de Propriedade (Hypotesis)
Nesta etapa foi criado um teste metamórfico: ao inserir um valor absurdamente grande, ele deve ser detectado como outlier.
O Hypothesis gera várias listas automaticamente e valida a propriedade.

![alt text](./images/tdd_test_property.png)


### 5. Bug proposital
Uma versão com bug da função ```detect_outliers_iqr``` foi implementada com o nome ```detect_outliers_iqr_buggy```. Os mesmos testes desenvolvidos anteriormente foram aplicados e observa-se que o teste de propriedade falha, provando que ele realmente identifica esse bug.

![alt text](./images/tdd_buggy.png)


---

## Decisões de Design

- **NaN/inf:** removidos antes do cálculo para não quebrar o percentile.

- **Lista vazia:** retorna lista vazia.

- **Empates:** percentis lidam naturalmente com valores repetidos.

- **Critério de outlier:** Tukey’s rule (1.5 × IQR).

- **Robustez:** aceita floats e ints misturados.


---

## Como executar:

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Rode os testes:
```bash
pytest -v
```

---

## Resultado Esperado:

- Testes unitários passam.

- Teste de propriedade confirma que valores extremos são detectados.

- Versão bugada falha no teste, provando a validade da abordagem.