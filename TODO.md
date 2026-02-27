# TODO - User Types Implementation (Student/Parent)

## Backend Changes

### 1. Models (`backend/app/models.py`)
- [ ] Add UserType enum (STUDENT, PARENT)
- [ ] Add user_type field to User model
- [ ] Add grade field for students

### 2. Auth (`backend/app/auth.py`)
- [ ] Include user_type in JWT token payload
- [ ] Add helper function to get user type from token

### 3. Main API (`backend/app/main.py`)
- [ ] Update UserCreate schema with user_type
- [ ] Update UserResponse to include user_type and grade
- [ ] Add /dashboard endpoint for user-type-specific data
- [ ] Add student-specific endpoints

## Frontend Changes

### 4. Frontend (`frontend/index.html`)
- [ ] Add user type selection in registration
- [ ] Create Parent Dashboard UI
- [ ] Create Student Dashboard UI
- [ ] Show appropriate dashboard based on user type

## Testing
- [ ] Test student registration and login
- [ ] Test parent registration and login
- [ ] Test parent adds child
- [ ] Test student accesses lessons directly
- [ ] Test different dashboards display correctly
