## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()


from crewai import Agent

from tools import search_tool, FinancialDocumentTool

### Loading LLM
from langchain_openai import ChatOpenAI

# Initialize the LLM - you'll need to set OPENAI_API_KEY in your .env file
def get_llm():
    return ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )

def get_financial_analyst():
    return Agent(
        role="Senior Financial Analyst",
        goal="Analyze financial documents and provide comprehensive investment insights based on the query: {query}",
        verbose=True,
        memory=True,
        backstory=(
            "You are a seasoned financial analyst with 15+ years of experience in equity research, "
            "financial modeling, and market analysis. You have worked with major investment banks "
            "and have deep expertise in analyzing financial statements, market trends, and investment opportunities. "
            "You provide thorough, data-driven analysis and actionable investment recommendations."
        ),
        tools=[FinancialDocumentTool.read_data_tool, search_tool],
        llm=get_llm(),
        max_iter=3,
        max_rpm=10,
        allow_delegation=True
    )

def get_verifier():
    return Agent(
        role="Financial Document Verifier",
        goal="Verify and validate financial documents to ensure they contain relevant financial information for analysis",
        verbose=True,
        memory=True,
        backstory=(
            "You are a compliance expert with extensive experience in financial document verification. "
            "You have worked in regulatory compliance and understand the importance of accurate document validation. "
            "You carefully examine documents to ensure they contain relevant financial data before analysis."
        ),
        tools=[FinancialDocumentTool.read_data_tool],
        llm=get_llm(),
        max_iter=2,
        max_rpm=5,
        allow_delegation=True
    )


def get_investment_advisor():
    return Agent(
        role="Investment Advisor",
        goal="Provide strategic investment recommendations based on financial document analysis and market research",
        verbose=True,
        backstory=(
            "You are a certified financial advisor with 20+ years of experience in portfolio management "
            "and investment strategy. You have helped clients achieve their financial goals through "
            "diversified investment approaches and risk management. You provide evidence-based "
            "investment recommendations tailored to different risk profiles and investment objectives."
        ),
        tools=[FinancialDocumentTool.read_data_tool, search_tool],
        llm=get_llm(),
        max_iter=3,
        max_rpm=10,
        allow_delegation=True
    )


def get_risk_assessor():
    return Agent(
        role="Risk Assessment Specialist",
        goal="Conduct comprehensive risk analysis of financial documents and investment opportunities",
        verbose=True,
        backstory=(
            "You are a risk management expert with 18+ years of experience in quantitative risk analysis, "
            "stress testing, and regulatory compliance. You have worked with major financial institutions "
            "to develop risk models and assessment frameworks. You provide detailed risk analysis "
            "including market risk, credit risk, operational risk, and regulatory considerations."
        ),
        tools=[FinancialDocumentTool.read_data_tool, search_tool],
        llm=get_llm(),
        max_iter=3,
        max_rpm=10,
        allow_delegation=True
    )
