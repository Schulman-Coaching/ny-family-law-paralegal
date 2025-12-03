"""Calendar and deadline management for NY family law cases."""

from datetime import datetime, timedelta
from typing import List, Optional


class CalendarManager:
    """Manages docketing, deadlines, and reminders"""

    def __init__(self):
        self.critical_dates = {
            'motion_response': 13,  # NY days to respond to motion
            'discovery_response': 20,  # Standard discovery response time
            'roe_service': 120,  # Request for judicial intervention service window
            'note_of_issue': 45  # Post-discovery filing window
        }

    def calculate_deadline(self, event_type: str, start_date: str) -> Optional[datetime]:
        """Calculates deadlines based on NY rules.

        Args:
            event_type: Type of event (motion_response, discovery_response, etc.)
            start_date: Start date in YYYY-MM-DD format or 'today'

        Returns:
            Calculated deadline date
        """
        if start_date.lower() == 'today':
            start = datetime.now()
        else:
            start = datetime.strptime(start_date, '%Y-%m-%d')

        days = self.critical_dates.get(event_type)
        if days is None:
            return None

        return start + timedelta(days=days)

    def create_matter_checklist(self, case_stage: str) -> List[str]:
        """Generates stage-specific checklists.

        Args:
            case_stage: The current stage of the case

        Returns:
            List of checklist items for the specified stage
        """
        stages = {
            'initial_filing': ['Client intake form', 'Conflict check', 'Summons prep', 'Filing fees'],
            'discovery': ['Demands drafted', 'Responses logged', 'Follow-ups scheduled'],
            'trial_prep': ['Exhibit list', 'Witness list', 'Trial binder', 'Pre-mark exhibits']
        }
        return stages.get(case_stage, [])

    def get_all_deadlines(self) -> dict:
        """Returns all standard deadline periods."""
        return self.critical_dates.copy()
