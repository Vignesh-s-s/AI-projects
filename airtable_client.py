"""
Airtable integration module for fetching product data.
"""
import os
from typing import List, Dict, Any
from pyairtable import Api
from dotenv import load_dotenv

load_dotenv()


class AirtableClient:
    """Client for interacting with Airtable API."""
    
    def __init__(self):
        """Initialize Airtable client with credentials from environment."""
        self.api_key = os.getenv('AIRTABLE_API_KEY')
        self.base_id = os.getenv('AIRTABLE_BASE_ID')
        self.table_name = os.getenv('AIRTABLE_TABLE_NAME', 'products')
        
        if not self.api_key:
            raise ValueError("AIRTABLE_API_KEY not found in environment variables")
        if not self.base_id:
            raise ValueError("AIRTABLE_BASE_ID not found in environment variables")
        
        self.api = Api(self.api_key)
        self.table = self.api.table(self.base_id, self.table_name)
    
    def fetch_products(self, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Fetch products from Airtable.
        
        Args:
            limit: Maximum number of records to fetch (default: 20)
            
        Returns:
            List of product records
        """
        try:
            # Fetch records from Airtable
            records = self.table.all(max_records=limit)
            
            print(f"✅ Successfully fetched {len(records)} records from Airtable")
            return records
            
        except Exception as e:
            print(f"❌ Error fetching records from Airtable: {str(e)}")
            raise


def process_airtable_records(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Process raw Airtable records into clean product data.
    Equivalent to the JavaScript code in the n8n workflow.
    
    Args:
        records: Raw records from Airtable
        
    Returns:
        List of cleaned product dictionaries
    """
    cleaned_data = []
    
    for record in records:
        fields = record.get('fields', {})
        
        # Extract and clean data
        cost = float(fields.get('cost', 0))
        retail_price = float(fields.get('retail_price', 0))
        
        cleaned_record = {
            'id': record.get('id'),
            'cost': cost,
            'category': fields.get('category', ''),
            'name': fields.get('name', ''),
            'brand': fields.get('brand', ''),
            'retail_price': retail_price,
            'profit_margin': retail_price - cost,
            'department': fields.get('department', ''),
            'sku': fields.get('sku', ''),
            'distribution_center_id': fields.get('distribution_center_id', '')
        }
        
        cleaned_data.append(cleaned_record)
    
    print(f"✅ Processed {len(cleaned_data)} product records")
    return cleaned_data


if __name__ == "__main__":
    # Test the Airtable client
    client = AirtableClient()
    records = client.fetch_products(limit=5)
    cleaned = process_airtable_records(records)
    
    print("\nSample cleaned record:")
    if cleaned:
        import json
        print(json.dumps(cleaned[0], indent=2))
