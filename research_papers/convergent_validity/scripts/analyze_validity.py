
import os
import json
import glob
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

INPUT_DIR = "../data/raw_sessions"

# Score Parsing Logic
BFI_REVERSE = {
    "BF1": True, "BF2": False, "BF3": True, "BF4": True, "BF5": True,
    "BF6": False, "BF7": True, "BF8": False, "BF9": False, "BF10": False
}

BFI_TRAITS = {
    "Extraversion": ["BF1", "BF6"],
    "Agreeableness": ["BF2", "BF7"],
    "Conscientiousness": ["BF3", "BF8"],
    "Neuroticism": ["BF4", "BF9"],
    "Openness": ["BF5", "BF10"]
}

def analyze_validity():
    files = glob.glob(os.path.join(INPUT_DIR, "*.json"))
    records = []
    
    for f in files:
        with open(f, 'r') as file:
            data = json.load(file)
            gr = data['gunaResponses']
            bfr = data['bigFiveResponses']
            
            # Guna Means (1-5)
            sattva = np.mean([gr[k] for k in gr if k.startswith('S')])
            rajas = np.mean([gr[k] for k in gr if k.startswith('R')])
            tamas = np.mean([gr[k] for k in gr if k.startswith('T')])
            
            # Big Five Means (1-5)
            rec = {"Sattva": sattva, "Rajas": rajas, "Tamas": tamas}
            
            for trait, items in BFI_TRAITS.items():
                vals = []
                for iid in items:
                    v = bfr[iid]
                    if BFI_REVERSE.get(iid): v = 6 - v
                    vals.append(v)
                rec[trait] = np.mean(vals)
                
            records.append(rec)
            
    df = pd.DataFrame(records)
    print(f"Loaded {len(df)} sessions.")
    
    # 1. Internal Consistency (Simple Check)
    # Ideally we'd calculate Cronbach's Alpha, but simple correlation will suffice for now
    print("\n--- Descriptive Stats ---")
    print(df.describe().round(2))
    
    # 2. Convergent Validity Heatmap
    corr = df.corr()
    
    # Filter matrix to show Guna vs Big Five only
    gunas = ["Sattva", "Rajas", "Tamas"]
    big5 = ["Extraversion", "Agreeableness", "Conscientiousness", "Neuroticism", "Openness"]
    
    sub_corr = corr.loc[gunas, big5]
    print("\n--- Correlation Matrix (Guna vs Big Five) ---")
    print(sub_corr.round(2))
    
    # Plot
    plt.figure(figsize=(10, 6))
    plt.imshow(sub_corr, cmap='coolwarm', vmin=-1, vmax=1)
    plt.colorbar()
    
    # Add labels
    plt.xticks(range(len(big5)), big5, rotation=45, ha='right')
    plt.yticks(range(len(gunas)), gunas)
    
    for i in range(len(gunas)):
        for j in range(len(big5)):
            text = f"{sub_corr.iloc[i, j]:.2f}"
            plt.text(j, i, text, ha='center', va='center', color='black')
            
    plt.title("Convergent Validity: Triguna vs Big Five")
    plt.tight_layout()
    plt.savefig("validity_heatmap.png")
    print("Saved validity_heatmap.png")

if __name__ == "__main__":
    analyze_validity()
