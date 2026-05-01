
import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas import IssueCreate, IssueUpdate, IssueOut, IssueStatus
from app.storage import load_data, save_data

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])


@router.get("/", response_model=list[IssueOut], status_code=status.HTTP_200_OK)
async def get_issues():
    """Retrieve a list of all issues."""
    issues = load_data()
    return issues


@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
async def create_issue(payload: IssueCreate):
    """Create a new issue."""
    issues = load_data()
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority,
        "status": IssueStatus.open
    }
    issues.append(new_issue)
    save_data(issues)
    return new_issue


@router.get("/{issue_id}", response_model=IssueOut, status_code=status.HTTP_200_OK)
async def get_issue(issue_id: str):
    """Retrieve a specific issue by its ID."""
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")
# enumerte --- Provides both index (i) and the issue dictionary
# {**issue, ...}: Spread operator unpacks all existing issue fields
# **payload.model_dump(exclude_unset=True):
# model_dump(): Converts the Pydantic IssueUpdate object to a dictionary
# exclude_unset=True: Only includes fields that were explicitly provided in the request (ignores fields with default values)


@router.put("/{issue_id}", response_model=IssueOut, status_code=status.HTTP_200_OK)
async def update_issue(issue_id: str, payload: IssueUpdate):
    """Update a specific issue by its ID."""
    issues = load_data()
    for i, issue in enumerate(issues):
        if issue["id"] == issue_id:
            issues[i] = {**issue, **payload.model_dump(exclude_unset=True)}
            save_data(issues)
            return issues[i]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_issue(issue_id: str):
    """Delete a specific issue by its ID."""
    issues = load_data()
    for i, issue in enumerate(issues):
        if issue["id"] == issue_id:
            del issues[i]
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")
