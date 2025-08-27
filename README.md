# Financial Document Analyzer

A sophisticated AI-powered financial document analysis system built with CrewAI, FastAPI, and LangChain. This application provides comprehensive financial analysis, investment recommendations, and risk assessment through multiple specialized AI agents.

## 🐛 Bugs Found and Fixes Applied

### 1. **Missing Dependencies**
**Bug**: The `requirements.txt` was missing critical dependencies needed for the application to run.
**Fix**: Added missing dependencies:
- `langchain-openai>=0.1.0` - Required for OpenAI integration
- `langchain-community>=0.0.20` - Required for document loaders and tools
- `pypdfium2>=0.20.0` - Enhanced PDF processing
- `duckduckgo-search>=4.1.0` - Required for search functionality

### 2. **PDF Processing Errors**
**Bug**: The PDF reader tool didn't handle file existence checks and had poor error handling.
**Fix**: 
- Added file existence validation before processing
- Improved error messages for better debugging
- Added content validation to ensure PDF contains readable text

### 3. **Database Initialization Issues**
**Bug**: Database tables weren't being created properly, causing runtime errors.
**Fix**: 
- Added proper database initialization in `database.py`
- Ensured data directory creation before database operations
- Added error handling for database operations

### 4. **Queue Worker Failures**
**Bug**: Queue worker initialization could fail silently, causing async operations to break.
**Fix**: 
- Added try-catch blocks around queue worker initialization
- Made queue worker failures non-blocking for the main application
- Added proper error handling for queue operations

### 5. **File Upload Validation**
**Bug**: No validation for file types, allowing non-PDF files to be uploaded.
**Fix**: 
- Added file type validation to ensure only PDF files are accepted
- Added proper error messages for invalid file types

### 6. **Error Handling Improvements**
**Bug**: Many functions lacked proper error handling, causing crashes.
**Fix**: 
- Added comprehensive try-catch blocks throughout the application
- Implemented graceful degradation for non-critical failures
- Added proper HTTP status codes for different error types

### 7. **Async Function Issues**
**Bug**: Some tools were defined as async but used synchronously.
**Fix**: 
- Converted async tools to static methods for proper usage
- Fixed function signatures to match expected usage patterns

## Features

- **Multi-Agent Analysis**: Four specialized AI agents working together
  - **Document Verifier**: Validates financial documents
  - **Financial Analyst**: Performs comprehensive financial analysis
  - **Investment Advisor**: Provides strategic investment recommendations
  - **Risk Assessor**: Conducts detailed risk analysis

- **PDF Document Processing**: Extracts and analyzes financial data from PDF documents
- **Real-time Market Research**: Integrates current market data and trends
- **RESTful API**: Easy-to-use FastAPI endpoints
- **Professional Analysis**: Industry-standard financial analysis frameworks
- **Database Integration**: SQLite database for storing analysis results and user data
- **Queue Worker System**: Asynchronous processing with 3 concurrent workers
- **Analysis History**: Track and retrieve previous analyses

## Prerequisites

- Python 3.10 or higher
- OpenAI API key
- Virtual environment (recommended)

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd financial-document-analyzer-debug
   ```

2. **Create and activate virtual environment**:
   ```bash
   python -m venv env
   # On Windows:
   .\env\Scripts\Activate.ps1
   # On macOS/Linux:
   source env/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   - Copy `env_example.txt` to `.env`
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_openai_api_key_here
     ```

## Usage

### Running the Application

1. **Start the server**:
   ```bash
   python main.py
   ```

2. **Access the API**:
   - API will be available at `http://localhost:8000`
   - Interactive docs at `http://localhost:8000/docs`

## API Documentation

### Health Check
```
GET /
```
Returns API status and version information.

**Response**:
```json
{
  "message": "Financial Document Analyzer API is running",
  "version": "2.0.0",
  "features": ["Database Integration", "Queue Worker System", "Analysis History", "User Management"]
}
```

### Analyze Financial Document (Synchronous)
```
POST /analyze
```
Upload a PDF financial document for immediate analysis.

**Parameters**:
- `file`: PDF file (required)
- `query`: Analysis query (optional, default: "Analyze this financial document for investment insights")
- `user_id`: User identifier (optional)

**Response**:
```json
{
  "status": "success",
  "session_id": "uuid",
  "file_id": "uuid",
  "query": "your query",
  "analysis": "comprehensive analysis results",
  "file_processed": "filename.pdf",
  "processing_time": 45.23,
  "database_id": 123
}
```

### Analyze Financial Document (Asynchronous)
```
POST /analyze/async
```
Submit a PDF financial document for asynchronous analysis using the queue worker.

**Parameters**:
- `file`: PDF file (required)
- `query`: Analysis query (optional)
- `user_id`: User identifier (optional)

**Response**:
```json
{
  "status": "submitted",
  "task_id": "uuid",
  "file_id": "uuid",
  "query": "your query",
  "file_processed": "filename.pdf",
  "message": "Analysis task submitted to queue. Use /queue/status/{task_id} to check progress."
}
```

### Get Queue Task Status
```
GET /queue/status/{task_id}
```
Check the status of an asynchronous analysis task.

**Response**:
```json
{
  "task_id": "uuid",
  "status": "completed",
  "created_at": "2024-01-01T12:00:00",
  "started_at": "2024-01-01T12:00:05",
  "completed_at": "2024-01-01T12:00:45",
  "processing_time": 40.0,
  "result": "analysis results"
}
```

### Get Queue Statistics
```
GET /queue/stats
```
Get current queue statistics.

**Response**:
```json
{
  "queue_size": 2,
  "active_tasks": 1,
  "completed_tasks": 15,
  "max_workers": 3,
  "running": true
}
```

### Get Analysis Result
```
GET /analysis/{file_id}
```
Retrieve a specific analysis result by file ID.

**Response**:
```json
{
  "id": 123,
  "file_name": "financial_report.pdf",
  "file_id": "uuid",
  "query": "Analyze for investment insights",
  "analysis_result": "comprehensive analysis...",
  "status": "completed",
  "processing_time": 45.23,
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:45"
}
```

### Get Analysis History
```
GET /analysis/history?limit=10
```
Get recent analysis history.

**Response**:
```json
{
  "total": 10,
  "results": [
    {
      "id": 123,
      "file_name": "financial_report.pdf",
      "file_id": "uuid",
      "query": "Analyze for investment insights",
      "status": "completed",
      "processing_time": 45.23,
      "created_at": "2024-01-01T12:00:00"
    }
  ]
}
```

### Create User
```
POST /users
```
Create a new user account.

**Parameters**:
- `user_id`: Unique user identifier (required)
- `email`: User email (optional)
- `name`: User name (optional)

**Response**:
```json
{
  "status": "success",
  "user": {
    "id": 1,
    "user_id": "user123",
    "email": "user@example.com",
    "name": "John Doe",
    "is_active": true,
    "created_at": "2024-01-01T12:00:00"
  }
}
```

### Get User
```
GET /users/{user_id}
```
Retrieve user information by user ID.

### System Status
```
GET /system/status
```
Get overall system status including database and queue information.

### Database Status
```
GET /database/status
```
Check database connectivity and statistics.

## Architecture

### Agents

1. **Document Verifier**
   - Validates uploaded documents
   - Ensures financial data presence
   - Checks document quality

2. **Financial Analyst**
   - Analyzes financial metrics and ratios
   - Performs market position assessment
   - Identifies investment opportunities

3. **Investment Advisor**
   - Provides strategic investment recommendations
   - Analyzes risk-reward profiles
   - Suggests portfolio allocations

4. **Risk Assessor**
   - Conducts comprehensive risk analysis
   - Identifies market, credit, and operational risks
   - Provides risk mitigation strategies

### Tools

- **PDF Reader**: Extracts text from financial documents
- **Search Tool**: Provides real-time market research
- **Financial Analysis Tools**: Custom tools for financial calculations

### Database Schema

- **AnalysisResult**: Stores analysis results and metadata
- **User**: Stores user information
- **AnalysisSession**: Tracks analysis sessions

## Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `DEBUG`: Enable debug mode (optional)
- `LOG_LEVEL`: Logging level (optional)

### Model Configuration

The application uses GPT-3.5-turbo by default. You can modify the model in `agents.py`:

```python
llm = ChatOpenAI(
    model="gpt-3.5-turbo",  # Change model here
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)
```

## Project Structure

```
financial-document-analyzer-debug/
├── main.py              # FastAPI application
├── agents.py            # AI agent definitions
├── task.py              # Task definitions
├── tools.py             # Custom tools
├── database.py          # Database models and operations
├── queue_worker.py      # Asynchronous task processing
├── requirements.txt     # Dependencies
├── README.md           # This file
├── env_example.txt     # Environment variables template
└── data/               # Uploaded files and database directory
```

## Error Handling

The application includes comprehensive error handling:
- Invalid file formats
- Missing API keys
- Network connectivity issues
- Document processing errors
- Database connection failures
- Queue worker failures

## Security Considerations

- Files are automatically cleaned up after processing
- API keys are stored securely in environment variables
- Input validation for all endpoints
- Error messages don't expose sensitive information
- File type validation prevents malicious uploads

## Testing

To test the application:

1. **Health Check**:
   ```bash
   curl http://localhost:8000/
   ```

2. **Upload a PDF**:
   ```bash
   curl -X POST "http://localhost:8000/analyze" \
        -H "accept: application/json" \
        -H "Content-Type: multipart/form-data" \
        -F "file=@your_financial_document.pdf" \
        -F "query=Analyze this document for investment opportunities"
   ```

3. **Check System Status**:
   ```bash
   curl http://localhost:8000/system/status
   ```

## Troubleshooting

### Common Issues

1. **"Module not found" errors**: Ensure all dependencies are installed with `pip install -r requirements.txt`
2. **"OpenAI API key not found"**: Check your `.env` file and ensure `OPENAI_API_KEY` is set
3. **"Database error"**: Ensure the `data` directory exists and is writable
4. **"Queue worker not available"**: Check if the application started properly and queue workers initialized

### Debug Mode

Enable debug mode by setting the environment variable:
```bash
export DEBUG=true
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
1. Check the documentation
2. Review existing issues
3. Create a new issue with detailed information

## Changelog

### Version 2.0.0
- Added database integration (SQLite)
- Implemented queue worker system for async processing
- Added user management features
- Enhanced error handling and validation
- Fixed multiple bugs and dependency issues
- Added comprehensive API documentation

### Version 1.0.0
- Initial release
- Multi-agent financial analysis
- PDF document processing
- RESTful API implementation
