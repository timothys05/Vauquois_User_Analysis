class AttentionMetrics:
    """Calculate attention-related metrics"""
    
    def __init__(self, df, dwell_threshold=0.75):
        self.df = df
        self.threshold = dwell_threshold
    
    def calculate_attention_events(self):
        """Identify attention events from zone dwell times"""
        # Parse ZoneExited events
        # Filter by dwell_threshold
        # Return: DataFrame of attention events
    
    def attention_to_interaction_rate(self, object_name):
        """Calculate conversion rate for specific object"""
        # Return: (attention_count, interaction_count, rate)
    
    def get_all_conversion_rates(self):
        """Calculate for all objects"""
        # Return: dict or DataFrame

class EngagementMetrics:
    """Calculate engagement metrics"""
    
    def __init__(self, df):
        self.df = df
    
    def calculate_coverage(self):
        """Which objects were interacted with"""
        # Return: list of object names
    
    def calculate_engagement_times(self):
        """Time spent with each object's audio"""
        # AudioStarted → AudioCompleted/Interrupted
        # Return: dict {object_name: duration}
    
    def calculate_interaction_order(self):
        """Sequence of button presses"""
        # Return: list of object names in order
    
    def calculate_completion_rate(self):
        """Did user complete all audio?"""
        # Return: dict {object_name: completed (bool)}

class SessionSummary:
    """High-level session summary"""
    
    def __init__(self, df):
        self.attention = AttentionMetrics(df)
        self.engagement = EngagementMetrics(df)
    
    def summarize(self):
        """Generate complete session summary"""
        # Return: dict with all metrics