"""NY court filing procedures and requirements."""

from typing import Dict, List


class CourtFiler:
    """Handles NY court filing procedures and requirements"""

    def __init__(self):
        self.county_specifics = {
            'New York': [
                'NYSCEF mandatory',
                'Commercial Division for high-net-worth'
            ],
            'Kings': [
                'E-filing required for Supreme',
                'Different forms for Family Court'
            ],
            'Queens': [
                'Specific motion sequences',
                'Local form requirements'
            ],
            'Westchester': [
                'Pilot program differences',
                'Mandatory mediation referral'
            ],
            'Nassau': [
                'NYSCEF mandatory for Supreme',
                'Specific matrimonial part rules'
            ],
            'Suffolk': [
                'E-filing for Supreme Civil',
                'Specific discovery timelines'
            ]
        }

    def motion_packet_checklist(self, motion_type: str) -> List[str]:
        """Ensures complete motion packets.

        Args:
            motion_type: Type of motion being filed

        Returns:
            Checklist of required documents
        """
        packets = {
            'order_to_show_cause': [
                'Notice of Motion (OSC)',
                'Attorney Affirmation/Affidavit',
                'Client Affidavit',
                'Supporting Exhibits',
                'Proposed Order to Show Cause',
                'Affidavit of Service',
                'Supporting Memorandum of Law (if required)',
                'Request for Judicial Intervention (if first filing)'
            ],
            'discovery_motion': [
                'Good Faith Letter (attached as Exhibit A)',
                'Affirmation detailing discovery efforts',
                'Discovery demands (Exhibit B)',
                'Responses received (Exhibit C)',
                'Proposed Order'
            ],
            'temporary_support': [
                'Notice of Motion',
                'Affidavit in Support',
                'Statement of Net Worth',
                'Supporting Income Documentation',
                'Proposed Order'
            ],
            'custody_modification': [
                'Notice of Motion/Petition',
                'Affidavit demonstrating change in circumstances',
                'Proposed parenting schedule',
                'Supporting exhibits',
                'Affidavit of Service'
            ]
        }
        return packets.get(motion_type, [])

    def efiling_procedure(self, system: str = 'NYSCEF') -> List[str]:
        """Provides e-filing instructions.

        Args:
            system: Filing system (NYSCEF, Family_Court)

        Returns:
            List of procedural steps
        """
        procedures = {
            'NYSCEF': [
                'Log in to NYSCEF',
                'Select "New Case" or "Existing Case"',
                'Upload documents in PDF format',
                'Pay filing fees',
                'Serve other party via e-service if registered'
            ],
            'Family_Court': [
                'Check if county accepts e-filing',
                'Use NYSCEF Family',
                'Alternative: file in person with copies for service'
            ]
        }
        return procedures.get(system, [])

    def get_county_info(self, county: str) -> List[str]:
        """Gets county-specific filing information.

        Args:
            county: NY county name

        Returns:
            List of county-specific requirements
        """
        return self.county_specifics.get(county, ['Contact local court for specific requirements'])

    def get_all_counties(self) -> List[str]:
        """Returns list of all counties with stored information."""
        return list(self.county_specifics.keys())
