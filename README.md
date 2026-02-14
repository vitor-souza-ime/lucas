
# Lucas Sequence Analysis

Este repositório contém uma implementação em **Python** para análise da **sequência de Lucas**, incluindo:

* Geração de números de Lucas usando **Python puro** (precisão ilimitada).
* Implementações para **NumPy** e **Numba** (JIT) para comparação de performance em valores menores de `n`.
* Visualizações gráficas:

  * Sequência de Lucas
  * Razão entre termos consecutivos (L_{n+1}/L_n) e convergência para a **Razão Áurea (~1.618)**
  * Comparação de tempos de execução e **speed-up relativo** entre métodos

O arquivo principal é `main.py`, que contém todo o código.

---

## Estrutura do Repositório

```
lucas/
│
├── main.py          # Código principal com geração, benchmark e gráficos
├── README.md        # Este arquivo
└── requirements.txt # Bibliotecas necessárias (opcional)
```

---

## Requisitos

* Python >= 3.8
* Bibliotecas:

  * numpy
  * matplotlib
  * numba

Você pode instalar as dependências usando:

```bash
pip install numpy matplotlib numba
```

---

## Uso

Execute o script principal:

```bash
python main.py
```

Isso irá:

1. Gerar a sequência de Lucas até `n = 1000` usando Python seguro.
2. Calcular a razão (L_{n+1}/L_n) para observar convergência para a Razão Áurea.
3. Executar benchmark de tempo entre métodos Iterativo, NumPy e Numba (para n seguro).
4. Plotar gráficos da sequência, da razão e da comparação de tempos/speed-up.
5. Imprimir na CLI os **tempos de execução** e o **speed-up relativo**.

---

## Exemplo de saída

```
Iterativo: 0.000012 s
NumPy: 0.000092 s
Numba: 0.000013 s

--- Speed-up relativo ---
Iterativo: 1.000x mais rápido que o Iterativo
NumPy: 0.130x mais rápido que o Iterativo
Numba: 0.923x mais rápido que o Iterativo
```

Os gráficos exibem:

1. Primeiros `n` números de Lucas.
2. Razão entre termos consecutivos (L_{n+1}/L_n).
3. Comparação de tempos e speed-up relativo.

---

## Referências

* [Wikipedia – Lucas Numbers](https://en.wikipedia.org/wiki/Lucas_number)
* Python, NumPy e Numba documentação oficial

