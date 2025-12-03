"""Discovery process management for NY family law cases."""

from typing import Dict, List


class DiscoveryManager:
    """Manages discovery process and document analysis"""

    def __init__(self):
        self.standard_demands = {
            'matrimonial': [
                'Net Worth Statement',
                '3 years tax returns',
                '6 months bank statements',
                'Retirement account statements',
                'Deeds/mortgage documents'
            ],
            'custody': [
                'School records',
                'Medical records',
                'Daycare records',
                'Communication logs',
                'Witness contact information'
            ]
        }

    def create_discovery_log(self, case_id: str) -> Dict[str, List]:
        """Tracks discovery requests and responses.

        Args:
            case_id: Unique identifier for the case

        Returns:
            Discovery log template
        """
        log_template = {
            'case_id': case_id,
            'requested': [],
            'received': [],
            'outstanding': [],
            'deficient': [],
            'follow_up_dates': []
        }
        return log_template

    def document_analysis_matrix(self) -> Dict[str, List[str]]:
        """Creates analysis tool for financial documents.

        Returns:
            Matrix of document types and what to look for
        """
        return {
            'Bank Statements': [
                'Large withdrawals',
                'Unusual deposits',
                'Transfers between accounts'
            ],
            'Credit Cards': [
                'Business vs personal charges',
                'Cash advances',
                'Consistent patterns'
            ],
            'Tax Returns': [
                'Schedule C deductions',
                'Business losses',
                'Income discrepancies'
            ]
        }

    def get_standard_demands(self, case_type: str) -> List[str]:
        """Gets standard discovery demands for a case type.

        Args:
            case_type: Type of case (matrimonial, custody)

        Returns:
            List of standard demands
        """
        return self.standard_demands.get(case_type, [])
