import pandas as pd

# Test 1: Can we import pandas?
print("✓ pandas imported successfully")

# Test 2: Can we load the CSV?
try:
    df = pd.read_csv('test_session.csv')
    print("✓ CSV loaded successfully")
    print(f"  Loaded {len(df)} rows")
except Exception as e:
    print(f"✗ Error loading CSV: {e}")
    exit(1)

# Test 3: Can we see the data?
print("\nFirst 5 rows:")
print(df.head())

# Test 4: Can we filter?
button_events = df[df['EventType'] == 'ButtonPressed']
print(f"\n✓ Found {len(button_events)} button press events")

# Test 5: Can we get unique values?
objects = df['ObjectName'].unique()
print(f"✓ Objects in data: {list(objects)}")