import pandas as pd
import random
import os

def generate_mock_session(session_id, condition, coverage_level):
    """
    Generate realistic test data
    coverage_level: 'low' (1 object), 'medium' (2 objects), 'high' (3 objects)
    """
    events = []
    timestamp = 0
    
    objects = ['Geophone', 'Face', 'AirPump']
    if coverage_level == 'low':
        to_interact = random.sample(objects, 1)
    elif coverage_level == 'medium':
        to_interact = random.sample(objects, 2)
    else:
        to_interact = objects
    
    random.shuffle(to_interact)  # Random order
    
    for obj in to_interact:
        # Zone entered
        events.append({
            'Timestamp': round(timestamp, 2),
            'Condition': condition,
            'EventType': 'ZoneEntered',
            'ObjectName': obj,
            'Details': ''
        })
        timestamp += random.uniform(0.5, 1.5)
        
        # Zone exited with dwell
        dwell = random.uniform(0.8, 3.0)
        events.append({
            'Timestamp': round(timestamp, 2),
            'Condition': condition,
            'EventType': 'ZoneExited',
            'ObjectName': obj,
            'Details': f'DwellTime={dwell:.2f}'
        })
        timestamp += dwell
        
        # Button pressed
        events.append({
            'Timestamp': round(timestamp, 2),
            'Condition': condition,
            'EventType': 'ButtonPressed',
            'ObjectName': obj,
            'Details': ''
        })
        timestamp += 0.1
        
        # Audio started
        audio_length = random.uniform(10, 20)
        events.append({
            'Timestamp': round(timestamp, 2),
            'Condition': condition,
            'EventType': 'AudioStarted',
            'ObjectName': obj,
            'Details': f'Duration={audio_length:.1f}'
        })
        
        # Audio completed (80% of time) or interrupted (20%)
        if random.random() < 0.8:
            timestamp += audio_length
            events.append({
                'Timestamp': round(timestamp, 2),
                'Condition': condition,
                'EventType': 'AudioCompleted',
                'ObjectName': obj,
                'Details': ''
            })
        else:
            interrupt_time = audio_length * random.uniform(0.3, 0.7)
            timestamp += interrupt_time
            events.append({
                'Timestamp': round(timestamp, 2),
                'Condition': condition,
                'EventType': 'AudioInterrupted',
                'ObjectName': obj,
                'Details': f'StoppedAt={interrupt_time:.1f}'
            })
        
        timestamp += random.uniform(2, 5)
    
    df = pd.DataFrame(events)
    
    # Create filename
    filename = f'{session_id}.csv'
    filepath = os.path.join('test_data', filename)
    
    df.to_csv(filepath, index=False)
    return df

# ===== MAIN =====

print("Generating test dataset...")
os.makedirs('test_data', exist_ok=True)

# Descriptive sessions - lower coverage/engagement
print("\nGenerating Descriptive sessions:")
for i in range(8):
    coverage = random.choice(['low', 'low', 'medium', 'high'])
    session_id = f'Session_Descriptive_2025011{i:02d}_120000'
    generate_mock_session(session_id, 'Descriptive', coverage)
    print(f"  ✓ {session_id} ({coverage} coverage)")

# Narrative sessions - higher coverage/engagement  
print("\nGenerating Narrative sessions:")
for i in range(8):
    coverage = random.choice(['medium', 'high', 'high', 'high'])
    session_id = f'Session_Narrative_2025011{i:02d}_140000'
    generate_mock_session(session_id, 'Narrative', coverage)
    print(f"  ✓ {session_id} ({coverage} coverage)")

print(f"\n✅ Generated 16 test sessions in test_data/")
print(f"\nRun analysis with: python3 simple_analysis.py")
