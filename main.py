import time
import numpy as np
import matplotlib.pyplot as plt
from numba import njit

# ============================================================================
# CONFIGURAÇÃO
# ============================================================================
N = 50

print("=" * 70)
print(f"ANÁLISE DE NÚMEROS DE LUCAS (N = {N})")
print("=" * 70)

# ============================================================================
# IMPLEMENTAÇÕES
# ============================================================================

def lucas_python(n):
    """Python puro - iterativo simples"""
    if n == 0: return [2]
    if n == 1: return [2, 1]
    L = [2, 1]
    for _ in range(2, n):
        L.append(L[-1] + L[-2])
    return L

def lucas_prog_dinamica(n):
    """Programação Dinâmica - memoização com dicionário"""
    memo = {0: 2, 1: 1}
    
    def lucas_memo(i):
        if i not in memo:
            memo[i] = lucas_memo(i-1) + lucas_memo(i-2)
        return memo[i]
    
    return [lucas_memo(i) for i in range(n)]

def lucas_numpy(n):
    """NumPy com int64"""
    L = np.zeros(n, dtype=np.int64)
    if n > 0: L[0] = 2
    if n > 1: L[1] = 1
    for i in range(2, n):
        L[i] = L[i-1] + L[i-2]
    return L

@njit
def lucas_numba(n):
    """Numba JIT compilado"""
    L = np.zeros(n, dtype=np.int64)
    if n > 0: L[0] = 2
    if n > 1: L[1] = 1
    L0, L1 = 2, 1
    for i in range(2, n):
        L0, L1 = L1, L0 + L1
        L[i] = L1
    return L

# ============================================================================
# WARM-UP CORRETO DO NUMBA
# ============================================================================
print("\n🔥 Aquecendo Numba (compilação JIT)...")
# IMPORTANTE: Warm-up com o MESMO N que será usado no benchmark!
for _ in range(10):
    lucas_numba(N)  # ← Usar N, não 10!
print("✓ Numba compilado e pronto!")

# ============================================================================
# 1. GERAR SEQUÊNCIA
# ============================================================================
print(f"\n[1/2] Gerando sequência...")
lucas_seq = lucas_python(N)
print(f"✓ L_0 = {lucas_seq[0]}")
print(f"✓ L_{N-1} = {lucas_seq[-1]:,}")

# ============================================================================
# 2. BENCHMARK CORRETO
# ============================================================================
print(f"\n[2/2] Benchmark de performance...")

metodos = [
    ("Python Puro", lambda n: lucas_python(n)),
    #("Prog. Dinâmica", lambda n: lucas_prog_dinamica(n)),
    #("NumPy", lambda n: lucas_numpy(n)),
    ("Numba JIT", lambda n: lucas_numba(n)),
]

print(f"\n{'Método':<20} {'Tempo (ms)':<15} {'Speedup':<25}")
print("-" * 60)

tempos = []
for nome, func in metodos:
    # IMPORTANTE: Descartar as primeiras execuções (warm-up específico)
    for _ in range(10):
        _ = func(N)  # Warm-up individual
    
    # Agora sim, benchmark real com 100 repetições
    repeticoes = []
    for _ in range(100):
        start = time.perf_counter()
        resultado = func(N)
        end = time.perf_counter()
        repeticoes.append(end - start)
    
    tempo_medio = np.mean(repeticoes) * 1000  # ms
    tempo_min = np.min(repeticoes) * 1000
    tempos.append(tempo_medio)
    
    # Speedup
    if len(tempos) == 1:
        speedup_str = "1.00x (baseline)"
    else:
        speedup = tempos[0] / tempo_medio
        if speedup > 1:
            speedup_str = f"{speedup:.2f}x ✓ ({speedup:.2f}x mais rápido)"
        elif speedup < 1:
            slowdown = 1/speedup
            speedup_str = f"{speedup:.2f}x ✗ ({slowdown:.2f}x mais lento)"
        else:
            speedup_str = f"{speedup:.2f}x (igual)"
    
    print(f"{nome:<20} {tempo_medio:>10.6f} ms  {speedup_str}")

# ============================================================================
# 3. GRÁFICOS
# ============================================================================
print(f"\nGerando gráficos...")

fig = plt.figure(figsize=(18, 5))

# --- GRÁFICO 1: Sequência ---
ax1 = plt.subplot(1, 3, 1)
ax1.plot(range(N), lucas_seq, 'b-', linewidth=2, marker='o', markersize=5)
ax1.set_xlabel('n', fontsize=12)
ax1.set_ylabel('L_n', fontsize=12)
ax1.set_title(f'Sequência de Lucas (N={N})', fontsize=13, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.set_yscale('log')

ax1.annotate(f'L_{N-1} = {lucas_seq[-1]:,}', 
             xy=(N-1, lucas_seq[-1]), xytext=(N-15, lucas_seq[-1]*0.3),
             fontsize=10, bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7),
             arrowprops=dict(arrowstyle='->', color='red', lw=2))

# --- GRÁFICO 2: Convergência ---
ax2 = plt.subplot(1, 3, 2)
phi = (1 + np.sqrt(5)) / 2
razoes = [lucas_seq[i+1]/lucas_seq[i] for i in range(len(lucas_seq)-1)]
ax2.plot(range(1, len(razoes)+1), razoes, 'orange', linewidth=2, marker='s', markersize=5)
ax2.axhline(y=phi, color='red', linestyle='--', linewidth=2, label=f'φ = {phi:.6f}')
ax2.set_xlabel('n', fontsize=12)
ax2.set_ylabel('L_{n+1} / L_n', fontsize=12)
ax2.set_title('Convergência para φ', fontsize=13, fontweight='bold')
ax2.legend(fontsize=10)
ax2.grid(True, alpha=0.3)
ax2.set_ylim([1.5, 1.8])

erro = abs(razoes[-1] - phi)
ax2.text(N*0.6, 1.55, f'Erro: {erro:.2e}', 
         fontsize=10, bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))

# --- GRÁFICO 3: Speedup ---
ax3 = plt.subplot(1, 3, 3)
nomes = [m[0] for m in metodos]
speedups = [tempos[0] / t for t in tempos]

cores = []
for i, s in enumerate(speedups):
    if i == 0:
        cores.append('blue')
    elif s > 1.05:
        cores.append('green')
    elif s < 0.95:
        cores.append('red')
    else:
        cores.append('gray')

bars = ax3.bar(nomes, speedups, color=cores, alpha=0.7, edgecolor='black', linewidth=2)
ax3.axhline(y=1, color='red', linestyle='--', linewidth=2, alpha=0.5, label='Baseline')
ax3.set_ylabel('Speedup (x)', fontsize=12)
ax3.set_title(f'Speedup vs Python (N={N})', fontsize=13, fontweight='bold')
ax3.set_xticklabels(nomes, rotation=20, ha='right', fontsize=10)
ax3.legend(fontsize=10)
ax3.grid(True, alpha=0.3, axis='y')

for bar, speedup in zip(bars, speedups):
    height = bar.get_height()
    if speedup > 1:
        texto = f'{speedup:.2f}x\n✓'
        cor = 'darkgreen'
    elif speedup < 1:
        texto = f'{speedup:.2f}x\n✗'
        cor = 'darkred'
    else:
        texto = f'{speedup:.2f}x'
        cor = 'darkblue'
    
    ax3.text(bar.get_x() + bar.get_width()/2, height + 0.05,
             texto, ha='center', va='bottom', 
             fontsize=10, fontweight='bold', color=cor)

plt.tight_layout()
plt.savefig('lucas_benchmark_correto.png', dpi=150, bbox_inches='tight')
print("✓ Gráfico salvo!")

plt.show()

# ============================================================================
# RESUMO
# ============================================================================
print("\n" + "=" * 70)
print("RESUMO")
print("=" * 70)

ranking = sorted(zip(nomes, tempos, speedups), key=lambda x: x[1])

print(f"\n🏆 RANKING (N = {N}):\n")
for i, (nome, tempo, speedup) in enumerate(ranking, 1):
    emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else "  "
    print(f"{emoji} {i}º: {nome:<20} | {tempo:>8.6f} ms | Speedup: {speedup:>6.2f}x")

print(f"\n💡 ANÁLISE:")
print(f"  • Método mais rápido: {ranking[0][0]}")
print(f"  • Diferença max/min: {ranking[-1][1]/ranking[0][1]:.2f}x")

# Verificar se Numba realmente está otimizado
numba_idx = nomes.index("Numba JIT")
if speedups[numba_idx] > 1:
    print(f"  ✓ Numba JIT está {speedups[numba_idx]:.2f}x mais rápido (otimizado corretamente)")
else:
    print(f"  ⚠️ Numba não está otimizado (warm-up pode ter problema)")
    print(f"     Para N pequeno, overhead de compilação pode não compensar")

print("\n" + "=" * 70)
print("✓ Análise completa!")
print("=" * 70)
