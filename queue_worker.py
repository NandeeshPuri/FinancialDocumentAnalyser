import asyncio
import threading
import time
import uuid
from typing import Dict, Any, Optional, Callable
from queue import Queue
from datetime import datetime
import json

class AnalysisTask:
    """Represents an analysis task in the queue"""
    
    def __init__(self, task_id: str, file_path: str, query: str, user_id: Optional[str] = None):
        self.task_id = task_id
        self.file_path = file_path
        self.query = query
        self.user_id = user_id
        self.status = "pending"
        self.created_at = datetime.utcnow()
        self.started_at = None
        self.completed_at = None
        self.result = None
        self.error = None
        self.processing_time = None

class QueueWorker:
    """Simple queue worker for handling concurrent analysis requests"""
    
    def __init__(self, max_workers: int = 3):
        self.task_queue = Queue()
        self.active_tasks: Dict[str, AnalysisTask] = {}
        self.completed_tasks: Dict[str, AnalysisTask] = {}
        self.max_workers = max_workers
        self.workers = []
        self.running = False
        self.analysis_function: Optional[Callable] = None
        
    def set_analysis_function(self, func: Callable):
        """Set the function to be called for analysis"""
        self.analysis_function = func
    
    def start_workers(self):
        """Start the worker threads"""
        if self.running:
            return
        
        self.running = True
        for i in range(self.max_workers):
            worker = threading.Thread(target=self._worker_loop, args=(f"worker-{i}",))
            worker.daemon = True
            worker.start()
            self.workers.append(worker)
        
        print(f"Started {self.max_workers} queue workers")
    
    def stop_workers(self):
        """Stop the worker threads"""
        self.running = False
        for worker in self.workers:
            worker.join(timeout=1)
        self.workers.clear()
        print("Stopped all queue workers")
    
    def _worker_loop(self, worker_name: str):
        """Main worker loop"""
        while self.running:
            try:
                # Get task from queue with timeout
                task = self.task_queue.get(timeout=1)
                if task is None:
                    continue
                
                print(f"{worker_name}: Processing task {task.task_id}")
                self._process_task(task)
                
            except Exception as e:
                if self.running:  # Only log if we're supposed to be running
                    print(f"{worker_name}: Error in worker loop: {e}")
                continue
    
    def _process_task(self, task: AnalysisTask):
        """Process a single analysis task"""
        try:
            task.status = "processing"
            task.started_at = datetime.utcnow()
            self.active_tasks[task.task_id] = task
            
            # Call the analysis function
            if self.analysis_function:
                start_time = time.time()
                result = self.analysis_function(task.query, task.file_path)
                processing_time = time.time() - start_time
                
                task.result = result
                task.processing_time = processing_time
                task.status = "completed"
                task.completed_at = datetime.utcnow()
                
                print(f"Task {task.task_id} completed successfully in {processing_time:.2f}s")
            else:
                raise Exception("No analysis function set")
                
        except Exception as e:
            task.status = "failed"
            task.error = str(e)
            task.completed_at = datetime.utcnow()
            print(f"Task {task.task_id} failed: {e}")
        
        finally:
            # Move task from active to completed
            if task.task_id in self.active_tasks:
                del self.active_tasks[task.task_id]
            self.completed_tasks[task.task_id] = task
    
    def submit_task(self, file_path: str, query: str, user_id: Optional[str] = None) -> str:
        """Submit a new analysis task to the queue"""
        task_id = str(uuid.uuid4())
        task = AnalysisTask(task_id, file_path, query, user_id)
        
        self.task_queue.put(task)
        print(f"Submitted task {task_id} to queue")
        
        return task_id
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get the status of a task"""
        # Check active tasks
        if task_id in self.active_tasks:
            task = self.active_tasks[task_id]
            return {
                "task_id": task.task_id,
                "status": task.status,
                "created_at": task.created_at.isoformat(),
                "started_at": task.started_at.isoformat() if task.started_at else None,
                "completed_at": task.completed_at.isoformat() if task.completed_at else None,
                "processing_time": task.processing_time,
                "error": task.error
            }
        
        # Check completed tasks
        if task_id in self.completed_tasks:
            task = self.completed_tasks[task_id]
            return {
                "task_id": task.task_id,
                "status": task.status,
                "created_at": task.created_at.isoformat(),
                "started_at": task.started_at.isoformat() if task.started_at else None,
                "completed_at": task.completed_at.isoformat() if task.completed_at else None,
                "processing_time": task.processing_time,
                "result": task.result,
                "error": task.error
            }
        
        return None
    
    def get_queue_stats(self) -> Dict[str, Any]:
        """Get queue statistics"""
        return {
            "queue_size": self.task_queue.qsize(),
            "active_tasks": len(self.active_tasks),
            "completed_tasks": len(self.completed_tasks),
            "max_workers": self.max_workers,
            "running": self.running
        }
    
    def get_recent_tasks(self, limit: int = 10) -> list:
        """Get recent completed tasks"""
        sorted_tasks = sorted(
            self.completed_tasks.values(),
            key=lambda x: x.completed_at or x.created_at,
            reverse=True
        )
        
        return [
            {
                "task_id": task.task_id,
                "status": task.status,
                "created_at": task.created_at.isoformat(),
                "completed_at": task.completed_at.isoformat() if task.completed_at else None,
                "processing_time": task.processing_time,
                "error": task.error
            }
            for task in sorted_tasks[:limit]
        ]

# Global queue worker instance
queue_worker = QueueWorker(max_workers=3)

def initialize_queue_worker(analysis_function: Callable):
    """Initialize the queue worker with the analysis function"""
    queue_worker.set_analysis_function(analysis_function)
    queue_worker.start_workers()

def shutdown_queue_worker():
    """Shutdown the queue worker"""
    queue_worker.stop_workers()
