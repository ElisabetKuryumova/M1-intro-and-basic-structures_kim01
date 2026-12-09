import matplotlib.pyplot as plt
import math

n_vals = [100, 300, 1000, 3000, 10000]
h_rand = [12, 16, 25, 26, 28]
h_ord = [99, 299, 999, 2999, 9999]
log2_n = [math.log2(n) for n in n_vals]

plt.figure(figsize=(10, 6))

# Строим наши замеры
plt.plot(n_vals, h_rand, marker='o', label='Случайное BST (h)', color='blue')
plt.plot(n_vals, h_ord, marker='s', label='Упорядоченное BST (h)', color='red')

# Строим опорные линии
plt.plot(n_vals, log2_n, linestyle='--', label='log2(n)', color='green')
plt.plot(n_vals, n_vals, linestyle=':', label='n (линейная)', color='black')

plt.xlabel('Количество узлов (n)')
plt.ylabel('Высота дерева (h)')
plt.title('Эксперимент: высота BST от порядка вставки')
plt.legend()
plt.grid(True, which="both", ls="--")
plt.tight_layout()

plt.savefig('bst_height_plot.png', dpi=150)
plt.show()