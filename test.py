import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randint(0,9,size=(10000, 1000)))
print(df)
df.to_csv('puzzle_input.txt', header=None, index=None, sep=' ', mode='a')
