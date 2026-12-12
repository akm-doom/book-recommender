import kagglehub
from kagglehub import KaggleDatasetAdapter

# Replace with the actual filename from the Kaggle dataset
file_path = "books.csv"

df = kagglehub.dataset_load(
  KaggleDatasetAdapter.PANDAS,
  "dylanjcastillo/7k-books-with-metadata",
  file_path,
)


# save the full list to books.csv; to_csv returns None, so don't assign its result
df.to_csv("books.csv", index=False)
books = df

import seaborn as sns
import matplotlib.pyplot as plt

'''
ax = plt.axes()
sns.heatmap(books.isna().transpose(),cbar=False,ax=ax)

plt.xlabel("Columns")
plt.ylabel("Missing Values")
plt.tight_layout()
plt.show()

'''
