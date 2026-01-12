from scipy import stats
import numpy as np

class ConditionComparison:
    """Statistical comparison between conditions"""
    
    def __init__(self, descriptive_sessions, narrative_sessions):
        self.desc = descriptive_sessions
        self.narr = narrative_sessions
    
    def compare_coverage(self):
        """Compare object coverage rates"""
        # Calculate mean coverage per condition
        # Run t-test or Mann-Whitney U
        # Calculate effect size (Cohen's d)
        # Return: ComparisonResult object
    
    def compare_engagement_time(self):
        """Compare time spent with content"""
        # Per-object and total
        # Statistical tests
        # Return: ComparisonResult
    
    def compare_interaction_consistency(self):
        """Are interaction orders more consistent in narrative?"""
        # Calculate sequence entropy or variance
        # Return: ComparisonResult
    
    def compare_conversion_rates(self):
        """Attention → interaction conversion"""
        # Per object comparison
        # Return: ComparisonResult
    
    def generate_full_report(self):
        """Run all comparisons and generate report"""
        # Return: dict of all ComparisonResults

class ComparisonResult:
    """Container for statistical test results"""
    
    def __init__(self, metric_name, desc_mean, narr_mean, 
                 test_statistic, p_value, effect_size):
        self.metric = metric_name
        self.descriptive_mean = desc_mean
        self.narrative_mean = narr_mean
        self.test_stat = test_statistic
        self.p_value = p_value
        self.effect_size = effect_size
    
    def is_significant(self, alpha=0.05):
        return self.p_value < alpha
    
    def __str__(self):
        sig = "***" if self.is_significant() else "ns"
        return f"{self.metric}: Desc={self.desc_mean:.2f}, Narr={self.narr_mean:.2f}, p={self.p_value:.3f} {sig}"