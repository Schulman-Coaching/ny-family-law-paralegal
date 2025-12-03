"""Financial document analysis for family law cases."""

from typing import Dict, List, Optional


class FinancialDocumentAnalyzer:
    """Specialized tool for financial document analysis"""

    def net_worth_preparer(self) -> Dict[str, List[str]]:
        """Guides through UD-8 completion.

        Returns:
            Sections and fields for net worth statement
        """
        sections = {
            'Income': [
                'Gross salary',
                'Bonuses',
                'Business income',
                'Investment income'
            ],
            'Assets': [
                'Real estate (market value)',
                'Bank accounts',
                'Securities',
                'Retirement accounts',
                'Vehicles',
                'Personal property'
            ],
            'Liabilities': [
                'Mortgages',
                'Loans',
                'Credit card debt',
                'Tax liabilities'
            ],
            'Expenses': [
                'Housing',
                'Utilities',
                'Food',
                'Insurance',
                'Child-related'
            ]
        }
        return sections

    def support_calculator(self, payor_income: float, payee_income: float,
                          num_children: int = 0, custody_percentage: float = 0.5) -> Dict[str, float]:
        """Calculates child support per NY Domestic Relations Law.

        Args:
            payor_income: Annual income of paying parent
            payee_income: Annual income of receiving parent
            num_children: Number of children
            custody_percentage: Percentage of time with payor (0.0 to 1.0)

        Returns:
            Dictionary with support calculation details
        """
        # NY Child Support Standards Act percentages
        percentage_by_children = {
            1: 0.17,
            2: 0.25,
            3: 0.29,
            4: 0.31,
            5: 0.35
        }

        combined_income = payor_income + payee_income
        # 2024 income cap is $183,000
        capped_income = min(combined_income, 183000)

        if num_children == 0:
            child_support = 0.0
        else:
            percentage = percentage_by_children.get(num_children, 0.35)
            payor_share = payor_income / combined_income if combined_income > 0 else 0
            child_support = capped_income * percentage * payor_share

        return {
            'combined_parental_income': combined_income,
            'capped_income': capped_income,
            'payor_percentage': payor_income / combined_income if combined_income > 0 else 0,
            'basic_child_support': child_support,
            'monthly_support': child_support / 12
        }


class DiscoveryDocumentGenerator:
    """Creates standardized discovery documents"""

    def interrogatory_bank(self, case_type: str) -> List[str]:
        """Library of standard interrogatories.

        Args:
            case_type: Type of case (divorce, custody)

        Returns:
            List of standard interrogatories
        """
        bank = {
            'divorce': [
                'Identify all bank accounts held individually or jointly in the last 3 years.',
                'Describe the circumstances leading to the marital breakdown.',
                'List all real property owned individually or jointly.',
                'Identify all sources of income for the past 3 years.',
                'List all credit cards and outstanding balances.',
                'Describe any gifts or inheritances received during the marriage.'
            ],
            'custody': [
                'Describe your proposed parenting schedule.',
                'List all individuals who provide childcare.',
                'Describe the child\'s educational and medical history.',
                'Identify any concerns about the other parent\'s ability to care for the child.',
                'Describe the child\'s daily routine and extracurricular activities.',
                'List all residences where the child has lived in the past 5 years.'
            ],
            'support': [
                'List all current sources of income.',
                'Describe your current employment and work history.',
                'Identify all monthly expenses.',
                'Describe any changes in financial circumstances since separation.',
                'List all assets acquired during the marriage.'
            ]
        }
        return bank.get(case_type, [])

    def document_request_bank(self, case_type: str) -> List[str]:
        """Library of standard document requests.

        Args:
            case_type: Type of case

        Returns:
            List of standard document requests
        """
        requests = {
            'divorce': [
                'Tax returns for the past 3 years',
                'Bank statements for all accounts for the past 12 months',
                'Pay stubs for the past 6 months',
                'Retirement account statements',
                'Real estate appraisals',
                'Business financial statements (if applicable)'
            ],
            'custody': [
                'School records and report cards',
                'Medical records',
                'Communications between parties regarding the child',
                'Calendar showing current parenting time',
                'Photos of living arrangements'
            ]
        }
        return requests.get(case_type, [])


class CorrespondenceManager:
    """Manages standardized correspondence"""

    def template_letters(self) -> Dict[str, str]:
        """Library of letter templates.

        Returns:
            Dictionary of letter templates
        """
        return {
            'good_faith': (
                "Dear [Opposing Counsel],\n\n"
                "Pursuant to [rule], we write in good faith to resolve the outstanding "
                "discovery issues in this matter. Specifically, we request the following:\n\n"
                "[List specific requests]\n\n"
                "Please respond within [X] days. If we cannot resolve this matter, "
                "we will be compelled to seek court intervention.\n\n"
                "Very truly yours,"
            ),
            'document_production': (
                "Dear [Opposing Counsel],\n\n"
                "Enclosed please find documents responsive to your demand dated [date]. "
                "The following documents are included:\n\n"
                "[List documents]\n\n"
                "Please note that certain documents have been redacted to protect "
                "privileged information as indicated.\n\n"
                "Very truly yours,"
            ),
            'status_update': (
                "Dear [Client],\n\n"
                "This letter provides a status update on [case name]. "
                "Since our last communication:\n\n"
                "[List updates]\n\n"
                "The next steps in your case are:\n\n"
                "[List next steps]\n\n"
                "Please contact our office if you have any questions.\n\n"
                "Very truly yours,"
            ),
            'settlement_proposal': (
                "Dear [Opposing Counsel],\n\n"
                "On behalf of our client, we are submitting the following settlement "
                "proposal for your client's consideration:\n\n"
                "[Proposal terms]\n\n"
                "This offer remains open for [X] days. Please advise if your client "
                "wishes to discuss or counter-propose.\n\n"
                "Very truly yours,"
            )
        }

    def get_template(self, template_type: str) -> Optional[str]:
        """Gets a specific letter template.

        Args:
            template_type: Type of template to retrieve

        Returns:
            Template text or None if not found
        """
        return self.template_letters().get(template_type)
