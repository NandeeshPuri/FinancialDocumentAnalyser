# Quick Start Guide

Get the Financial Document Analyzer up and running in minutes!

## Prerequisites

- Python 3.10 or higher
- OpenAI API key

## Quick Setup (Automated)

1. **Run the setup script**:
   ```bash
   python setup.py
   ```

2. **Add your OpenAI API key**:
   Edit the `.env` file and replace `your_openai_api_key_here` with your actual API key.

3. **Activate the virtual environment**:
   ```bash
   # Windows
   .\env\Scripts\Activate.ps1
   
   # macOS/Linux
   source env/bin/activate
   ```

4. **Start the application**:
   ```bash
   python main.py
   ```

5. **Test the application**:
   ```bash
   python test_app.py
   ```

6. **Access the API**:
   - API: http://localhost:8000
   - Interactive docs: http://localhost:8000/docs

## Manual Setup

If you prefer manual setup:

1. **Create virtual environment**:
   ```bash
   python -m venv env
   ```

2. **Activate virtual environment**:
   ```bash
   # Windows
   .\env\Scripts\Activate.ps1
   
   # macOS/Linux
   source env/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file**:
   ```bash
   cp env_example.txt .env
   # Edit .env and add your OpenAI API key
   ```

5. **Start the application**:
   ```bash
   python main.py
   ```

## First Analysis

1. **Upload a PDF financial document**:
   ```bash
   curl -X POST "http://localhost:8000/analyze" \
        -H "accept: application/json" \
        -H "Content-Type: multipart/form-data" \
        -F "file=@your_financial_document.pdf" \
        -F "query=Analyze this document for investment opportunities"
   ```

2. **Or use the web interface**:
   - Go to http://localhost:8000/docs
   - Click on the `/analyze` endpoint
   - Click "Try it out"
   - Upload your PDF file
   - Enter your analysis query
   - Click "Execute"

## API Endpoints

- `GET /` - Health check
- `POST /analyze` - Analyze PDF (synchronous)
- `POST /analyze/async` - Analyze PDF (asynchronous)
- `GET /queue/status/{task_id}` - Check async task status
- `GET /analysis/history` - View analysis history
- `POST /users` - Create user account

## Troubleshooting

### Common Issues

1. **"Module not found" errors**:
   - Ensure virtual environment is activated
   - Run `pip install -r requirements.txt`

2. **"OpenAI API key not found"**:
   - Check your `.env` file
   - Ensure `OPENAI_API_KEY` is set correctly

3. **"Database error"**:
   - Ensure the `data` directory exists
   - Check file permissions

4. **"Queue worker not available"**:
   - Restart the application
   - Check application logs

### Getting Help

- Check the full [README.md](README.md) for detailed documentation
- Review the [API documentation](http://localhost:8000/docs) when the server is running
- Run `python test_app.py` to verify all components are working

## Next Steps

- Explore the [full documentation](README.md)
- Try different analysis queries
- Test the asynchronous processing
- Check out the analysis history feature
- Create user accounts for tracking

Happy analyzing! 🚀
