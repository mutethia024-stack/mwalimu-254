from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, timedelta
from . import models, seed
from .models import engine, Lesson, User, UserType, ChildProfile, Goal, Task, QuizResult, LearningActivity, GoalStatus, TaskType, ActivityType
from .vector_store import get_store
from .auth import verify_password, get_password_hash, create_access_token, get_current_user, get_db, require_parent, require_student
import requests
import os

app = FastAPI(title="AI Tutor Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============== PYDANTIC SCHEMAS ==============

class UserCreate(BaseModel):
    email: str
    password: str
    name: str = ""
    user_type: UserType = UserType.STUDENT
    grade: Optional[str] = None  # Required for students


class LoginRequest(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    email: str
    name: str
    user_type: UserType
    grade: Optional[str]
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str


class ChildProfileCreate(BaseModel):
    name: str
    grade: str  # Primary 1-8, Form 1-4
    avatar_url: Optional[str] = None


class ChildProfileResponse(BaseModel):
    id: int
    parent_id: int
    name: str
    grade: str
    avatar_url: Optional[str]
    created_at: datetime


class GoalCreate(BaseModel):
    title: str
    description: str
    target_date: Optional[datetime] = None


class GoalUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    target_date: Optional[datetime] = None
    progress_percent: Optional[int] = None
    status: Optional[GoalStatus] = None


class GoalResponse(BaseModel):
    id: int
    child_id: int
    title: str
    description: str
    target_date: Optional[datetime]
    progress_percent: int
    status: GoalStatus
    created_at: datetime
    updated_at: Optional[datetime]


class TaskCreate(BaseModel):
    title: str
    description: str = ""
    task_type: TaskType = TaskType.CUSTOM
    related_lesson_id: Optional[int] = None
    due_date: Optional[datetime] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    task_type: Optional[TaskType] = None
    related_lesson_id: Optional[int] = None
    due_date: Optional[datetime] = None
    completed: Optional[bool] = None


class TaskResponse(BaseModel):
    id: int
    goal_id: int
    title: str
    description: str
    task_type: TaskType
    related_lesson_id: Optional[int]
    due_date: Optional[datetime]
    completed: bool
    completed_at: Optional[datetime]
    created_at: datetime


class QuizSubmit(BaseModel):
    lesson_id: int
    score: int
    total_questions: int
    time_taken_seconds: int = 0


class LearningActivityCreate(BaseModel):
    lesson_id: int
    activity_type: ActivityType = ActivityType.VIEW
    duration_minutes: int = 0


class PerformanceResponse(BaseModel):
    total_quizzes: int
    average_score: float
    total_study_time: int  # minutes
    lessons_completed: int


# ============== STARTUP ==============

@app.on_event("startup")
def on_startup():
    models.create_db_and_tables()


# ============== HEALTH & SEED ==============

@app.get("/")
def root():
    """Root endpoint - API info"""
    return {
        "name": "AI Tutor Backend API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "docs": "/docs",
            "lessons": "/lessons",
            "grades": "/grades",
            "auth_register": "/auth/register",
            "auth_login": "/auth/login"
        }
    }

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/seed")
def seed_data():
    seed.seed_sample_data()
    return {"status": "seeded"}


# ============== AUTHENTICATION ==============

@app.post("/auth/register", response_model=UserResponse)
def register(user_data: UserCreate, session: Session = Depends(get_db)):
    # Check if user exists
    existing = session.exec(select(User).where(User.email == user_data.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Validate student grade
    if user_data.user_type == UserType.STUDENT and not user_data.grade:
        raise HTTPException(status_code=400, detail="Grade is required for students")
    
    # Create new user
    user = User(
        email=user_data.email,
        password_hash=get_password_hash(user_data.password),
        name=user_data.name,
        user_type=user_data.user_type,
        grade=user_data.grade
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@app.post("/auth/login", response_model=Token)
def login(user_data: LoginRequest, session: Session = Depends(get_db)):
    user = session.exec(select(User).where(User.email == user_data.email)).first()
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/auth/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


# ============== LESSONS ==============

@app.get("/lessons")
def list_lessons(grade: Optional[str] = None, subject: Optional[str] = None):
    with Session(engine) as session:
        query = select(Lesson)
        if grade:
            query = query.where(Lesson.grade == grade)
        if subject:
            query = query.where(Lesson.subject == subject)
        lessons = session.exec(query).all()
        return [l.dict() for l in lessons]


@app.get("/lessons/{lesson_id}")
def get_lesson(lesson_id: int):
    with Session(engine) as session:
        lesson = session.get(Lesson, lesson_id)
        if not lesson:
            raise HTTPException(status_code=404, detail="Lesson not found")
        return lesson


@app.get("/grades")
def list_grades():
    """List all available grades in the curriculum"""
    return {
        "primary": [f"Primary {i}" for i in range(1, 9)],
        "secondary": [f"Form {i}" for i in range(1, 5)]
    }


# ============== DASHBOARD ==============

@app.get("/dashboard")
def get_dashboard(current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    """Get user-type-specific dashboard data"""
    if current_user.user_type == UserType.PARENT:
        children = session.exec(select(ChildProfile).where(ChildProfile.parent_id == current_user.id)).all()
        children_summary = []
        for child in children:
            goals = session.exec(select(Goal).where(Goal.child_id == child.id)).all()
            quiz_results = session.exec(select(QuizResult).where(QuizResult.child_id == child.id)).all()
            avg_score = sum(q.score / q.total_questions * 100 for q in quiz_results) / len(quiz_results) if quiz_results else 0
            children_summary.append({
                "id": child.id, "name": child.name, "grade": child.grade,
                "total_goals": len(goals),
                "completed_goals": len([g for g in goals if g.status == GoalStatus.COMPLETED]),
                "average_score": round(avg_score, 1)
            })
        return {"user_type": "parent", "children": children_summary, "total_children": len(children)}
    else:
        lessons = session.exec(select(Lesson).where(Lesson.grade == current_user.grade)).all() if current_user.grade else []
        return {"user_type": "student", "name": current_user.name, "grade": current_user.grade, "lessons_count": len(lessons), "lessons": [{"id": l.id, "title": l.title, "subject": l.subject} for l in lessons[:5]]}


# ============== CHILD PROFILES ==============

@app.get("/children", response_model=List[ChildProfileResponse])
def list_children(current_user: User = Depends(require_parent), session: Session = Depends(get_db)):
    children = session.exec(select(ChildProfile).where(ChildProfile.parent_id == current_user.id)).all()
    return children


@app.post("/children", response_model=ChildProfileResponse)
def create_child(child_data: ChildProfileCreate, current_user: User = Depends(require_parent), session: Session = Depends(get_db)):
    child = ChildProfile(parent_id=current_user.id, name=child_data.name, grade=child_data.grade, avatar_url=child_data.avatar_url)
    session.add(child)
    session.commit()
    session.refresh(child)
    return child


@app.get("/children/{child_id}", response_model=ChildProfileResponse)
def get_child(child_id: int, current_user: User = Depends(require_parent), session: Session = Depends(get_db)):
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child profile not found")
    return child


@app.put("/children/{child_id}", response_model=ChildProfileResponse)
def update_child(child_id: int, child_data: ChildProfileCreate, current_user: User = Depends(require_parent), session: Session = Depends(get_db)):
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child profile not found")
    child.name = child_data.name
    child.grade = child_data.grade
    child.avatar_url = child_data.avatar_url
    session.commit()
    session.refresh(child)
    return child


@app.delete("/children/{child_id}")
def delete_child(child_id: int, current_user: User = Depends(require_parent), session: Session = Depends(get_db)):
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child profile not found")
    session.delete(child)
    session.commit()
    return {"status": "deleted"}


# ============== GOALS ==============

@app.get("/children/{child_id}/goals", response_model=List[GoalResponse])
def list_goals(child_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    # Verify child belongs to user
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child not found")
    
    goals = session.exec(select(Goal).where(Goal.child_id == child_id)).all()
    return goals


@app.post("/children/{child_id}/goals", response_model=GoalResponse)
def create_goal(child_id: int, goal_data: GoalCreate, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    # Verify child belongs to user
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child not found")
    
    goal = Goal(
        child_id=child_id,
        title=goal_data.title,
        description=goal_data.description,
        target_date=goal_data.target_date
    )
    session.add(goal)
    session.commit()
    session.refresh(goal)
    return goal


@app.put("/goals/{goal_id}", response_model=GoalResponse)
def update_goal(goal_id: int, goal_data: GoalUpdate, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    goal = session.get(Goal, goal_id)
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    # Verify ownership through child
    child = session.get(ChildProfile, goal.child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    if goal_data.title is not None:
        goal.title = goal_data.title
    if goal_data.description is not None:
        goal.description = goal_data.description
    if goal_data.target_date is not None:
        goal.target_date = goal_data.target_date
    if goal_data.progress_percent is not None:
        goal.progress_percent = goal_data.progress_percent
    if goal_data.status is not None:
        goal.status = goal_data.status
    
    goal.updated_at = datetime.utcnow()
    session.commit()
    session.refresh(goal)
    return goal


@app.delete("/goals/{goal_id}")
def delete_goal(goal_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    goal = session.get(Goal, goal_id)
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    child = session.get(ChildProfile, goal.child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    session.delete(goal)
    session.commit()
    return {"status": "deleted"}


# ============== TASKS ==============

@app.get("/goals/{goal_id}/tasks", response_model=List[TaskResponse])
def list_tasks(goal_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    goal = session.get(Goal, goal_id)
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    child = session.get(ChildProfile, goal.child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    tasks = session.exec(select(Task).where(Task.goal_id == goal_id)).all()
    return tasks


@app.post("/goals/{goal_id}/tasks", response_model=TaskResponse)
def create_task(goal_id: int, task_data: TaskCreate, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    goal = session.get(Goal, goal_id)
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    child = session.get(ChildProfile, goal.child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    task = Task(
        goal_id=goal_id,
        title=task_data.title,
        description=task_data.description,
        task_type=task_data.task_type,
        related_lesson_id=task_data.related_lesson_id,
        due_date=task_data.due_date
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskUpdate, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    goal = session.get(Goal, task.goal_id)
    child = session.get(ChildProfile, goal.child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task_data.title is not None:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description
    if task_data.task_type is not None:
        task.task_type = task_data.task_type
    if task_data.related_lesson_id is not None:
        task.related_lesson_id = task_data.related_lesson_id
    if task_data.due_date is not None:
        task.due_date = task_data.due_date
    if task_data.completed is not None:
        task.completed = task_data.completed
        if task_data.completed:
            task.completed_at = datetime.utcnow()
    
    session.commit()
    session.refresh(task)
    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    goal = session.get(Goal, task.goal_id)
    child = session.get(ChildProfile, goal.child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Task not found")
    
    session.delete(task)
    session.commit()
    return {"status": "deleted"}


# ============== PERFORMANCE ==============

@app.post("/quiz/submit")
def submit_quiz(quiz_data: QuizSubmit, child_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child not found")
    
    result = QuizResult(
        child_id=child_id,
        lesson_id=quiz_data.lesson_id,
        score=quiz_data.score,
        total_questions=quiz_data.total_questions,
        time_taken_seconds=quiz_data.time_taken_seconds
    )
    session.add(result)
    session.commit()
    return {"status": "saved"}


@app.post("/activities")
def log_activity(activity_data: LearningActivityCreate, child_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child not found")
    
    activity = LearningActivity(
        child_id=child_id,
        lesson_id=activity_data.lesson_id,
        activity_type=activity_data.activity_type,
        duration_minutes=activity_data.duration_minutes
    )
    session.add(activity)
    session.commit()
    return {"status": "logged"}


@app.get("/children/{child_id}/performance", response_model=PerformanceResponse)
def get_performance(child_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Get quiz results
    quiz_results = session.exec(select(QuizResult).where(QuizResult.child_id == child_id)).all()
    total_quizzes = len(quiz_results)
    average_score = sum(q.score / q.total_questions * 100 for q in quiz_results) / total_quizzes if total_quizzes > 0 else 0
    
    # Get learning activities
    activities = session.exec(select(LearningActivity).where(LearningActivity.child_id == child_id)).all()
    total_study_time = sum(a.duration_minutes for a in activities)
    lessons_completed = len(set(a.lesson_id for a in activities if a.activity_type == ActivityType.STUDY))
    
    return PerformanceResponse(
        total_quizzes=total_quizzes,
        average_score=average_score,
        total_study_time=total_study_time,
        lessons_completed=lessons_completed
    )


@app.get("/children/{child_id}/activities")
def get_activities(child_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_db)):
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child not found")
    
    activities = session.exec(
        select(LearningActivity).where(LearningActivity.child_id == child_id).order_by(LearningActivity.completed_at.desc())
    ).all()
    return [
        {
            "id": a.id,
            "lesson_id": a.lesson_id,
            "activity_type": a.activity_type,
            "duration_minutes": a.duration_minutes,
            "completed_at": a.completed_at
        }
        for a in activities
    ]


# ============== PLANS (AI & CUSTOM) ==============

@app.post("/plans/generate")
def generate_plan(
    child_id: int,
    topics: List[str],
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db)):
    """Generate a study plan using AI based on curriculum"""
    child = session.get(ChildProfile, child_id)
    if not child or child.parent_id != current_user.id:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Get lessons relevant to the child's grade and topics
    grade = child.grade
    store = get_store()
    
    # Search for relevant content
    all_docs = []
    for topic in topics:
        docs = store.retrieve(topic, top_k=5)
        for meta, dist in docs:
            if meta.get('grade') == grade:
                all_docs.append((meta, dist))
    
    # Create a goal for the plan
    goal = Goal(
        child_id=child_id,
        title=f"Study Plan: {', '.join(topics)}",
        description=f"AI-generated study plan for {grade} on topics: {', '.join(topics)}",
        target_date=datetime.utcnow() + timedelta(days=30)
    )
    session.add(goal)
    session.commit()
    session.refresh(goal)
    
    # Create tasks from the relevant lessons
    for meta, dist in all_docs[:10]:  # Limit to 10 tasks
        # Find the lesson ID
        lesson = session.exec(select(Lesson).where(Lesson.title == meta.get('title'))).first()
        if lesson:
            task = Task(
                goal_id=goal.id,
                title=f"Study: {meta.get('title')}",
                description=f"Learn about {meta.get('subject')}",
                task_type=TaskType.STUDY_LESSON,
                related_lesson_id=lesson.id,
                due_date=datetime.utcnow() + timedelta(days=7)
            )
            session.add(task)
    
    session.commit()
    return {"goal_id": goal.id, "message": "Plan generated successfully"}


# ============== CHAT (EXISTING) ==============

@app.post("/chat")
def chat(payload: dict):
    question = payload.get("question", "")
    child_id = payload.get("child_id")
    
    if not question:
        return {"answer": "Please provide a question."}
    
    # Get child's grade for context if provided
    grade_context = ""
    if child_id:
        with Session(engine) as session:
            child = session.get(ChildProfile, child_id)
            if child:
                grade_context = f"The student is in {child.grade}. "

    # retrieve relevant passages via vector store
    store = get_store()
    docs = store.retrieve(question, top_k=3)
    context_parts = []
    for meta, dist in docs:
        context_parts.append(f"Title: {meta.get('title')}\nSubject: {meta.get('subject')}\nGrade: {meta.get('grade')}\nContent: {meta.get('content')}")

    context = "\n---\n".join(context_parts) if context_parts else ""

    prompt = f"{grade_context}Use the following curriculum passages to answer the question. If the answer is not in the passages, say you don't know and suggest related lessons.\n\nContext:\n{context}\n\nQuestion:\n{question}\n"

    # Try Ollama first (local LLM)
    ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    ollama_model = os.getenv("OLLAMA_MODEL", "tinyllama")
    
    try:
        response = requests.post(
            f"{ollama_host}/api/generate",
            json={
                "model": ollama_model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2,
                    "num_predict": 512
                }
            },
            timeout=60
        )
        if response.status_code == 200:
            result = response.json()
            answer = result.get("response", "")
            return {"answer": answer, "retrieved": [m for m, _ in docs]}
        else:
            return {"answer": f"Ollama error: {response.status_code}", "retrieved": [m for m, _ in docs]}
    except Exception as e:
        if context:
            assembled = f"(Local fallback) Based on these passages:\n\n{context}\n\nSuggested answer: Try this approach: ..."
        else:
            assembled = "(Local fallback) I don't have relevant curriculum passages. Try seeding data first."
        return {"answer": assembled, "retrieved": [m for m, _ in docs], "error": str(e)}
