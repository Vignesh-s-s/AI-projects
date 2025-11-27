"""
Main workflow orchestration module.
Coordinates the product analysis pipeline: fetch → analyze → format → send.
"""
import os
from typing import Optional
from dotenv import load_dotenv
from airtable_client import AirtableClient, process_airtable_records
from ai_agent import ProductAnalyzer, HTMLFormatter
from gmail_client import GmailClient

load_dotenv()


class ProductAnalysisWorkflow:
    """Main workflow orchestrator for the product analysis pipeline."""
    
    def __init__(self):
        """Initialize all workflow components."""
        print("🚀 Initializing Product Analysis Workflow...")
        
        try:
            self.airtable_client = AirtableClient()
            self.analyzer = ProductAnalyzer()
            self.formatter = HTMLFormatter()
            self.gmail_client = GmailClient()
            
            print("✅ All workflow components initialized successfully\n")
        except Exception as e:
            print(f"❌ Error initializing workflow: {str(e)}")
            raise
    
    def run(self, limit: int = 20) -> bool:
        """
        Execute the complete product analysis workflow.
        
        Args:
            limit: Maximum number of products to fetch from Airtable
            
        Returns:
            True if workflow completed successfully, False otherwise
        """
        try:
            print("="*60)
            print("STARTING PRODUCT ANALYSIS WORKFLOW")
            print("="*60 + "\n")
            
            # Step 1: Fetch products from Airtable
            print("📊 Step 1/5: Fetching products from Airtable...")
            raw_records = self.airtable_client.fetch_products(limit=limit)
            
            if not raw_records:
                print("⚠️  No records found in Airtable")
                return False
            
            # Step 2: Process and clean the data
            print("\n🧹 Step 2/5: Processing product data...")
            products = process_airtable_records(raw_records)
            
            # Step 3: Analyze products with AI
            print("\n🤖 Step 3/5: Analyzing products with AI agent...")
            analysis = self.analyzer.analyze_products(products)
            
            # Step 4: Format analysis to HTML
            print("\n📧 Step 4/5: Formatting report to HTML...")
            html_report = self.formatter.format_to_html(analysis)
            
            # Step 5: Send email
            print("\n✉️  Step 5/5: Sending email report...")
            success = self.gmail_client.send_email(
                subject="Product Analysis Report",
                html_content=html_report
            )
            
            if success:
                print("\n" + "="*60)
                print("✅ WORKFLOW COMPLETED SUCCESSFULLY!")
                print("="*60)
                return True
            else:
                print("\n❌ Failed to send email")
                return False
                
        except Exception as e:
            print(f"\n❌ Workflow failed with error: {str(e)}")
            import traceback
            traceback.print_exc()
            return False


def main():
    """Main entry point for the workflow."""
    workflow = ProductAnalysisWorkflow()
    workflow.run(limit=20)


if __name__ == "__main__":
    main()
