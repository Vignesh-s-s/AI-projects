"""
AI Agent module using LangChain for product analysis and report generation.
"""
import os
from typing import List, Dict, Any
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import HumanMessage
from dotenv import load_dotenv

load_dotenv()


class ProductAnalyzer:
    """AI Agent for analyzing product data and generating reports."""
    
    def __init__(self):
        """Initialize the AI agent with OpenAI model."""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        model = os.getenv('OPENAI_MODEL', 'gpt-4-turbo-preview')
        self.llm = ChatOpenAI(
            model=model,
            temperature=0.3,
            api_key=api_key
        )
        
        print(f"✅ Initialized ProductAnalyzer with model: {model}")
    
    def format_products_for_prompt(self, products: List[Dict[str, Any]]) -> str:
        """
        Format product data into a readable string for the AI prompt.
        
        Args:
            products: List of cleaned product dictionaries
            
        Returns:
            Formatted string representation of products
        """
        formatted = []
        for idx, item in enumerate(products, 1):
            product_text = f"""{idx}. {item['name']}
- Category: {item['category']}
- Department: {item['department']}
- Brand: {item['brand']}
- SKU: {item['sku']}
- Cost: ${item['cost']:.2f}
- Retail Price: ${item['retail_price']:.2f}
- Profit Margin: ${item['profit_margin']:.2f}"""
            formatted.append(product_text)
        
        return '\n\n'.join(formatted)
    
    def analyze_products(self, products: List[Dict[str, Any]]) -> str:
        """
        Analyze product data and generate a comprehensive report.
        
        Args:
            products: List of cleaned product dictionaries
            
        Returns:
            Analysis report as string
        """
        products_text = self.format_products_for_prompt(products)
        
        prompt = f"""You are a meticulous product data analyst. Please analyze this exact product catalog data and create a structured, data-driven report with deeper insights.

Here is the detailed product dataset:

{products_text}

---

### Please use this **exact structure** for your response:

1. **Executive Summary**
   - Provide 2–3 high-level findings about pricing, margins, or trends.
   - Mention any interesting overall pattern in the dataset.

2. **Key Metrics**
   - Total number of products
   - Average profit margin (calculate it)
   - Highest and lowest profit margin

3. **Top Brands**
   - List top 3 brands by number of products
   - Provide counts for each

4. **Retail Pricing by Category**
   - Category with highest average retail price
   - Category with lowest average retail price

5. **Profit Margins by Department**
   - Department with highest average profit margin
   - Department with lowest average profit margin

6. **Outlier Products**
   - Identify 3 products with **very high** profit margins
   - Identify 3 products with **very low** or negative margins

Use **bullet points or tables** where appropriate.
"""
        
        try:
            print("🤖 Analyzing products with AI agent...")
            response = self.llm.invoke([HumanMessage(content=prompt)])
            analysis = response.content
            print("✅ Analysis complete")
            return analysis
            
        except Exception as e:
            print(f"❌ Error during analysis: {str(e)}")
            raise


class HTMLFormatter:
    """Format analysis reports into HTML email format."""
    
    def __init__(self):
        """Initialize the HTML formatter with OpenAI model."""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        model = os.getenv('OPENAI_MODEL', 'gpt-4-turbo-preview')
        self.llm = ChatOpenAI(
            model=model,
            temperature=0.3,
            api_key=api_key
        )
        
        print(f"✅ Initialized HTMLFormatter with model: {model}")
    
    def format_to_html(self, analysis_text: str) -> str:
        """
        Convert plain text analysis report to HTML email format.
        
        Args:
            analysis_text: The plain text analysis report
            
        Returns:
            HTML formatted email content
        """
        prompt = f"""You are an AI report formatter. Convert the following plain-text report into a professionally formatted HTML email.

Requirements:
- Start with: "Hey Everyone<br><br>Good morning! Hope you had an amazing weekend.<br>Sharing the weekly report for the last whole week."
- Use <h2> or <h3> for section headers.
- Use <strong> for key labels and values.
- Use <p> for paragraphs and <ul>/<ol> for lists where appropriate.
- Use tables (<table>, <tr>, <th>, <td>) for structured data like brand counts or metrics.
- Highlight important metrics using <blockquote> or <div> with subtle styling.
- At the end, include this signature:

  <br><br>Thanks,<br>Regards,<br><strong>Vignesh</strong><br>Engineering Manager<br>SAP Labs

- End with this note, in bold:

  <br><br><strong>Note:</strong> This report is generated for demo purposes via an automated workflow using Python, LangChain, and LangGraph.

Do not include ```html or triple backticks anywhere. The output should be a valid HTML snippet that can be used in an email.

Here is the content to format:
{analysis_text}
"""
        
        try:
            print("📧 Formatting report to HTML...")
            response = self.llm.invoke([HumanMessage(content=prompt)])
            html_content = response.content
            print("✅ HTML formatting complete")
            return html_content
            
        except Exception as e:
            print(f"❌ Error during HTML formatting: {str(e)}")
            raise


if __name__ == "__main__":
    # Test with sample data
    sample_products = [
        {
            'id': '1',
            'name': 'Test Product',
            'brand': 'Test Brand',
            'category': 'Test Category',
            'department': 'Test Dept',
            'sku': 'TEST-001',
            'cost': 20.0,
            'retail_price': 35.0,
            'profit_margin': 15.0,
            'distribution_center_id': '1'
        }
    ]
    
    analyzer = ProductAnalyzer()
    analysis = analyzer.analyze_products(sample_products)
    print("\n" + "="*50)
    print("ANALYSIS:")
    print("="*50)
    print(analysis)
    
    formatter = HTMLFormatter()
    html = formatter.format_to_html(analysis)
    print("\n" + "="*50)
    print("HTML:")
    print("="*50)
    print(html[:500] + "...")
