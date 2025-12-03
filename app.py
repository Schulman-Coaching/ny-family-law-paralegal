"""NY Family Law Paralegal Tools - Streamlit Web Application"""

import streamlit as st
from datetime import datetime, timedelta

# Import tools
from src.tools import (
    CalendarManager,
    DocumentDrafter,
    DiscoveryManager,
    ClientCommunicator,
    CourtFiler,
    FinancialDocumentAnalyzer,
    DiscoveryDocumentGenerator,
    CorrespondenceManager
)
from src.workflows import ParalegalWorkflowIntegrator, FamilyLawParalegalReference

# Page configuration
st.set_page_config(
    page_title="NY Family Law Paralegal Tools",
    page_icon="⚖️",
    layout="wide"
)

# Initialize tools
@st.cache_resource
def init_tools():
    return {
        'calendar': CalendarManager(),
        'drafter': DocumentDrafter(),
        'discovery': DiscoveryManager(),
        'communicator': ClientCommunicator(),
        'filer': CourtFiler(),
        'financial': FinancialDocumentAnalyzer(),
        'discovery_gen': DiscoveryDocumentGenerator(),
        'correspondence': CorrespondenceManager(),
        'workflow': ParalegalWorkflowIntegrator(),
        'reference': FamilyLawParalegalReference()
    }

tools = init_tools()

# Sidebar navigation
st.sidebar.title("⚖️ NY Family Law Tools")
page = st.sidebar.radio(
    "Select Tool",
    [
        "🏠 Home",
        "📅 Deadline Calculator",
        "💰 Child Support Calculator",
        "📋 Motion Checklists",
        "🔍 Discovery Manager",
        "📁 Court Filing Info",
        "📝 Letter Templates",
        "📖 Quick Reference"
    ]
)

# Home page
if page == "🏠 Home":
    st.title("⚖️ NY Family Law Paralegal Tools")
    st.markdown("---")

    st.markdown("""
    Welcome to the **NY Family Law Paralegal Tools** - a comprehensive toolkit designed
    specifically for family law paralegals practicing in New York.

    ### Features

    Use the sidebar to access:

    - **📅 Deadline Calculator** - Calculate NY court deadlines automatically
    - **💰 Child Support Calculator** - CSSA-compliant support calculations
    - **📋 Motion Checklists** - Complete packet requirements for various motions
    - **🔍 Discovery Manager** - Standard demands and document analysis
    - **📁 Court Filing Info** - County-specific rules and NYSCEF procedures
    - **📝 Letter Templates** - Professional correspondence templates
    - **📖 Quick Reference** - Essential NY family law information
    """)

    st.markdown("---")

    # Quick stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Practice Areas", "7")
    with col2:
        st.metric("Document Templates", "4")
    with col3:
        st.metric("Counties Covered", "6")

# Deadline Calculator
elif page == "📅 Deadline Calculator":
    st.title("📅 Deadline Calculator")
    st.markdown("Calculate NY family court deadlines based on event type.")

    col1, col2 = st.columns(2)

    with col1:
        event_type = st.selectbox(
            "Event Type",
            options=list(tools['calendar'].critical_dates.keys()),
            format_func=lambda x: x.replace('_', ' ').title()
        )

        start_date = st.date_input("Start Date", datetime.now())

    with col2:
        st.markdown("### Deadline Periods")
        for event, days in tools['calendar'].critical_dates.items():
            st.write(f"**{event.replace('_', ' ').title()}**: {days} days")

    if st.button("Calculate Deadline", type="primary"):
        deadline = tools['calendar'].calculate_deadline(event_type, start_date.strftime('%Y-%m-%d'))
        if deadline:
            st.success(f"**Deadline: {deadline.strftime('%B %d, %Y')}**")
            days_until = (deadline - datetime.now()).days
            st.info(f"That's {days_until} days from today.")

    st.markdown("---")
    st.subheader("Stage Checklists")
    stage = st.selectbox("Select Case Stage", ['initial_filing', 'discovery', 'trial_prep'])
    checklist = tools['calendar'].create_matter_checklist(stage)
    for item in checklist:
        st.checkbox(item, key=f"checklist_{item}")

# Child Support Calculator
elif page == "💰 Child Support Calculator":
    st.title("💰 Child Support Calculator")
    st.markdown("Calculate child support per NY Child Support Standards Act (CSSA)")

    st.warning("⚠️ This calculator provides estimates only. Actual support amounts may vary based on judicial discretion and case-specific factors.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Payor (Non-Custodial Parent)")
        payor_income = st.number_input("Annual Gross Income ($)", min_value=0, value=75000, step=1000)

    with col2:
        st.subheader("Payee (Custodial Parent)")
        payee_income = st.number_input("Annual Gross Income ($)", min_value=0, value=45000, step=1000, key="payee")

    num_children = st.slider("Number of Children", min_value=1, max_value=5, value=2)

    if st.button("Calculate Support", type="primary"):
        result = tools['financial'].support_calculator(payor_income, payee_income, num_children)

        st.markdown("---")
        st.subheader("Calculation Results")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Combined Income", f"${result['combined_parental_income']:,.0f}")
        with col2:
            st.metric("Capped Income", f"${result['capped_income']:,.0f}")
        with col3:
            st.metric("Payor Share", f"{result['payor_percentage']:.1%}")

        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Annual Child Support", f"${result['basic_child_support']:,.2f}")
        with col2:
            st.metric("Monthly Child Support", f"${result['monthly_support']:,.2f}", delta=None)

    st.markdown("---")
    st.subheader("CSSA Percentages")
    percentages = {"1 child": "17%", "2 children": "25%", "3 children": "29%", "4 children": "31%", "5+ children": "35%"}
    for children, pct in percentages.items():
        st.write(f"**{children}**: {pct}")

# Motion Checklists
elif page == "📋 Motion Checklists":
    st.title("📋 Motion Packet Checklists")
    st.markdown("Ensure complete motion packets with these checklists.")

    motion_types = {
        'order_to_show_cause': 'Order to Show Cause',
        'discovery_motion': 'Discovery Motion',
        'temporary_support': 'Temporary Support',
        'custody_modification': 'Custody Modification'
    }

    motion_type = st.selectbox(
        "Select Motion Type",
        options=list(motion_types.keys()),
        format_func=lambda x: motion_types[x]
    )

    checklist = tools['filer'].motion_packet_checklist(motion_type)

    if checklist:
        st.subheader(f"{motion_types[motion_type]} Checklist")

        completed = 0
        for item in checklist:
            if st.checkbox(item, key=f"motion_{item}"):
                completed += 1

        progress = completed / len(checklist)
        st.progress(progress)
        st.write(f"**{completed}/{len(checklist)} items completed**")
    else:
        st.info("No checklist available for this motion type.")

# Discovery Manager
elif page == "🔍 Discovery Manager":
    st.title("🔍 Discovery Manager")

    tab1, tab2, tab3 = st.tabs(["Standard Demands", "Interrogatories", "Document Analysis"])

    with tab1:
        st.subheader("Standard Discovery Demands")
        case_type = st.selectbox("Case Type", ['matrimonial', 'custody'])
        demands = tools['discovery'].get_standard_demands(case_type)

        st.markdown("**Required Documents:**")
        for demand in demands:
            st.write(f"• {demand}")

    with tab2:
        st.subheader("Standard Interrogatories")
        interrog_type = st.selectbox("Interrogatory Type", ['divorce', 'custody', 'support'], key="interrog")
        interrogatories = tools['discovery_gen'].interrogatory_bank(interrog_type)

        for i, interrog in enumerate(interrogatories, 1):
            st.write(f"**{i}.** {interrog}")

    with tab3:
        st.subheader("Document Analysis Matrix")
        matrix = tools['discovery'].document_analysis_matrix()

        for doc_type, items in matrix.items():
            with st.expander(f"📄 {doc_type}"):
                st.markdown("**Look for:**")
                for item in items:
                    st.write(f"• {item}")

# Court Filing Info
elif page == "📁 Court Filing Info":
    st.title("📁 Court Filing Information")

    tab1, tab2 = st.tabs(["County Information", "E-Filing Procedures"])

    with tab1:
        st.subheader("County-Specific Requirements")
        county = st.selectbox("Select County", tools['filer'].get_all_counties())

        info = tools['filer'].get_county_info(county)
        st.markdown(f"### {county} County")
        for item in info:
            st.write(f"• {item}")

    with tab2:
        st.subheader("E-Filing Procedures")
        system = st.selectbox("Filing System", ['NYSCEF', 'Family_Court'])

        procedures = tools['filer'].efiling_procedure(system)
        st.markdown(f"### {system} Procedure")
        for i, step in enumerate(procedures, 1):
            st.write(f"**Step {i}:** {step}")

# Letter Templates
elif page == "📝 Letter Templates":
    st.title("📝 Letter Templates")
    st.markdown("Professional correspondence templates for family law practice.")

    templates = tools['correspondence'].template_letters()

    template_names = {
        'good_faith': 'Good Faith Letter',
        'document_production': 'Document Production Cover',
        'status_update': 'Client Status Update',
        'settlement_proposal': 'Settlement Proposal'
    }

    template_type = st.selectbox(
        "Select Template",
        options=list(template_names.keys()),
        format_func=lambda x: template_names[x]
    )

    template = templates.get(template_type, "")

    st.subheader(template_names[template_type])
    st.text_area("Template", template, height=300)

    if st.button("Copy to Clipboard"):
        st.code(template)
        st.success("Template displayed above - copy as needed!")

# Quick Reference
elif page == "📖 Quick Reference":
    st.title("📖 Quick Reference Guide")

    tab1, tab2, tab3 = st.tabs(["Practice Areas", "Checklists", "Quick Facts"])

    with tab1:
        st.subheader("Core Practice Areas")
        areas = tools['reference'].get_all_areas()
        for area, description in areas.items():
            with st.expander(f"**{area.replace('_', ' ').title()}**"):
                st.write(description)
                workflow = tools['reference'].integrated_workflow(area)
                if workflow:
                    st.markdown("**Recommended Tools:**")
                    st.write(" → ".join(workflow))

    with tab2:
        st.subheader("Practice Area Checklists")
        area = st.selectbox("Select Area", ['matrimonial', 'custody', 'support', 'protection'])
        checklist = tools['reference'].get_area_checklist(area)

        for item in checklist:
            st.checkbox(item, key=f"ref_{item}")

    with tab3:
        st.subheader("Quick Reference Facts")
        topics = ['service', 'filing_fees', 'discovery_timeline', 'child_support', 'maintenance']

        for topic in topics:
            with st.expander(f"**{topic.replace('_', ' ').title()}**"):
                st.write(tools['reference'].quick_reference(topic))

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("Built for NY Family Law Paralegals")
st.sidebar.markdown("[GitHub Repository](https://github.com/Schulman-Coaching/ny-family-law-paralegal)")
