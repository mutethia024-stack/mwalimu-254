from typing import Optional
from sqlmodel import SQLModel, Field, create_engine
from datetime import datetime
from enum import Enum

DATABASE_URL = "sqlite:///./ai_tutor.db"
engine = create_engine(DATABASE_URL, echo=False)


class Lesson(SQLModel, table=True):
    __tablename__ = "lessons"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    grade: str = ""
    subject: str = ""
    title: str = ""
    language: str = "English"
    content: str = ""


# ============== USER TYPE ENUM ==============

class UserType(str, Enum):
    STUDENT = "student"
    PARENT = "parent"


# ============== AUTH MODELS ==============

class User(SQLModel, table=True):
    __tablename__ = "users"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    password_hash: str = ""
    name: str = ""
    user_type: UserType = Field(default=UserType.STUDENT)
    grade: Optional[str] = None  # For students only
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ============== CHILD PROFILE MODELS ==============

class ChildProfile(SQLModel, table=True):
    __tablename__ = "child_profiles"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    parent_id: int = Field(foreign_key="users.id")
    name: str = ""
    # Grade: Primary 1-8, Form 1-4 (Kenya curriculum)
    grade: str = ""
    avatar_url: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ============== GOAL MODELS ==============

class GoalStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class Goal(SQLModel, table=True):
    __tablename__ = "goals"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    child_id: int = Field(foreign_key="child_profiles.id")
    title: str = ""
    description: str = ""
    target_date: Optional[datetime] = None
    progress_percent: int = Field(default=0)  # 0-100
    status: GoalStatus = Field(default=GoalStatus.ACTIVE)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None


# ============== TASK MODELS ==============

class TaskType(str, Enum):
    STUDY_LESSON = "study_lesson"
    QUIZ = "quiz"
    ASSIGNMENT = "assignment"
    CUSTOM = "custom"


class Task(SQLModel, table=True):
    __tablename__ = "tasks"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    goal_id: int = Field(foreign_key="goals.id")
    title: str = ""
    description: str = ""
    task_type: TaskType = Field(default=TaskType.CUSTOM)
    related_lesson_id: Optional[int] = Field(default=None, foreign_key="lessons.id")
    due_date: Optional[datetime] = None
    completed: bool = Field(default=False)
    completed_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ============== PERFORMANCE MODELS ==============

class QuizResult(SQLModel, table=True):
    __tablename__ = "quiz_results"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    child_id: int = Field(foreign_key="child_profiles.id")
    lesson_id: int = Field(foreign_key="lessons.id")
    score: int = 0
    total_questions: int = 0
    time_taken_seconds: int = 0
    completed_at: datetime = Field(default_factory=datetime.utcnow)


class ActivityType(str, Enum):
    VIEW = "view"
    STUDY = "study"
    QUIZ = "quiz"


class LearningActivity(SQLModel, table=True):
    __tablename__ = "learning_activities"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    child_id: int = Field(foreign_key="child_profiles.id")
    lesson_id: int = Field(foreign_key="lessons.id")
    activity_type: ActivityType = Field(default=ActivityType.VIEW)
    duration_minutes: int = 0
    completed_at: datetime = Field(default_factory=datetime.utcnow)


# ============== DATABASE SETUP ==============

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
