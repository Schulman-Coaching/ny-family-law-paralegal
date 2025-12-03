"""Document drafting and template management for NY family law."""

from typing import Any, Callable, List


class DocumentDrafter:
    """Handles document preparation with NY-specific templates"""

    templates = {
        'summons': 'NYSCEF Form UD-1',
        'net_worth': 'NYSCEF Form UD-8',
        'custody_petition': 'Family Court Form 6-1',
        'support_petition': 'Family Court Form 4-1'
    }

    def generate_document(self, doc_type: str, client_data: dict) -> Any:
        """Populates template with client-specific information.

        Args:
            doc_type: Type of document to generate
            client_data: Dictionary containing client information

        Returns:
            Generated document or error message
        """
        document_map: dict[str, Callable] = {
            'net_worth': self._populate_net_worth,
            'summons': self._populate_summons,
            'custody_petition': self._populate_custody_petition
        }
        return document_map.get(doc_type, lambda x: "Template not found")(client_data)

    def _populate_net_worth(self, client_data: dict) -> dict:
        """Populates UD-8 Net Worth Statement."""
        return {
            'form': self.templates['net_worth'],
            'client_data': client_data,
            'sections': ['Income', 'Assets', 'Liabilities', 'Expenses']
        }

    def _populate_summons(self, client_data: dict) -> dict:
        """Populates UD-1 Summons."""
        return {
            'form': self.templates['summons'],
            'client_data': client_data,
            'sections': ['Plaintiff Info', 'Defendant Info', 'Action Type']
        }

    def _populate_custody_petition(self, client_data: dict) -> dict:
        """Populates custody petition."""
        return {
            'form': self.templates['custody_petition'],
            'client_data': client_data,
            'sections': ['Petitioner Info', 'Child Info', 'Custody Request']
        }

    def proofread_checklist(self) -> List[str]:
        """Returns proofreading checklist for document review."""
        return [
            'All parties named correctly',
            'Index number consistent throughout',
            'County jurisdiction verified',
            'Dates formatted correctly',
            'Financial figures cross-checked',
            'Exhibits properly referenced',
            'Service requirements met'
        ]

    def get_available_templates(self) -> dict:
        """Returns all available document templates."""
        return self.templates.copy()
