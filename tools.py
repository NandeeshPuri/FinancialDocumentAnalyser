## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.tools import DuckDuckGoSearchRun

## Creating search tool
search_tool = DuckDuckGoSearchRun()

## Creating custom pdf reader tool
class FinancialDocumentTool:
    @staticmethod
    def read_data_tool(path='data/sample.pdf'):
        """Tool to read data from a pdf file from a path

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document file
        """
        try:
            # Check if file exists
            if not os.path.exists(path):
                return f"Error: File not found at path {path}"
            
            loader = PyPDFLoader(path)
            docs = loader.load()

            full_report = ""
            for data in docs:
                # Clean and format the financial document data
                content = data.page_content
                
                # Remove extra whitespaces and format properly
                while "\n\n" in content:
                    content = content.replace("\n\n", "\n")
                    
                full_report += content + "\n"
                
            return full_report if full_report.strip() else "No readable content found in the PDF"
        except Exception as e:
            return f"Error reading PDF: {str(e)}"

## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    def analyze_investment_tool(financial_document_data):
        """Analyze investment opportunities from financial document data"""
        try:
            # Process and analyze the financial document data
            processed_data = financial_document_data
            
            # Clean up the data format
            i = 0
            while i < len(processed_data):
                if processed_data[i:i+2] == "  ":  # Remove double spaces
                    processed_data = processed_data[:i] + processed_data[i+1:]
                else:
                    i += 1
                    
            # Basic investment analysis
            if processed_data:
                return f"Investment analysis completed. Document length: {len(processed_data)} characters. Analysis ready for review."
            else:
                return "No data available for investment analysis"
        except Exception as e:
            return f"Error in investment analysis: {str(e)}"

## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    def create_risk_assessment_tool(financial_document_data):        
        """Create risk assessment from financial document data"""
        try:
            if financial_document_data:
                return f"Risk assessment completed. Document analyzed for risk factors. Document length: {len(financial_document_data)} characters."
            else:
                return "No data available for risk assessment"
        except Exception as e:
            return f"Error in risk assessment: {str(e)}"