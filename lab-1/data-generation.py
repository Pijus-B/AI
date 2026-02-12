import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

class0_x = np.random.uniform(0, 3, 15)
class0_y = np.random.uniform(0, 3, 15)
class0 = np.column_stack((class0_x, class0_y, np.zeros(15)))

class1_x = np.random.uniform(6, 9, 15)
class1_y = np.random.uniform(6, 9, 15)
class1 = np.column_stack((class1_x, class1_y, np.ones(15)))

all_data = np.vstack((class0, class1))

plt.figure(figsize=(8, 6))
plt.scatter(class0[:, 0], class0[:, 1], color='red', label='Klasė 0')
plt.scatter(class1[:, 0], class1[:, 1], color='blue', label='Klasė 1')

plt.title('Tiesiškai atskiriamų grupių vizualizacija (n=2, m=30)')
plt.xlabel('X ašis')
plt.ylabel('Y ašis')
plt.legend()
plt.grid(True)
plt.savefig('plot.png')
plt.show()

np.savetxt(
    'data.csv',
    all_data,
    delimiter=',',
    header='x,y,label',
    comments='',
    fmt=['%.6f', '%.6f', '%d']
)

print("Duomenys sėkmingai sugeneruoti ir išsaugoti 'data.csv' faile.")
