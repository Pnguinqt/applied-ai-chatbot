# TechBuddy – AI-Powered Hardware Troubleshooting Assistant

TechBuddy is an AI-powered computer hardware troubleshooting assistant built with Python and Streamlit. It uses DeepSeek AI to help users understand hardware-related issues, diagnose potential problems, and receive practical troubleshooting guidance.

### Features
- **AI Hardware Assistant** – Answers computer hardware questions using natural language.
- **Image Analysis** – Upload hardware images for AI-assisted analysis.
- **Interactive Troubleshooting** – Provides step-by-step troubleshooting guidance.
- **PC Upgrade Compatibility** – Evaluates hardware specifications and provides upgrade recommendations.
- **Diagnostic Reports** – Generates downloadable PDF diagnostic reports.
- **Troubleshooting Logs** – Keeps a history of generated diagnostic reports.

### Technologies
- Python 3.12.3
- Streamlit
- DeepSeek API
- OpenAI Python SDK
- ReportLab

### Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/Pnguinqt/applied-ai-chatbot.git
cd applied-ai-chatbot
```

**2. Create a virtual environment**
```bash
python -m venv venv
```

**3. Activate the virtual environment (Windows)**
```cmd
venv\Scripts\activate
```

**4. Install dependencies**
```bash
python -m pip install -r requirements.txt
```

**5. Configure environment variables**

Create a `.env` file in the project root:

```env
DEEPSEEK_API_KEY=your_deepseek_api_key
DEEPSEEK_MODEL=deepseek-flash
```

Replace the placeholder with your actual DeepSeek API key.

**6. Run the application**
```bash
streamlit run app.py
```

The application will open in your browser, usually at `http://localhost:8501`.

### Notes
- A valid DeepSeek API key is required for AI functionality.
- Never commit your `.env` file or expose your API key.
