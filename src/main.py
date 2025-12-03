#!/usr/bin/env python3
"""NY Family Law Paralegal Tools - Command Line Interface"""

from typing import Union

from .tools import (
    CalendarManager,
    DocumentDrafter,
    DiscoveryManager,
    ClientCommunicator,
    CourtFiler,
    FinancialDocumentAnalyzer,
    DiscoveryDocumentGenerator,
    CorrespondenceManager
)
from .workflows import ParalegalWorkflowIntegrator, FamilyLawParalegalReference


def print_section(title: str, items: Union[list, dict]):
    """Helper to print formatted sections."""
    print(f"\n{'=' * 50}")
    print(f"  {title}")
    print('=' * 50)
    if isinstance(items, dict):
        for key, value in items.items():
            print(f"  {key}:")
            if isinstance(value, list):
                for item in value:
                    print(f"    - {item}")
            else:
                print(f"    {value}")
    elif isinstance(items, list):
        for item in items:
            print(f"  - {item}")
    print()


def demo_calendar():
    """Demonstrate CalendarManager functionality."""
    calendar = CalendarManager()

    print_section("Calendar Manager - Critical Deadlines", calendar.get_all_deadlines())

    # Calculate a deadline
    deadline = calendar.calculate_deadline('motion_response', 'today')
    print(f"  Motion response deadline from today: {deadline.strftime('%Y-%m-%d')}")

    print_section("Initial Filing Checklist", calendar.create_matter_checklist('initial_filing'))


def demo_document_drafter():
    """Demonstrate DocumentDrafter functionality."""
    drafter = DocumentDrafter()

    print_section("Available Document Templates", drafter.get_available_templates())
    print_section("Proofreading Checklist", drafter.proofread_checklist())


def demo_discovery():
    """Demonstrate DiscoveryManager functionality."""
    discovery = DiscoveryManager()

    print_section("Matrimonial Discovery Demands", discovery.get_standard_demands('matrimonial'))
    print_section("Custody Discovery Demands", discovery.get_standard_demands('custody'))
    print_section("Document Analysis Matrix", discovery.document_analysis_matrix())


def demo_court_filer():
    """Demonstrate CourtFiler functionality."""
    filer = CourtFiler()

    print_section("Order to Show Cause Checklist", filer.motion_packet_checklist('order_to_show_cause'))
    print_section("NYSCEF Filing Procedure", filer.efiling_procedure('NYSCEF'))
    print_section("Available Counties", filer.get_all_counties())


def demo_financial():
    """Demonstrate FinancialDocumentAnalyzer functionality."""
    financial = FinancialDocumentAnalyzer()

    print_section("Net Worth Statement Sections", financial.net_worth_preparer())

    # Example support calculation
    calc = financial.support_calculator(
        payor_income=100000,
        payee_income=50000,
        num_children=2
    )
    print_section("Child Support Calculation Example", calc)


def demo_workflow():
    """Demonstrate ParalegalWorkflowIntegrator functionality."""
    workflow = ParalegalWorkflowIntegrator()

    print("\n" + "=" * 50)
    print("  Divorce Workflow Steps")
    print("=" * 50)

    steps = workflow.run_divorce_workflow({'client_name': 'Example Client'})
    for step_name, _ in steps:
        print(f"  {step_name}")

    print_section("Case Binder Structure", workflow.create_case_binder('divorce'))


def demo_reference():
    """Demonstrate FamilyLawParalegalReference functionality."""
    reference = FamilyLawParalegalReference()

    print_section("Core Practice Areas", reference.get_all_areas())
    print_section("Matrimonial Checklist", reference.get_area_checklist('matrimonial'))

    print("\n  Quick References:")
    for topic in ['service', 'child_support', 'maintenance']:
        print(f"\n  [{topic.upper()}]")
        print(f"  {reference.quick_reference(topic)}")


def main():
    """Main entry point for the CLI."""
    print("\n" + "#" * 60)
    print("#" + " " * 58 + "#")
    print("#     NY Family Law Paralegal Tools - Demo               #")
    print("#" + " " * 58 + "#")
    print("#" * 60)

    print("\nThis toolkit provides comprehensive support for NY family")
    print("law paralegals, including deadline management, document")
    print("drafting, discovery tracking, and workflow automation.\n")

    # Run all demos
    demo_calendar()
    demo_document_drafter()
    demo_discovery()
    demo_court_filer()
    demo_financial()
    demo_workflow()
    demo_reference()

    print("\n" + "=" * 60)
    print("  Usage Examples")
    print("=" * 60)
    print("""
  # Standalone tool usage
  from src.tools import CalendarManager, DocumentDrafter

  calendar = CalendarManager()
  deadline = calendar.calculate_deadline('motion_response', '2024-01-15')

  drafter = DocumentDrafter()
  doc = drafter.generate_document('net_worth', client_data)

  # Integrated workflow usage
  from src.workflows import ParalegalWorkflowIntegrator

  workflow = ParalegalWorkflowIntegrator()
  divorce_steps = workflow.run_divorce_workflow(client_data)

  # Quick reference
  from src.workflows import FamilyLawParalegalReference

  reference = FamilyLawParalegalReference()
  checklist = reference.get_area_checklist('custody')
""")

    print("\n" + "#" * 60)
    print("  Demo Complete!")
    print("#" * 60 + "\n")


if __name__ == "__main__":
    main()
