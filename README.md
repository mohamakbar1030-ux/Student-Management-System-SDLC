# Student Management System
## Comparative Study of DevOps and Traditional SDLC Models

### 1. Project Overview

The Student Management System is a web-based application developed using Python and Streamlit. It allows users to manage student information efficiently through a simple and interactive interface.

This project demonstrates and compares two software development approaches:

- Traditional Software Development Life Cycle (SDLC)
- DevOps-based Software Development

The application provides a practical example of how automation, version control and continuous integration improve software development and maintenance.

### 2. Project Objectives

- Develop a functional Student Management System.
- Understand the Traditional SDLC model.
- Implement DevOps practices in software development.
- Compare manual and automated testing approaches.
- Demonstrate version control using Git and GitHub.
- Implement Continuous Integration using GitHub Actions.

### 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | User interface |
| SQLite | Database management |
| Git | Version control |
| GitHub | Source code hosting |
| Pytest | Automated testing |
| GitHub Actions | Continuous Integration |
| VS Code | Development environment |

### 4. System Features

1. Dashboard – Displays student statistics and records.
2. Add Student – Registers new student information.
3. View Students – Displays registered student details.
4. Update Student – Modifies existing student information.
5. Delete Student – Removes student records.

### 5. Traditional SDLC Model

The traditional development approach follows sequential phases:

1. Requirement Analysis
2. System Design
3. Implementation
4. Testing
5. Deployment
6. Maintenance

Each phase is completed before moving to the next phase. Testing is primarily performed after implementation.

### 6. DevOps Implementation

The DevOps approach integrates development and operations through automation and continuous feedback.

The following practices were implemented:

- Git for version control.
- GitHub for repository management.
- Pytest for automated testing.
- GitHub Actions for Continuous Integration.
- Automated test execution whenever changes are pushed to the main branch.

### 7. Continuous Integration Workflow

The project uses GitHub Actions to automatically execute tests.

Workflow:

1. Developer modifies the source code.
2. Changes are committed using Git.
3. Code is pushed to GitHub.
4. GitHub Actions automatically starts the CI workflow.
5. Python environment is configured.
6. Dependencies are installed.
7. Pytest executes automated test cases.
8. GitHub reports the workflow result.

### 8. Automated Testing

Five automated test cases were implemented:

| Test Case | Description |
|---|---|
| Add Student | Checks whether a student can be inserted |
| View Student | Checks whether student details can be retrieved |
| Update Student | Checks whether student details can be modified |
| Delete Student | Checks whether a student can be removed |
| Duplicate USN | Checks whether duplicate USNs are rejected |

All five test cases passed during local execution.

### 9. Traditional SDLC vs DevOps

| Parameter | Traditional SDLC | DevOps |
|---|---|---|
| Development | Sequential | Collaborative and iterative |
| Testing | Primarily manual | Automated testing |
| Integration | Often performed later | Continuous Integration |
| Deployment | More manual | Can be automated |
| Feedback | Usually later | Continuous |
| Collaboration | Phase-based teams | Development and operations collaboration |

### 10. Results

The Student Management System successfully demonstrates student record management.

The DevOps implementation demonstrates:

- Successful GitHub repository integration.
- Version control using Git.
- Five passing automated tests.
- Successful GitHub Actions CI workflow.
- Automated testing after code changes are pushed.

### 11. Conclusion

This project demonstrates the differences between Traditional SDLC and DevOps approaches using a practical Student Management System.

Traditional SDLC provides a structured development process, while DevOps improves collaboration, testing and integration through automation.

The implementation shows how tools such as Git, GitHub, Pytest and GitHub Actions can improve the software development workflow.

### 12. Future Enhancements

- Deploy the application online.
- Add authentication and user roles.
- Introduce automated deployment.
- Add student attendance and academic performance modules.
- Improve the user interface and reporting features.

### 13. Repository

GitHub Repository:

https://github.com/mohamakbar1030-ux/Student-Management-System-SDLC