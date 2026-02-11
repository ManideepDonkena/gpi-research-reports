
import json
import random
import os
import numpy as np

OUTPUT_DIR = "../data/raw_sessions"
NUM_SESSIONS = 300

# BFI-10 Item Map (Trait, Reverse?)
BFI_MAP = {
    "BF1": ("Extraversion", True), # Reservsed
    "BF2": ("Agreeableness", False), # Trusting
    "BF3": ("Conscientiousness", True), # Lazy
    "BF4": ("Neuroticism", True), # Relaxed
    "BF5": ("Openness", True), # Few arts
    "BF6": ("Extraversion", False), # Outgoing
    "BF7": ("Agreeableness", True), # Fault-finding
    "BF8": ("Conscientiousness", False), # Thorough
    "BF9": ("Neuroticism", False), # Nervous
    "BF10": ("Openness", False) # Imaginative
}

def generate_psychometric_session(session_id):
    # Hidden Latent Traits (0-1)
    # Gunas are the "source"
    l_sattva = random.betavariate(2, 2)
    l_rajas = random.betavariate(2, 2)
    l_tamas = random.betavariate(2, 2)
    
    # Big Five derived from Gunas + Noise
    # Hypotheses:
    # Sattva -> +Conscientiousness, +Agreeableness, +Openness
    # Rajas -> +Extraversion, +Neuroticism
    # Tamas -> -Conscientiousness, -Openness, +Neuroticism
    
    l_consc = (0.6 * l_sattva) - (0.3 * l_tamas) + random.normalvariate(0, 0.1)
    l_agree = (0.5 * l_sattva) - (0.2 * l_rajas) + random.normalvariate(0, 0.1)
    l_open = (0.4 * l_sattva) - (0.4 * l_tamas) + random.normalvariate(0, 0.1)
    l_extra = (0.6 * l_rajas) - (0.2 * l_tamas) + random.normalvariate(0, 0.1)
    l_neuro = (0.5 * l_rajas) + (0.4 * l_tamas) - (0.3 * l_sattva) + random.normalvariate(0, 0.1)
    
    # Helper to generate integer likert (1-5) from latent
    def get_resp(latent, reverse=False):
        val = max(0, min(1, latent + random.normalvariate(0, 0.15)))
        if reverse: val = 1 - val
        return int(1 + (val * 4) + 0.5)

    # Generate Guna Responses (15 items)
    guna_resps = {}
    for i in range(1, 6):
        guna_resps[f"S{i}"] = get_resp(l_sattva)
        guna_resps[f"R{i}"] = get_resp(l_rajas)
        guna_resps[f"T{i}"] = get_resp(l_tamas)
        
    # Generate Big Five Responses (10 items)
    bf_resps = {}
    for i in range(1, 11):
        iid = f"BF{i}"
        trait, reverse = BFI_MAP[iid]
        
        if trait == "Extraversion": lat = l_extra
        elif trait == "Agreeableness": lat = l_agree
        elif trait == "Conscientiousness": lat = l_consc
        elif trait == "Neuroticism": lat = l_neuro
        elif trait == "Openness": lat = l_open
        
        bf_resps[iid] = get_resp(lat, reverse)
        
    return {
        "sessionId": session_id,
        "gunaResponses": guna_resps,
        "bigFiveResponses": bf_resps
    }

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Generating {NUM_SESSIONS} psychometric sessions...")
    
    for i in range(NUM_SESSIONS):
        sid = f"psy_{1000+i}"
        data = generate_psychometric_session(sid)
        with open(f"{OUTPUT_DIR}/{sid}.json", 'w') as f:
            json.dump(data, f, indent=2)
            
    print("Data generation complete.")

if __name__ == "__main__":
    main()
