"""Client communication management for family law practice."""

from typing import Dict, List


class ClientCommunicator:
    """Manages client communication and expectation setting"""

    def __init__(self):
        self.standard_explanations = {
            'discovery': "The discovery process allows both sides to exchange relevant information. "
                        "This includes financial documents, communications, and other evidence that "
                        "may be relevant to your case.",
            'court_appearance': "At the preliminary conference, the judge will set a schedule for "
                               "discovery, motions, and trial preparation. It's important to be "
                               "prepared with your calendar and any questions.",
            'mediation': "Mediation is a voluntary process where a neutral third party helps "
                        "both sides reach an agreement. It can be more efficient and less "
                        "adversarial than going to trial."
        }

    def client_intake_form(self) -> Dict[str, List[str]]:
        """Returns standardized client intake form structure.

        Returns:
            Dictionary with intake form categories and fields
        """
        return {
            'personal_info': [
                'Full legal names',
                'Dates of birth',
                'Social Security numbers',
                'Current addresses',
                'Contact information'
            ],
            'marital_info': [
                'Date of marriage',
                'Date of separation',
                'Children details',
                'Prior proceedings',
                'Current orders'
            ],
            'asset_info': [
                'Real property',
                'Bank accounts',
                'Retirement accounts',
                'Vehicles',
                'Business interests'
            ],
            'immediate_needs': [
                'Temporary support',
                'Child custody arrangement',
                'Exclusive use of home',
                'Restraining orders'
            ]
        }

    def expectation_setting_scripts(self, situation: str) -> str:
        """Provides prepared scripts for common client conversations.

        Args:
            situation: Type of situation requiring explanation

        Returns:
            Script text for the situation
        """
        scripts = {
            'slow_process': "Family court proceedings often take several months because "
                           "the court has many cases and both sides need time to gather "
                           "evidence and prepare their positions.",
            'document_request': "I know these document requests seem invasive, but they're "
                               "necessary because the court needs a complete picture of "
                               "your financial situation to make fair decisions.",
            'court_delay': "Your case was adjourned because the court's calendar is very "
                          "full. This is common and doesn't reflect negatively on your case."
        }
        return scripts.get(situation, "Custom response needed")

    def get_explanation(self, topic: str) -> str:
        """Gets standard explanation for a legal process.

        Args:
            topic: Topic to explain

        Returns:
            Explanation text
        """
        return self.standard_explanations.get(topic, "No standard explanation available.")
