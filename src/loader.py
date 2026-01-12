class SessionLoader:
    """Load and preprocess Vauquois session data"""
    
    def load_session(filepath):
        """Load single session CSV"""
        # Return: cleaned DataFrame
        
    def load_all_sessions(directory):
        """Load all sessions from directory"""
        # Return: dict of {session_id: DataFrame}
        
    def get_sessions_by_condition(sessions, condition):
        """Filter sessions by Descriptive/Narrative"""
        # Return: filtered dict
        
    def merge_sessions(sessions):
        """Combine multiple sessions into one DataFrame"""
        # Adds session_id column
        # Return: merged DataFrame