# Product Analysis Workflow

An automated product analysis workflow that fetches product data from Airtable, analyzes it using AI (LangChain/OpenAI), and sends formatted HTML reports via Gmail. This is a Python conversion of an n8n workflow.

## 🌟 Features

- **Airtable Integration**: Fetches product data from your Airtable base
- **AI-Powered Analysis**: Uses LangChain and OpenAI to analyze product metrics, pricing, and trends
- **HTML Report Generation**: Formats analysis into professional HTML emails
- **Gmail Integration**: Sends reports automatically via Gmail API
- **Scheduled Execution**: Runs on a configurable schedule (default: monthly on the 5th at 7 AM)
- **Modular Design**: Easy to customize and extend

## 📋 Prerequisites

- Python 3.8 or higher
- Airtable account with API access
- OpenAI API key
- Google Cloud Project with Gmail API enabled
- Gmail account for sending emails

## 🚀 Setup Instructions

### 1. Clone or Download the Repository

```bash
cd /path/to/your/project
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
.\venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file and update it with your credentials:

```bash
cp env.example .env
```

Edit `.env` file with your actual credentials:

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-your-actual-openai-key
OPENAI_MODEL=gpt-4-turbo-preview

# Airtable Configuration
AIRTABLE_API_KEY=your-airtable-api-key
AIRTABLE_BASE_ID=apppMMR8J7JpDGH1p
AIRTABLE_TABLE_NAME=products

# Gmail Configuration
GMAIL_CREDENTIALS_FILE=credentials.json
GMAIL_TOKEN_FILE=token.json
RECIPIENT_EMAIL=your-email@gmail.com

# Scheduler Configuration
SCHEDULE_ENABLED=true
SCHEDULE_CRON=0 7 5 * *
```

### 5. Set Up Airtable

1. Go to [Airtable](https://airtable.com/)
2. Create or access your base
3. Generate an API key from [Account Settings](https://airtable.com/account)
4. Get your Base ID from the base URL (e.g., `apppMMR8J7JpDGH1p`)
5. Ensure your table has these fields:
   - `name` (text)
   - `brand` (text)
   - `category` (text)
   - `department` (text)
   - `sku` (text)
   - `cost` (number)
   - `retail_price` (number)
   - `distribution_center_id` (text)

### 6. Set Up Gmail API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Gmail API:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Gmail API"
   - Click "Enable"
4. Create OAuth 2.0 credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Choose "Desktop app" as application type
   - Download the credentials JSON file
   - Save it as `credentials.json` in your project directory

### 7. Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Navigate to API Keys section
3. Create a new API key
4. Copy the key and add it to your `.env` file

## 🧪 Testing the Setup

### Test Individual Components

#### 1. Test Airtable Connection

```bash
python airtable_client.py
```

Expected output: Fetches and displays sample product records.

#### 2. Test AI Analysis

```bash
python ai_agent.py
```

Expected output: Analyzes sample data and generates a report.

#### 3. Test Gmail Integration

```bash
python gmail_client.py
```

Expected output: 
- Opens browser for OAuth authentication (first time only)
- Sends a test email

#### 4. Test Complete Workflow

```bash
python workflow.py
```

Expected output: Runs the complete pipeline and sends the report email.

## 🏃‍♂️ Running the Workflow

### Run Once (Manual Execution)

```bash
python workflow.py
```

### Run with Scheduler

To run the workflow on a schedule:

```bash
python scheduler.py
```

The scheduler will run based on your `SCHEDULE_CRON` setting in `.env`.

### Cron Schedule Format

The cron format is: `minute hour day month day_of_week`

Examples:
- `0 7 5 * *` - Run at 7:00 AM on the 5th of every month (default)
- `0 9 * * 1` - Run at 9:00 AM every Monday
- `30 14 1 * *` - Run at 2:30 PM on the 1st of every month
- `0 8 * * *` - Run at 8:00 AM every day

### Disable Scheduler (Run Once)

Set in `.env`:
```env
SCHEDULE_ENABLED=false
```

Then run:
```bash
python scheduler.py
```

## 📁 Project Structure

```
.
├── airtable_client.py    # Airtable integration
├── ai_agent.py            # LangChain AI analysis
├── gmail_client.py        # Gmail API integration
├── workflow.py            # Main workflow orchestrator
├── scheduler.py           # Scheduled execution
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create from env.example)
├── env.example           # Environment template
├── .gitignore            # Git ignore file
├── README.md             # This file
├── credentials.json      # Gmail OAuth credentials (download from Google)
└── token.json            # Gmail token (auto-generated)
```

## 🔧 Customization

### Modify Analysis Prompt

Edit the prompt in `ai_agent.py` in the `ProductAnalyzer.analyze_products()` method.

### Change Report Format

Modify the HTML formatting prompt in `ai_agent.py` in the `HTMLFormatter.format_to_html()` method.

### Adjust Product Limit

Change the `limit` parameter when calling the workflow:

```python
workflow.run(limit=50)  # Fetch 50 products instead of 20
```

### Change Email Subject

Edit the subject in `workflow.py`:

```python
self.gmail_client.send_email(
    subject="Weekly Product Analysis Report",  # Change this
    html_content=html_report
)
```

## 🐛 Troubleshooting

### Airtable Connection Issues

- Verify your API key and Base ID
- Check that the table name matches exactly
- Ensure all required fields exist in your table

### Gmail Authentication Issues

- Make sure Gmail API is enabled in Google Cloud Console
- Check that `credentials.json` is in the project directory
- Delete `token.json` and re-authenticate if having issues

### OpenAI API Errors

- Verify your API key is correct
- Check your OpenAI account has credits
- Ensure you have access to the model specified (e.g., gpt-4-turbo-preview)

### Import Errors

Make sure you've:
1. Activated the virtual environment
2. Installed all requirements: `pip install -r requirements.txt`

## 📊 Sample Output

The workflow will:
1. ✅ Fetch products from Airtable
2. ✅ Process and clean the data
3. ✅ Analyze with AI (Executive Summary, Key Metrics, Top Brands, etc.)
4. ✅ Format as professional HTML email
5. ✅ Send via Gmail

## 🔒 Security Notes

- Never commit `.env`, `credentials.json`, or `token.json` to version control
- Keep your API keys secure
- Rotate keys periodically
- Use environment-specific credentials for production

## 📝 License

This project is provided as-is for demonstration purposes.

## 🤝 Contributing

Feel free to fork, modify, and use this workflow for your own projects!

## 📧 Support

If you encounter issues, check:
1. All environment variables are set correctly
2. API credentials are valid
3. Required APIs are enabled
4. Dependencies are installed

---

**Note**: This workflow is a Python conversion of an n8n workflow, demonstrating how to build automated data pipelines using LangChain, OpenAI, and various APIs.
