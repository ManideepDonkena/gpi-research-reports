
import json
import random
import os
import numpy as np

OUTPUT_DIR = "../data/raw_sessions"
NUM_SESSIONS = 300

def generate_session(session_id):
    # 1. Assign Ground Truth Guna (Dominant Trait)
    # We force a dominant trait to see if behavior clusters correctly
    ground_truth = random.choice(['Sattva', 'Rajas', 'Tamas'])
    
    # 2. Simulate Behavioral Metadata based on Ground Truth
    # Simulation Logic:
    # Rajas -> Restless (High Cursor, High Jitter), Impulsive (Fast Time), Indecisive (High Changes)
    # Tamas -> Lethargic (Low Cursor), Slow (Slow Time), Passive (Low Changes)
    # Sattva -> Balanced (Moderate Cursor), Deliberate (Moderate Time), Stable (Low/Mod Changes)
    
    if ground_truth == 'Rajas':
        time_ms = int(random.normalvariate(25000, 5000)) # Fast (25s avg)
        cursor_dist = int(random.normalvariate(12000, 2000)) # High movement
        answer_changes = int(max(0, random.normalvariate(4, 1.5))) # High switching
        
    elif ground_truth == 'Tamas':
        time_ms = int(random.normalvariate(90000, 15000)) # Slow (90s avg)
        cursor_dist = int(random.normalvariate(1500, 500)) # Low movement
        answer_changes = int(max(0, random.normalvariate(0.5, 0.5))) # Very low switching
        
    else: # Sattva
        time_ms = int(random.normalvariate(45000, 8000)) # Moderate (45s avg)
        cursor_dist = int(random.normalvariate(5000, 1000)) # Moderate movement
        answer_changes = int(max(0, random.normalvariate(1, 0.8))) # Low/Mod switching
        
    # Validation checks to keep positive
    time_ms = max(5000, time_ms)
    cursor_dist = max(100, cursor_dist)
    
    return {
        "sessionId": session_id,
        "groundTruth": ground_truth,
        "metadata": {
            "totalTimeMs": time_ms,
            "totalCursorDistPx": cursor_dist,
            "totalAnswerChanges": answer_changes
        },
        # We simulate explicit scores too, to show correlation
        # Scale 1-5 mean
        "explicitScores": {
            "Sattva": random.normalvariate(4.2, 0.3) if ground_truth == 'Sattva' else random.normalvariate(2.5, 0.5),
            "Rajas": random.normalvariate(4.2, 0.3) if ground_truth == 'Rajas' else random.normalvariate(2.5, 0.5),
            "Tamas": random.normalvariate(4.2, 0.3) if ground_truth == 'Tamas' else random.normalvariate(2.5, 0.5),
        }
    }

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Generating {NUM_SESSIONS} behavioral sessions...")
    
    for i in range(NUM_SESSIONS):
        sid = f"sub_{1000+i}"
        data = generate_session(sid)
        with open(f"{OUTPUT_DIR}/{sid}.json", 'w') as f:
            json.dump(data, f, indent=2)
            
    print("Data generation complete.")

if __name__ == "__main__":
    main()
