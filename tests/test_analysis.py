import pandas as pd

# Load test data
df = pd.read_csv('test_session.csv')
print("Loaded test data\n")

# ===== TEST 1: Coverage =====
def calculate_coverage(df):
    """Count how many objects user interacted with"""
    button_events = df[df['EventType'] == 'ButtonPressed']
    objects = button_events['ObjectName'].unique()
    return len(objects)

coverage = calculate_coverage(df)
print(f"TEST 1 - Coverage: {coverage}/3 objects")
print(f"Expected: 2 (Geophone and Face)")
assert coverage == 2, "Coverage calculation failed!"
print("✓ Coverage test passed\n")

# ===== TEST 2: Engagement Time =====
def calculate_engagement_time(df, object_name):
    """Calculate time spent with one object"""
    started = df[
        (df['ObjectName'] == object_name) &
        (df['EventType'] == 'AudioStarted')
    ]
    
    ended = df[
        (df['ObjectName'] == object_name) &
        (df['EventType'].isin(['AudioCompleted', 'AudioInterrupted']))
    ]
    
    if len(started) > 0 and len(ended) > 0:
        start_time = started.iloc[0]['Timestamp']
        end_time = ended.iloc[0]['Timestamp']
        return end_time - start_time
    else:
        return 0

geophone_time = calculate_engagement_time(df, 'Geophone')
face_time = calculate_engagement_time(df, 'Face')
airpump_time = calculate_engagement_time(df, 'AirPump')

print(f"TEST 2 - Engagement Time:")
print(f"  Geophone: {geophone_time:.1f}s (expected: 15.0s)")
print(f"  Face: {face_time:.1f}s (expected: 12.0s)")
print(f"  AirPump: {airpump_time:.1f}s (expected: 0s)")

# Use approximate comparison (within 0.01 seconds)
assert abs(geophone_time - 15.0) < 0.01, "Geophone time wrong!"
assert abs(face_time - 12.0) < 0.01, "Face time wrong!"
assert airpump_time == 0, "AirPump should be 0!"
print("✓ Engagement time test passed\n")

# ===== TEST 3: Interaction Order =====
def calculate_interaction_order(df):
    """Get order of button presses"""
    button_events = df[df['EventType'] == 'ButtonPressed']
    button_events = button_events.sort_values('Timestamp')
    return button_events['ObjectName'].tolist()

order = calculate_interaction_order(df)
print(f"TEST 3 - Interaction Order: {order}")
print(f"Expected: ['Geophone', 'Face']")
assert order == ['Geophone', 'Face'], "Order calculation failed!"
print("✓ Interaction order test passed\n")

# ===== TEST 4: Attention Events =====
def calculate_attention_events(df, dwell_threshold=0.75):
    """Identify attention events from zone dwell times"""
    exits = df[df['EventType'] == 'ZoneExited']
    attention = []
    
    for _, row in exits.iterrows():
        details = row['Details']
        # Check if Details is not NaN and contains DwellTime
        if pd.notna(details) and 'DwellTime=' in str(details):
            dwell = float(str(details).split('=')[1])
            if dwell >= dwell_threshold:
                attention.append({
                    'ObjectName': row['ObjectName'],
                    'DwellTime': dwell
                })
    
    return attention

attention = calculate_attention_events(df, dwell_threshold=0.75)
print(f"TEST 4 - Attention Events:")
for a in attention:
    print(f"  {a['ObjectName']}: {a['DwellTime']}s dwell")
print(f"Expected: 2 attention events (both > 0.75s)")
assert len(attention) == 2, "Should have 2 attention events!"
print("✓ Attention events test passed\n")

print("=" * 50)
print("ALL TESTS PASSED! ✓")
print("=" * 50)
