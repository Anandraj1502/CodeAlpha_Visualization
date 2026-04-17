import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("quotes.csv")

# Count number of quotes per author
author_counts = data['Author'].value_counts()

# 1. Bar Chart
plt.figure(figsize=(8,5))
author_counts.plot(kind='bar')
plt.title("Number of Quotes per Author")
plt.xlabel("Author")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# 2. Pie Chart
plt.figure(figsize=(6,6))
author_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Distribution of Quotes by Author")
plt.ylabel("")
plt.show()

# 3. Seaborn Count Plot
plt.figure(figsize=(8,5))
sns.countplot(x='Author', data=data)
plt.title("Author Frequency (Seaborn)")
plt.xticks(rotation=45)
plt.show()