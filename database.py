from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# Create database directory if it doesn't exist
os.makedirs("data", exist_ok=True)

# Database setup
DATABASE_URL = "sqlite:///data/financial_analyzer.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class AnalysisResult(Base):
    """Model for storing financial document analysis results"""
    __tablename__ = "analysis_results"
    
    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String(255), nullable=False)
    file_id = Column(String(255), nullable=False, unique=True)
    query = Column(Text, nullable=False)
    analysis_result = Column(Text, nullable=False)
    status = Column(String(50), default="completed")
    processing_time = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class User(Base):
    """Model for storing user information"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), unique=True, index=True)
    email = Column(String(255), nullable=True)
    name = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime, nullable=True)

class AnalysisSession(Base):
    """Model for storing analysis sessions"""
    __tablename__ = "analysis_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(255), unique=True, index=True)
    user_id = Column(String(255), nullable=True)
    analysis_result_id = Column(Integer, nullable=True)
    session_data = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

# Create tables
def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)

# Database dependency
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Database operations
class DatabaseManager:
    """Manager class for database operations"""
    
    @staticmethod
    def save_analysis_result(file_name: str, file_id: str, query: str, 
                           analysis_result: str, processing_time: float = None):
        """Save analysis result to database"""
        db = SessionLocal()
        try:
            result = AnalysisResult(
                file_name=file_name,
                file_id=file_id,
                query=query,
                analysis_result=analysis_result,
                processing_time=processing_time
            )
            db.add(result)
            db.commit()
            db.refresh(result)
            return result
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
    
    @staticmethod
    def get_analysis_result(file_id: str):
        """Get analysis result by file ID"""
        db = SessionLocal()
        try:
            return db.query(AnalysisResult).filter(AnalysisResult.file_id == file_id).first()
        finally:
            db.close()
    
    @staticmethod
    def get_all_analysis_results(limit: int = 100):
        """Get all analysis results with limit"""
        db = SessionLocal()
        try:
            return db.query(AnalysisResult).order_by(AnalysisResult.created_at.desc()).limit(limit).all()
        finally:
            db.close()
    
    @staticmethod
    def create_user(user_id: str, email: str = None, name: str = None):
        """Create a new user"""
        db = SessionLocal()
        try:
            user = User(user_id=user_id, email=email, name=name)
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
    
    @staticmethod
    def get_user(user_id: str):
        """Get user by user ID"""
        db = SessionLocal()
        try:
            return db.query(User).filter(User.user_id == user_id).first()
        finally:
            db.close()
    
    @staticmethod
    def create_analysis_session(session_id: str, user_id: str = None):
        """Create a new analysis session"""
        db = SessionLocal()
        try:
            session = AnalysisSession(session_id=session_id, user_id=user_id)
            db.add(session)
            db.commit()
            db.refresh(session)
            return session
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
    
    @staticmethod
    def update_analysis_session(session_id: str, analysis_result_id: int = None, 
                              session_data: str = None, completed: bool = False):
        """Update analysis session"""
        db = SessionLocal()
        try:
            session = db.query(AnalysisSession).filter(AnalysisSession.session_id == session_id).first()
            if session:
                if analysis_result_id:
                    session.analysis_result_id = analysis_result_id
                if session_data:
                    session.session_data = session_data
                if completed:
                    session.completed_at = datetime.utcnow()
                db.commit()
                db.refresh(session)
            return session
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()

# Initialize database
create_tables()
