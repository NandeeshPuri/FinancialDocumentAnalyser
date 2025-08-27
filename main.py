from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Depends
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import os
import uuid
import asyncio
import time
from typing import List, Optional

from crewai import Crew, Process
from agents import get_financial_analyst, get_verifier, get_investment_advisor, get_risk_assessor
from task import get_analyze_financial_document, get_verification, get_investment_analysis, get_risk_assessment
from database import DatabaseManager, AnalysisResult, User, AnalysisSession
from queue_worker import initialize_queue_worker, shutdown_queue_worker, queue_worker

# Ensure data directory exists
os.makedirs("data", exist_ok=True)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events"""
    # Startup
    try:
        initialize_queue_worker(run_crew)
        print("Queue worker initialized with 3 concurrent workers")
    except Exception as e:
        print(f"Warning: Could not initialize queue worker: {e}")
    yield
    # Shutdown
    try:
        shutdown_queue_worker()
        print("Queue worker shutdown complete")
    except Exception as e:
        print(f"Warning: Error during queue worker shutdown: {e}")

app = FastAPI(title="Financial Document Analyzer", version="2.0.0", lifespan=lifespan)

def run_crew(query: str, file_path: str="data/sample.pdf"):
    """To run the whole crew with multiple specialized agents"""
    try:
        financial_crew = Crew(
            agents=[get_verifier(), get_financial_analyst(), get_investment_advisor(), get_risk_assessor()],
            tasks=[get_verification(), get_analyze_financial_document(), get_investment_analysis(), get_risk_assessment()],
            process=Process.sequential,
            verbose=True,
        )
        
        result = financial_crew.kickoff({'query': query, 'file_path': file_path})
        return result
    except Exception as e:
        return f"Error in crew analysis: {str(e)}"

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Financial Document Analyzer API is running",
        "version": "2.0.0",
        "features": ["Database Integration", "Queue Worker System", "Analysis History", "User Management"]
    }

@app.post("/analyze")
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights"),
    user_id: Optional[str] = Form(default=None)
):
    """Analyze financial document and provide comprehensive investment recommendations"""
    
    file_id = str(uuid.uuid4())
    session_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    start_time = time.time()
    
    try:
        # Validate file type
        if not file.filename.lower().endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Validate query
        if not query or query.strip() == "":
            query = "Analyze this financial document for investment insights"
        
        # Create analysis session
        try:
            DatabaseManager.create_analysis_session(session_id, user_id)
        except Exception as e:
            print(f"Warning: Could not create analysis session: {e}")
        
        # Process the financial document with all analysts
        response = run_crew(query=query.strip(), file_path=file_path)
        
        # Calculate processing time
        processing_time = time.time() - start_time
        
        # Save analysis result to database
        try:
            analysis_result = DatabaseManager.save_analysis_result(
                file_name=file.filename,
                file_id=file_id,
                query=query.strip(),
                analysis_result=str(response),
                processing_time=processing_time
            )
            
            # Update session with result
            try:
                DatabaseManager.update_analysis_session(
                    session_id=session_id,
                    analysis_result_id=analysis_result.id,
                    completed=True
                )
            except Exception as e:
                print(f"Warning: Could not update analysis session: {e}")
                
        except Exception as e:
            print(f"Warning: Could not save analysis result to database: {e}")
            analysis_result = None
        
        return {
            "status": "success",
            "session_id": session_id,
            "file_id": file_id,
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename,
            "processing_time": round(processing_time, 2),
            "database_id": analysis_result.id if analysis_result else None
        }
        
    except HTTPException:
        raise
    except Exception as e:
        # Update session with error
        try:
            DatabaseManager.update_analysis_session(
                session_id=session_id,
                session_data=f"Error: {str(e)}"
            )
        except:
            pass  # Ignore session update errors
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")
    
    finally:
        # Clean up uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass  # Ignore cleanup errors

@app.post("/analyze/async")
async def analyze_financial_document_async(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights"),
    user_id: Optional[str] = Form(default=None)
):
    """Submit financial document for asynchronous analysis using queue worker"""
    
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    
    try:
        # Validate file type
        if not file.filename.lower().endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Validate query
        if not query or query.strip() == "":
            query = "Analyze this financial document for investment insights"
        
        # Submit task to queue
        try:
            task_id = queue_worker.submit_task(file_path, query.strip(), user_id)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Queue worker not available: {str(e)}")
        
        return {
            "status": "submitted",
            "task_id": task_id,
            "file_id": file_id,
            "query": query,
            "file_processed": file.filename,
            "message": "Analysis task submitted to queue. Use /queue/status/{task_id} to check progress."
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error submitting analysis task: {str(e)}")

@app.get("/queue/status/{task_id}")
async def get_queue_task_status(task_id: str):
    """Get the status of a queued analysis task"""
    try:
        status = queue_worker.get_task_status(task_id)
        if not status:
            raise HTTPException(status_code=404, detail="Task not found")
        
        return status
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting task status: {str(e)}")

@app.get("/queue/stats")
async def get_queue_stats():
    """Get queue statistics"""
    try:
        return queue_worker.get_queue_stats()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting queue stats: {str(e)}")

@app.get("/queue/recent")
async def get_recent_queue_tasks(limit: int = 10):
    """Get recent queue tasks"""
    try:
        return {
            "tasks": queue_worker.get_recent_tasks(limit)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting recent tasks: {str(e)}")

@app.get("/analysis/{file_id}")
async def get_analysis_result(file_id: str):
    """Get analysis result by file ID"""
    try:
        result = DatabaseManager.get_analysis_result(file_id)
        if not result:
            raise HTTPException(status_code=404, detail="Analysis result not found")
        
        return {
            "id": result.id,
            "file_name": result.file_name,
            "file_id": result.file_id,
            "query": result.query,
            "analysis_result": result.analysis_result,
            "status": result.status,
            "processing_time": result.processing_time,
            "created_at": result.created_at,
            "updated_at": result.updated_at
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving analysis result: {str(e)}")

@app.get("/analysis/history")
async def get_analysis_history(limit: int = 10):
    """Get recent analysis history"""
    try:
        results = DatabaseManager.get_all_analysis_results(limit)
        
        return {
            "total": len(results),
            "results": [
                {
                    "id": result.id,
                    "file_name": result.file_name,
                    "file_id": result.file_id,
                    "query": result.query,
                    "status": result.status,
                    "processing_time": result.processing_time,
                    "created_at": result.created_at
                }
                for result in results
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving analysis history: {str(e)}")

@app.post("/users")
async def create_user(
    user_id: str = Form(...),
    email: Optional[str] = Form(default=None),
    name: Optional[str] = Form(default=None)
):
    """Create a new user"""
    try:
        user = DatabaseManager.create_user(user_id, email, name)
        return {
            "status": "success",
            "user": {
                "id": user.id,
                "user_id": user.user_id,
                "email": user.email,
                "name": user.name,
                "is_active": user.is_active,
                "created_at": user.created_at
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error creating user: {str(e)}")

@app.get("/users/{user_id}")
async def get_user(user_id: str):
    """Get user by user ID"""
    try:
        user = DatabaseManager.get_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        return {
            "id": user.id,
            "user_id": user.user_id,
            "email": user.email,
            "name": user.name,
            "is_active": user.is_active,
            "created_at": user.created_at,
            "last_login": user.last_login
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving user: {str(e)}")

@app.get("/database/status")
async def database_status():
    """Check database status and statistics"""
    try:
        # Get some basic stats
        recent_results = DatabaseManager.get_all_analysis_results(5)
        
        return {
            "status": "connected",
            "database": "SQLite",
            "location": "data/financial_analyzer.db",
            "statistics": {
                "recent_analyses": len(recent_results),
                "latest_analysis": recent_results[0].created_at if recent_results else None
            }
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }

@app.get("/system/status")
async def system_status():
    """Get overall system status including database and queue"""
    try:
        db_status = await database_status()
        queue_stats = queue_worker.get_queue_stats()
        
        return {
            "system": "Financial Document Analyzer v2.0.0",
            "database": db_status,
            "queue": queue_stats,
            "features": [
                "Database Integration (SQLite)",
                "Queue Worker System (3 concurrent workers)",
                "Analysis History",
                "User Management",
                "Async Processing"
            ]
        }
    except Exception as e:
        return {
            "system": "Financial Document Analyzer v2.0.0",
            "status": "error",
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)