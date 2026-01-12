from src.loader import SessionLoader
from src.metrics import SessionSummary
from src.comparison import ConditionComparison
from src.visualization import VauquoisVisualizer
import json

def main():
    print("Loading sessions...")
    loader = SessionLoader()
    all_sessions = loader.load_all_sessions("data/raw/")
    
    desc_sessions = loader.get_sessions_by_condition(all_sessions, "Descriptive")
    narr_sessions = loader.get_sessions_by_condition(all_sessions, "Narrative")
    
    print(f"Loaded {len(desc_sessions)} Descriptive, {len(narr_sessions)} Narrative sessions\n")
    
    print("Calculating metrics...")
    desc_summaries = [SessionSummary(df).summarize() for df in desc_sessions.values()]
    narr_summaries = [SessionSummary(df).summarize() for df in narr_sessions.values()]
    
    print("Running statistical comparisons...")
    comparison = ConditionComparison(desc_summaries, narr_summaries)
    results = comparison.generate_full_report()
    
    print("\n=== RESULTS ===")
    for result in results.values():
        print(result)
    
    print("\nGenerating visualizations...")
    viz = VauquoisVisualizer(results)
    viz.generate_all_figures("results/figures/")
    
    print("\nSaving report...")
    with open("results/report.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("\nAnalysis complete! Check results/ directory.")

if __name__ == "__main__":
    main()