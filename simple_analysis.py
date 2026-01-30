import pandas as pd
import os
from scipy import stats
<<<<<<< Updated upstream
import numpy as np
=======
import numpy as np  
>>>>>>> Stashed changes

# ===== METRICS =====

def calculate_statistics(descriptive_values, narrative_values, metric_name):
    """
    Calculate t-test and effect size for a metric
    
    Args:
        descriptive_values: list of values from descriptive condition
        narrative_values: list of values from narrative condition
        metric_name: name of the metric being tested
        
    Returns:
        dict with statistical results
    """
    # Handle empty lists
    if not descriptive_values or not narrative_values:
        return None
    
    # Calculate means and standard deviations
    desc_mean = np.mean(descriptive_values)
    narr_mean = np.mean(narrative_values)
    desc_std = np.std(descriptive_values, ddof=1)  # Sample std dev
    narr_std = np.std(narrative_values, ddof=1)
    
    # Sample sizes
    n_desc = len(descriptive_values)
    n_narr = len(narrative_values)
    
    # Independent samples t-test
    t_statistic, p_value = stats.ttest_ind(descriptive_values, narrative_values)
    
    # Cohen's d (effect size)
    pooled_std = np.sqrt(((n_desc - 1) * desc_std**2 + 
                          (n_narr - 1) * narr_std**2) / 
                         (n_desc + n_narr - 2))
    
    if pooled_std > 0:
        cohens_d = (narr_mean - desc_mean) / pooled_std
    else:
        cohens_d = 0
    
    # Interpret effect size
    if abs(cohens_d) < 0.2:
        effect_interpretation = "negligible"
    elif abs(cohens_d) < 0.5:
        effect_interpretation = "small"
    elif abs(cohens_d) < 0.8:
        effect_interpretation = "medium"
    else:
        effect_interpretation = "large"
    
    return {
        'metric': metric_name,
        'desc_mean': desc_mean,
        'narr_mean': narr_mean,
        'desc_std': desc_std,
        'narr_std': narr_std,
        'n_desc': n_desc,
        'n_narr': n_narr,
        't_statistic': t_statistic,
        'p_value': p_value,
        'cohens_d': cohens_d,
        'effect_size': effect_interpretation,
        'significant': p_value < 0.05
    }

def calculate_coverage(df):
    """Count how many objects user interacted with"""
    button_events = df[df['EventType'] == 'ButtonPressed']
    objects = button_events['ObjectName'].unique()
    return len(objects)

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
    return 0

def calculate_interaction_order(df):
    """Get order of button presses"""
    button_events = df[df['EventType'] == 'ButtonPressed']
    button_events = button_events.sort_values('Timestamp')
    return button_events['ObjectName'].tolist()

def calculate_statistics(descriptive_values, narrative_values, metric_name):
    """
    Calculate t-test and effect size for a metric
    
    Args:
        descriptive_values: list of values from descriptive condition
        narrative_values: list of values from narrative condition
        metric_name: name of the metric being tested
        
    Returns:
        dict with statistical results
    """
    # Calculate means and standard deviations
    desc_mean = np.mean(descriptive_values)
    narr_mean = np.mean(narrative_values)
    desc_std = np.std(descriptive_values, ddof=1)  # ddof=1 for sample std
    narr_std = np.std(narrative_values, ddof=1)
    
    # Sample sizes
    n_desc = len(descriptive_values)
    n_narr = len(narrative_values)
    
    # Independent samples t-test
    t_statistic, p_value = stats.ttest_ind(descriptive_values, narrative_values)
    
    # Cohen's d (effect size)
    # Pooled standard deviation
    pooled_std = np.sqrt(((n_desc - 1) * desc_std**2 + 
                          (n_narr - 1) * narr_std**2) / 
                         (n_desc + n_narr - 2))
    
    if pooled_std > 0:
        cohens_d = (narr_mean - desc_mean) / pooled_std
    else:
        cohens_d = 0
    
    # Interpret effect size
    if abs(cohens_d) < 0.2:
        effect_size_interpretation = "negligible"
    elif abs(cohens_d) < 0.5:
        effect_size_interpretation = "small"
    elif abs(cohens_d) < 0.8:
        effect_size_interpretation = "medium"
    else:
        effect_size_interpretation = "large"
    
    return {
        'metric': metric_name,
        'desc_mean': desc_mean,
        'narr_mean': narr_mean,
        'desc_std': desc_std,
        'narr_std': narr_std,
        'n_desc': n_desc,
        'n_narr': n_narr,
        't_statistic': t_statistic,
        'p_value': p_value,
        'cohens_d': cohens_d,
        'effect_size': effect_size_interpretation,
        'significant': p_value < 0.05
    }

def calculate_attention_events(df, dwell_threshold=0.75):
    """Identify attention events from zone dwell times"""
    exits = df[df['EventType'] == 'ZoneExited']
    attention = []
    
    for _, row in exits.iterrows():
        details = row['Details']
        if pd.notna(details) and 'DwellTime=' in str(details):
            dwell = float(str(details).split('=')[1])
            if dwell >= dwell_threshold:
                attention.append({
                    'ObjectName': row['ObjectName'],
                    'DwellTime': dwell
                })
    
    return attention

def calculate_conversion_rate(df, object_name, dwell_threshold=0.75):
    """Calculate attention → interaction conversion rate"""
    attention = calculate_attention_events(df, dwell_threshold)
    attention_count = sum(1 for a in attention if a['ObjectName'] == object_name)
    
    interactions = df[
        (df['ObjectName'] == object_name) &
        (df['EventType'] == 'ButtonPressed')
    ]
    interaction_count = len(interactions)
    
    if attention_count > 0:
        rate = (interaction_count / attention_count) * 100
    else:
        rate = 0
    
    return attention_count, interaction_count, rate

# ===== LOADING =====

def load_session(filepath):
    """Load single session CSV with error handling"""
    try:
        df = pd.read_csv(filepath)
        
        # Validate required columns
        required_cols = ['Timestamp', 'Condition', 'EventType', 'ObjectName']
        missing = [col for col in required_cols if col not in df.columns]
        if missing:
            print(f"  ⚠️  {filepath}: missing columns {missing}")
            return None
        
        if df.empty:
            print(f"  ⚠️  {filepath}: empty file")
            return None
            
        return df
        
    except FileNotFoundError:
        print(f"  ❌ Could not find {filepath}")
        return None
    except Exception as e:
        print(f"  ❌ Error loading {filepath}: {e}")
        return None

def load_all_sessions(folder_path):
    """Load all CSV files from a folder"""
    if not os.path.exists(folder_path):
        print(f"❌ Folder '{folder_path}' does not exist")
        return {}
    
    sessions = {}
    csv_files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]
    
    if not csv_files:
        print(f"⚠️  No CSV files found in '{folder_path}'")
        return {}
    
    print(f"Found {len(csv_files)} CSV files...")
    
    for filename in csv_files:
        filepath = os.path.join(folder_path, filename)
        df = load_session(filepath)
        if df is not None:
            sessions[filename] = df
    
    return sessions

def get_sessions_by_condition(sessions, condition):
    """Filter sessions by Descriptive/Narrative"""
    filtered = {}
    for filename, df in sessions.items():
        if len(df) > 0 and df['Condition'].iloc[0] == condition:
            filtered[filename] = df
    return filtered

# ===== ANALYSIS =====

def analyze_session(df):
    """Calculate all metrics for a single session"""
    coverage = calculate_coverage(df)
    
    total_time = 0
    for obj in ['Geophone', 'Face', 'AirPump']:
        time = calculate_engagement_time(df, obj)
        total_time += time
    
    order = calculate_interaction_order(df)
    
    return {
        'coverage': coverage,
        'total_engagement_time': total_time,
        'interaction_order': order
    }

def compare_conditions(desc_results, narr_results):
    """Compare metrics between conditions with statistical analysis"""
    if not desc_results or not narr_results:
        print("⚠️  Need data from both conditions to compare")
        return
    
    print("\n" + "=" * 70)
    print("VAUQUOIS TUNNEL BEHAVIORAL ANALYSIS")
    print("=" * 70)
    
    print(f"\n📊 SAMPLE SIZE")
    print(f"  Descriptive sessions:  {len(desc_results)}")
    print(f"  Narrative sessions:    {len(narr_results)}")
    
<<<<<<< Updated upstream
    # ===== COVERAGE ANALYSIS =====
    desc_coverage = [r['coverage'] for r in desc_results]
    narr_coverage = [r['coverage'] for r in narr_results]
    
    coverage_stats = calculate_statistics(desc_coverage, narr_coverage, "Coverage")
    
    print(f"\n📈 COVERAGE (Objects Interacted With)")
    print(f"  Descriptive:  M = {coverage_stats['desc_mean']:.2f}, SD = {coverage_stats['desc_std']:.2f}")
    print(f"  Narrative:    M = {coverage_stats['narr_mean']:.2f}, SD = {coverage_stats['narr_std']:.2f}")
    print(f"  Difference:   {coverage_stats['narr_mean'] - coverage_stats['desc_mean']:+.2f} objects")
    
    if coverage_stats['desc_mean'] > 0:
        pct_change = ((coverage_stats['narr_mean'] - coverage_stats['desc_mean']) / 
                      coverage_stats['desc_mean'] * 100)
        print(f"  Improvement:  {pct_change:+.1f}%")
    
    print(f"\n  Statistical Test:")
    print(f"    t({coverage_stats['n_desc'] + coverage_stats['n_narr'] - 2}) = {coverage_stats['t_statistic']:.3f}")
    print(f"    p = {coverage_stats['p_value']:.4f}")
    print(f"    Cohen's d = {coverage_stats['cohens_d']:.3f} ({coverage_stats['effect_size']} effect)")
    
    if coverage_stats['significant']:
        print(f"    ✅ Statistically significant difference (p < 0.05)")
    else:
        print(f"    ❌ Not statistically significant (p ≥ 0.05)")
    
    # ===== ENGAGEMENT TIME ANALYSIS =====
    desc_time = [r['total_engagement_time'] for r in desc_results]
    narr_time = [r['total_engagement_time'] for r in narr_results]
    
    time_stats = calculate_statistics(desc_time, narr_time, "Engagement Time")
    
    print(f"\n⏱️  ENGAGEMENT TIME (Total Listening Duration)")
    print(f"  Descriptive:  M = {time_stats['desc_mean']:.1f}s, SD = {time_stats['desc_std']:.1f}s")
    print(f"  Narrative:    M = {time_stats['narr_mean']:.1f}s, SD = {time_stats['narr_std']:.1f}s")
    print(f"  Difference:   {time_stats['narr_mean'] - time_stats['desc_mean']:+.1f} seconds")
    
    if time_stats['desc_mean'] > 0:
        pct_change = ((time_stats['narr_mean'] - time_stats['desc_mean']) / 
                      time_stats['desc_mean'] * 100)
        print(f"  Improvement:  {pct_change:+.1f}%")
    
    print(f"\n  Statistical Test:")
    print(f"    t({time_stats['n_desc'] + time_stats['n_narr'] - 2}) = {time_stats['t_statistic']:.3f}")
    print(f"    p = {time_stats['p_value']:.4f}")
    print(f"    Cohen's d = {time_stats['cohens_d']:.3f} ({time_stats['effect_size']} effect)")
    
    if time_stats['significant']:
        print(f"    ✅ Statistically significant difference (p < 0.05)")
    else:
        print(f"    ❌ Not statistically significant (p ≥ 0.05)")
    
    # ===== INTERACTION SEQUENCES =====
=======
    # ===== COVERAGE ANALYSIS WITH STATISTICS =====
    desc_coverage = [r['coverage'] for r in desc_results]
    narr_coverage = [r['coverage'] for r in narr_results]
    
    desc_mean = sum(desc_coverage) / len(desc_coverage)
    narr_mean = sum(narr_coverage) / len(narr_coverage)
    
    print(f"\n📈 COVERAGE (Objects Interacted With)")
    print(f"  Descriptive:  {desc_mean:.2f} / 3 objects")
    print(f"  Narrative:    {narr_mean:.2f} / 3 objects")
    print(f"  Difference:   {narr_mean - desc_mean:+.2f} objects")
    
    if desc_mean > 0:
        pct = ((narr_mean - desc_mean) / desc_mean) * 100
        print(f"  Improvement:  {pct:+.1f}%")
        if pct > 0:
            print(f"  ✅ Narrative shows better coverage")
    
    # Add statistical test
    coverage_stats = calculate_statistics(desc_coverage, narr_coverage, "Coverage")
    if coverage_stats:
        print(f"\n  📊 Statistical Analysis:")
        print(f"    Descriptive: M = {coverage_stats['desc_mean']:.2f}, SD = {coverage_stats['desc_std']:.2f}")
        print(f"    Narrative:   M = {coverage_stats['narr_mean']:.2f}, SD = {coverage_stats['narr_std']:.2f}")
        print(f"    t({coverage_stats['n_desc'] + coverage_stats['n_narr'] - 2}) = {coverage_stats['t_statistic']:.3f}")
        print(f"    p = {coverage_stats['p_value']:.4f}")
        print(f"    Cohen's d = {coverage_stats['cohens_d']:.3f} ({coverage_stats['effect_size']} effect)")
        
        if coverage_stats['significant']:
            print(f"    ✅ Statistically significant (p < 0.05)")
        else:
            print(f"    ⚠️  Not statistically significant (p ≥ 0.05)")
    
    # ===== ENGAGEMENT TIME (keep existing code) =====
    desc_time = [r['total_engagement_time'] for r in desc_results]
    narr_time = [r['total_engagement_time'] for r in narr_results]
    desc_avg_time = sum(desc_time) / len(desc_time)
    narr_avg_time = sum(narr_time) / len(narr_time)
    
    print(f"\n⏱️  ENGAGEMENT TIME (Total Listening Duration)")
    print(f"  Descriptive:  {desc_avg_time:.1f} seconds")
    print(f"  Narrative:    {narr_avg_time:.1f} seconds")
    print(f"  Difference:   {narr_avg_time - desc_avg_time:+.1f} seconds")
    
    if desc_avg_time > 0:
        pct = ((narr_avg_time - desc_avg_time) / desc_avg_time) * 100
        print(f"  Improvement:  {pct:+.1f}%")
    
    # ===== INTERACTION SEQUENCES (keep your existing code) =====
>>>>>>> Stashed changes
    print(f"\n🔀 INTERACTION SEQUENCES")
    print(f"  Descriptive:")
    for i, r in enumerate(desc_results, 1):
        order_str = ' → '.join(r['interaction_order']) if r['interaction_order'] else 'No interactions'
        print(f"    Session {i}: {order_str}")
    
    print(f"  Narrative:")
    for i, r in enumerate(narr_results, 1):
        order_str = ' → '.join(r['interaction_order']) if r['interaction_order'] else 'No interactions'
        print(f"    Session {i}: {order_str}")
    
    # Calculate consistency
    narr_orders = [tuple(r['interaction_order']) for r in narr_results if r['interaction_order']]
    desc_orders = [tuple(r['interaction_order']) for r in desc_results if r['interaction_order']]
    
    if narr_orders:
        most_common_narr = max(set(narr_orders), key=narr_orders.count)
        consistency_narr = narr_orders.count(most_common_narr) / len(narr_orders) * 100
    else:
        consistency_narr = 0
    
    if desc_orders:
        most_common_desc = max(set(desc_orders), key=desc_orders.count)
        consistency_desc = desc_orders.count(most_common_desc) / len(desc_orders) * 100
    else:
        consistency_desc = 0
    
<<<<<<< Updated upstream
    print(f"\n  Path Consistency:")
    print(f"    Descriptive: {consistency_desc:.0f}% follow most common path")
    print(f"    Narrative:   {consistency_narr:.0f}% follow most common path")
    
=======
    print(f"\n  Consistency:")
    print(f"    Descriptive: {consistency_desc:.0f}% follow same path")
    print(f"    Narrative:   {consistency_narr:.0f}% follow same path")
>>>>>>> Stashed changes
    if consistency_narr > consistency_desc + 20:
        print(f"    ✅ Narrative provides more consistent user flow")
    elif consistency_narr > consistency_desc:
        print(f"    ⚠️  Narrative slightly more consistent")
    else:
        print(f"    ❌ No clear consistency advantage")
    
    print("\n" + "=" * 70)
    
    # Return statistics for visualization
    return {
        'coverage': coverage_stats,
        'engagement_time': time_stats
    }

# ===== MAIN =====

def main():
    print("VAUQUOIS TUNNEL ANALYSIS PIPELINE")
    print("=" * 70 + "\n")
    
    data_folder = "test_data"  # Default folder
    
    # Allow custom folder via command line
    import sys
    if len(sys.argv) > 1:
        data_folder = sys.argv[1]
    
    print(f"📂 Loading sessions from: {data_folder}/")
    all_sessions = load_all_sessions(data_folder)
    
    if not all_sessions:
        print("\n❌ No valid sessions found!")
        print(f"   Make sure CSV files are in '{data_folder}/' folder")
        print(f"   Each CSV should have: Timestamp, Condition, EventType, ObjectName, Details")
        return
    
    print(f"✅ Loaded {len(all_sessions)} sessions successfully\n")
    
    desc_sessions = get_sessions_by_condition(all_sessions, "Descriptive")
    narr_sessions = get_sessions_by_condition(all_sessions, "Narrative")
    
    print(f"Analyzing sessions...")
    desc_results = [analyze_session(df) for df in desc_sessions.values()]
    narr_results = [analyze_session(df) for df in narr_sessions.values()]
    
    compare_conditions(desc_results, narr_results)
    
    print("\n✅ Analysis complete!\n")

if __name__ == "__main__":
    main()
