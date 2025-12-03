"""Central reference tool for NY family law paralegal practice."""

from typing import Dict, List


class FamilyLawParalegalReference:
    """Central reference tool that provides overview and connects to specific tools"""

    def __init__(self):
        self.core_areas = {
            'matrimonial': 'Divorce actions (contested, uncontested, collaborative)',
            'custody': 'Child custody & visitation (parenting time)',
            'support': 'Child & spousal support (maintenance, modification, enforcement)',
            'protection': 'Orders of protection (family offense proceedings)',
            'paternity': 'Paternity actions',
            'post_judgment': 'Post-judgment modifications & enforcement',
            'agreements': 'Premarital & postnuptial agreements'
        }

    def get_area_checklist(self, area: str) -> List[str]:
        """Returns checklist for specific practice area.

        Args:
            area: Practice area (matrimonial, custody, support)

        Returns:
            List of checklist items
        """
        checklists = {
            'matrimonial': [
                'Summons preparation',
                'Statement of Net Worth',
                'Discovery demands',
                'Financial disclosure compliance',
                'Settlement negotiation preparation'
            ],
            'custody': [
                'Parenting plan draft',
                'Child support calculation',
                'School/medical records',
                'Custody evaluation preparation',
                'Parenting coordinator research'
            ],
            'support': [
                'Support calculation worksheets',
                'Income verification',
                'Payment history',
                'Modification petition drafting',
                'Enforcement motion preparation'
            ],
            'protection': [
                'Family offense petition',
                'Temporary order application',
                'Evidence compilation',
                'Safety planning documentation'
            ]
        }
        return checklists.get(area, [])

    def integrated_workflow(self, case_type: str) -> List[str]:
        """Shows integrated tool sequence for specific case type.

        Args:
            case_type: Type of case

        Returns:
            List of tools to use in sequence
        """
        workflows = {
            'divorce': [
                'DocumentDrafter',
                'DiscoveryManager',
                'CourtFiler',
                'FinancialAnalyzer'
            ],
            'custody': [
                'DocumentDrafter',
                'ClientCommunicator',
                'CourtFiler',
                'CalendarManager'
            ],
            'support_mod': [
                'DocumentDrafter',
                'FinancialAnalyzer',
                'CourtFiler'
            ],
            'protection': [
                'DocumentDrafter',
                'CourtFiler',
                'ClientCommunicator'
            ]
        }
        return workflows.get(case_type, [])

    def get_all_areas(self) -> Dict[str, str]:
        """Returns all practice areas with descriptions."""
        return self.core_areas.copy()

    def quick_reference(self, topic: str) -> str:
        """Provides quick reference information.

        Args:
            topic: Topic to look up

        Returns:
            Quick reference information
        """
        references = {
            'service': "Personal service required for initial pleadings. "
                      "Substitute service with follow-up mailing if personal service fails after due diligence.",
            'filing_fees': "Supreme Court filing fees vary by county. Check NYSCEF for current amounts. "
                          "Fee waiver available for qualifying indigent parties.",
            'discovery_timeline': "Standard discovery: 20 days to respond to demands. "
                                 "Good faith letter required before motion to compel.",
            'child_support': "Child Support Standards Act percentages: "
                            "1 child: 17%, 2: 25%, 3: 29%, 4: 31%, 5+: 35%",
            'maintenance': "Durational guidelines: Marriage < 15 years: 15-30% of length. "
                          "15-20 years: 30-40%. 20+ years: 35-50%."
        }
        return references.get(topic, "Topic not found in quick reference.")
