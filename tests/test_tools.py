"""Tests for individual paralegal tools."""

import pytest
from datetime import datetime, timedelta

from src.tools import (
    CalendarManager,
    DocumentDrafter,
    DiscoveryManager,
    ClientCommunicator,
    CourtFiler,
    FinancialDocumentAnalyzer
)


class TestCalendarManager:
    def test_critical_dates_exist(self):
        calendar = CalendarManager()
        assert 'motion_response' in calendar.critical_dates
        assert 'discovery_response' in calendar.critical_dates

    def test_calculate_deadline_motion_response(self):
        calendar = CalendarManager()
        deadline = calendar.calculate_deadline('motion_response', 'today')
        expected = datetime.now() + timedelta(days=13)
        assert deadline.date() == expected.date()

    def test_create_matter_checklist(self):
        calendar = CalendarManager()
        checklist = calendar.create_matter_checklist('initial_filing')
        assert 'Client intake form' in checklist
        assert 'Conflict check' in checklist


class TestDocumentDrafter:
    def test_templates_exist(self):
        drafter = DocumentDrafter()
        assert 'summons' in drafter.templates
        assert 'net_worth' in drafter.templates

    def test_generate_document_net_worth(self):
        drafter = DocumentDrafter()
        result = drafter.generate_document('net_worth', {'name': 'Test'})
        assert result['form'] == 'NYSCEF Form UD-8'

    def test_proofread_checklist(self):
        drafter = DocumentDrafter()
        checklist = drafter.proofread_checklist()
        assert len(checklist) > 0
        assert 'All parties named correctly' in checklist


class TestDiscoveryManager:
    def test_standard_demands(self):
        discovery = DiscoveryManager()
        matrimonial = discovery.get_standard_demands('matrimonial')
        assert 'Net Worth Statement' in matrimonial

    def test_create_discovery_log(self):
        discovery = DiscoveryManager()
        log = discovery.create_discovery_log('CASE-001')
        assert 'requested' in log
        assert 'outstanding' in log
        assert log['case_id'] == 'CASE-001'


class TestClientCommunicator:
    def test_client_intake_form(self):
        communicator = ClientCommunicator()
        form = communicator.client_intake_form()
        assert 'personal_info' in form
        assert 'marital_info' in form
        assert 'asset_info' in form

    def test_expectation_setting_scripts(self):
        communicator = ClientCommunicator()
        script = communicator.expectation_setting_scripts('slow_process')
        assert 'months' in script


class TestCourtFiler:
    def test_motion_packet_checklist(self):
        filer = CourtFiler()
        checklist = filer.motion_packet_checklist('order_to_show_cause')
        assert 'Attorney Affirmation/Affidavit' in checklist
        assert 'Proposed Order to Show Cause' in checklist

    def test_efiling_procedure(self):
        filer = CourtFiler()
        procedure = filer.efiling_procedure('NYSCEF')
        assert 'Log in to NYSCEF' in procedure

    def test_county_info(self):
        filer = CourtFiler()
        info = filer.get_county_info('New York')
        assert 'NYSCEF mandatory' in info


class TestFinancialDocumentAnalyzer:
    def test_net_worth_preparer(self):
        analyzer = FinancialDocumentAnalyzer()
        sections = analyzer.net_worth_preparer()
        assert 'Income' in sections
        assert 'Assets' in sections
        assert 'Liabilities' in sections

    def test_support_calculator(self):
        analyzer = FinancialDocumentAnalyzer()
        result = analyzer.support_calculator(
            payor_income=100000,
            payee_income=50000,
            num_children=2
        )
        assert 'combined_parental_income' in result
        assert result['combined_parental_income'] == 150000
        assert 'monthly_support' in result
