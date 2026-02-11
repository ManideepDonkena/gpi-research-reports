
import os
import json
import glob
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import confusion_matrix

INPUT_DIR = "../data/raw_sessions"

def analyze_phenotypes():
    files = glob.glob(os.path.join(INPUT_DIR, "*.json"))
    records = []
    
    for f in files:
        with open(f, 'r') as file:
            data = json.load(file)
            meta = data['metadata']
            
            records.append({
                "GroundTruth": data.get('groundTruth'),
                "Time_Sec": meta['totalTimeMs'] / 1000,
                "Cursor_Dist": meta['totalCursorDistPx'],
                "Ans_Changes": meta['totalAnswerChanges']
            })
            
    df = pd.DataFrame(records)
    print(f"Loaded {len(df)} sessions.")
    
    # 1. Descriptive Stats by Group
    print("\n--- Mean Behavioral Signals by Guna ---")
    print(df.groupby('GroundTruth').mean())
    
    # 2. Unsupervised Clustering (Blind Phenotyping)
    # Can we recover the Guna groups purely from behavior?
    X = df[['Time_Sec', 'Cursor_Dist', 'Ans_Changes']]
    kmeans = KMeans(n_clusters=3, random_state=42)
    df['Cluster'] = kmeans.fit_predict(X)
    
    # Evaluate Clustering
    print("\n--- Clustering Confusion Matrix (Ground Truth vs Behavioral Cluster) ---")
    # Note: Cluster labels (0,1,2) are arbitrary, so we map them to Gunas manually for display or just show confusion
    print(pd.crosstab(df['GroundTruth'], df['Cluster']))
    
    # 3. Visualization
    plt.figure(figsize=(10, 6))
    
    # Map colors
    color_map = {'Sattva': 'gold', 'Rajas': 'red', 'Tamas': 'grey'}
    colors = df['GroundTruth'].map(color_map)
    
    plt.scatter(df['Time_Sec'], df['Cursor_Dist'], c=colors, alpha=0.6, edgecolors='w')
    
    plt.xlabel("Response Time (Seconds)")
    plt.ylabel("Cursor Distance (Pixels)")
    plt.title("Digital Phenotypes: Behavioral Clustering of Guna Traits")
    plt.grid(True, linestyle='--', alpha=0.3)
    
    # Legend hack
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', markerfacecolor='gold', label='Sattva (Balanced)'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor='red', label='Rajas (Restless)'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor='grey', label='Tamas (Lethargic)')
    ]
    plt.legend(handles=legend_elements)
    
    plt.savefig("digital_phenotyping_plot.png")
    print("Saved digital_phenotyping_plot.png")

if __name__ == "__main__":
    analyze_phenotypes()
