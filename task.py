## Importing libraries and files
from crewai import Task

from agents import get_financial_analyst, get_verifier, get_investment_advisor, get_risk_assessor
from tools import search_tool, FinancialDocumentTool

def get_analyze_financial_document():
    return Task(
        description="""Analyze the financial document based on the user's query: {query}
        
        Your analysis should include:
        1. Key financial metrics and ratios from the document
        2. Market position and competitive analysis
        3. Financial performance trends
        4. Investment implications and opportunities
        5. Potential risks and challenges
        
        Use the financial document tool to extract relevant data and search for current market context.""",

        expected_output="""Provide a comprehensive financial analysis including:
        - Executive Summary
        - Key Financial Metrics Analysis
        - Market Position Assessment
        - Investment Opportunities
        - Risk Factors
        - Recommendations
        
        Format the response in a clear, professional structure with bullet points and sections.""",

        agent=get_financial_analyst(),
        tools=[FinancialDocumentTool.read_data_tool, search_tool],
        async_execution=False,
    )

def get_investment_analysis():
    return Task(
        description="""Provide strategic investment recommendations based on the financial document analysis.
        
        Consider the following:
        1. Current market conditions and trends
        2. Company financial health and growth prospects
        3. Industry analysis and competitive landscape
        4. Risk-adjusted return potential
        5. Portfolio diversification opportunities
        
        User query: {query}""",

        expected_output="""Provide detailed investment recommendations including:
        - Investment Thesis
        - Target Price Analysis
        - Risk-Reward Assessment
        - Portfolio Allocation Suggestions
        - Investment Timeline
        - Alternative Investment Options
        
        Support recommendations with data and market research.""",

        agent=get_investment_advisor(),
        tools=[FinancialDocumentTool.read_data_tool, search_tool],
        async_execution=False,
    )

def get_risk_assessment():
    return Task(
        description="""Conduct a comprehensive risk assessment of the financial document and investment opportunities.
        
        Analyze the following risk categories:
        1. Market Risk - volatility, economic factors, sector-specific risks
        2. Credit Risk - financial stability, debt levels, payment capacity
        3. Operational Risk - business model, management, operational efficiency
        4. Regulatory Risk - compliance, legal, policy changes
        5. Liquidity Risk - marketability, cash flow, asset valuation
        
        User query: {query}""",

        expected_output="""Provide a detailed risk assessment including:
        - Risk Category Analysis
        - Risk Quantification (where possible)
        - Risk Mitigation Strategies
        - Risk Monitoring Recommendations
        - Stress Testing Scenarios
        - Risk-Adjusted Performance Metrics
        
        Use industry-standard risk assessment frameworks and methodologies.""",

        agent=get_risk_assessor(),
        tools=[FinancialDocumentTool.read_data_tool, search_tool],
        async_execution=False,
    )

    
def get_verification():
    return Task(
        description="""Verify and validate the uploaded document to ensure it contains relevant financial information.
        
        Check for:
        1. Document format and readability
        2. Presence of financial data (revenue, profit, assets, etc.)
        3. Financial statements or reports
        4. Company information and metrics
        5. Data quality and completeness
        
        If the document is not a financial document, provide clear feedback.""",

        expected_output="""Provide document verification results including:
        - Document Type Assessment
        - Financial Data Presence
        - Data Quality Evaluation
        - Validation Status
        - Recommendations for Analysis
        
        Be honest about document suitability for financial analysis.""",

        agent=get_verifier(),
        tools=[FinancialDocumentTool.read_data_tool],
        async_execution=False
    )