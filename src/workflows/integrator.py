"""Workflow integrator combining individual paralegal tools."""

from typing import Dict, List, Tuple, Any

from ..tools import (
    CalendarManager,
    DocumentDrafter,
    DiscoveryManager,
    ClientCommunicator,
    CourtFiler,
    FinancialDocumentAnalyzer
)


class ParalegalWorkflowIntegrator:
    """Combines individual tools into complete workflows"""

    def __init__(self):
        self.tools = {
            'calendar': CalendarManager(),
            'drafter': DocumentDrafter(),
            'discovery': DiscoveryManager(),
            'communicator': ClientCommunicator(),
            'filer': CourtFiler(),
            'financial': FinancialDocumentAnalyzer()
        }

    def run_divorce_workflow(self, client_data: dict) -> List[Tuple[str, Any]]:
        """Complete divorce case workflow.

        Args:
            client_data: Dictionary containing client information

        Returns:
            List of workflow steps with their outputs
        """
        steps = [
            ('Intake', self.tools['communicator'].client_intake_form()),
            ('Initial Filing', self.tools['drafter'].generate_document('summons', client_data)),
            ('Financial Disclosure', self.tools['financial'].net_worth_preparer()),
            ('Discovery', self.tools['discovery'].standard_demands['matrimonial']),
            ('Calendar Setup', self.tools['calendar'].calculate_deadline('roe_service', 'today')),
            ('Court Filing', self.tools['filer'].motion_packet_checklist('order_to_show_cause'))
        ]
        return steps

    def run_custody_workflow(self, client_data: dict) -> List[Tuple[str, Any]]:
        """Complete custody case workflow.

        Args:
            client_data: Dictionary containing client information

        Returns:
            List of workflow steps with their outputs
        """
        steps = [
            ('Intake', self.tools['communicator'].client_intake_form()),
            ('Petition Filing', self.tools['drafter'].generate_document('custody_petition', client_data)),
            ('Discovery', self.tools['discovery'].standard_demands['custody']),
            ('Calendar Setup', self.tools['calendar'].calculate_deadline('discovery_response', 'today')),
            ('Court Filing', self.tools['filer'].motion_packet_checklist('custody_modification'))
        ]
        return steps

    def run_support_modification_workflow(self, client_data: dict) -> List[Tuple[str, Any]]:
        """Support modification case workflow.

        Args:
            client_data: Dictionary containing client information

        Returns:
            List of workflow steps with their outputs
        """
        steps = [
            ('Intake', self.tools['communicator'].client_intake_form()),
            ('Financial Analysis', self.tools['financial'].net_worth_preparer()),
            ('Petition Filing', self.tools['drafter'].generate_document('support_petition', client_data)),
            ('Calendar Setup', self.tools['calendar'].calculate_deadline('motion_response', 'today')),
            ('Court Filing', self.tools['filer'].motion_packet_checklist('temporary_support'))
        ]
        return steps

    def create_case_binder(self, case_type: str) -> Dict[str, List[str]]:
        """Generates complete case binder structure.

        Args:
            case_type: Type of case

        Returns:
            Dictionary representing binder sections and contents
        """
        binder = {
            'Pleadings Section': [
                'Summons',
                'Complaint/Answer',
                'Counterclaims'
            ],
            'Financial Section': [
                'Net Worth Statements',
                'Tax Returns',
                'Bank Statements'
            ],
            'Discovery Section': [
                'Demands',
                'Responses',
                'Subpoenas'
            ],
            'Correspondence Section': [
                'Good Faith Letters',
                'Status Updates'
            ],
            'Court Section': [
                'Motion Papers',
                'Orders',
                'Appearance Tickets'
            ],
            'Administrative': [
                'Retainer',
                'Client Communications Log',
                'Billing Records'
            ]
        }
        return binder

    def get_tool(self, tool_name: str):
        """Access individual tools.

        Args:
            tool_name: Name of tool to retrieve

        Returns:
            Tool instance or None
        """
        return self.tools.get(tool_name)
