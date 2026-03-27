# main.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Ensure results folder exists
os.makedirs("results", exist_ok=True)

# Load dataset
df = pd.read_csv("data/resistance_data.csv")  # Make sure this path is correct

# -------------------------------
# 1. Distribution of Resistance Levels
# -------------------------------
sns.set(style="whitegrid")
plt.figure(figsize=(6,4))
sns.countplot(
    data=df,
    x='Resistance_Level',
    hue='Resistance_Level',
    dodge=False,
    palette="viridis",
    legend=False
)
plt.title("Distribution of Resistance Levels")
plt.xlabel("Resistance Level")
plt.ylabel("Number of Strains")
plt.tight_layout()
plt.savefig("results/resistance_distribution.png")
plt.close()

# -------------------------------
# 2. Resistance Pattern Analyzer (stacked bar chart)
# -------------------------------
pattern_df = df.groupby(['Antibiotic', 'Resistance_Level']).size().unstack(fill_value=0)
print("\nResistance patterns per antibiotic:")
print(pattern_df)

pattern_df.plot(kind='bar', stacked=True, figsize=(8,5), colormap='viridis')
plt.title("Resistance Levels per Antibiotic")
plt.xlabel("Antibiotic")
plt.ylabel("Number of Strains")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("results/resistance_pattern.png")
plt.close()

# -------------------------------
# 3. Resistance Score / Predictor
# -------------------------------
score_map = {"Low": 1, "Medium": 2, "High": 3}
df['Resistance_Score'] = df['Resistance_Level'].map(score_map)

score_df = df.groupby('Antibiotic')['Resistance_Score'].mean().sort_values(ascending=False)
print("\nAverage Resistance Score per Antibiotic:")
print(score_df)

# Visualize average resistance score
plt.figure(figsize=(8,5))
sns.barplot(x=score_df.index, y=score_df.values, palette="viridis")
plt.title("Average Resistance Score per Antibiotic")
plt.xlabel("Antibiotic")
plt.ylabel("Average Resistance Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("results/average_resistance_score.png")
plt.close()