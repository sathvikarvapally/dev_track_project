# DevTrack

DevTrack is a simple Django backend API for tracking engineering issues.

It allows reporters to create issues, assign priorities, track issue status, and retrieve issue information through API endpoints.

---

## Features

- Create reporters
- Get all reporters
- Get a reporter by ID
- Create issues
- Get all issues
- Get an issue by ID
- Filter issues by status
- Validate reporter and issue data
- Return proper HTTP status codes such as:
  - 200 OK
  - 201 Created
  - 400 Bad Request
  - 404 Not Found
  - 405 Method Not Allowed

---

## Project Structure

```text
devtrack/
├── manage.py
├── reporters.json
├── issues.json
├── requirements.txt
├── README.md
├── screenshots/
│   ├── reporter_get_200.png
|   |--issue_get_200.png
│   ├── reporter_post_201.png
│   ├── issue_post_201.png
│   ├── issue_bad_request_400.png
│   └── issue_not_found_404.png
├── devtrack/
│   ├── settings.py
│   └── urls.py
└── issues/
    ├── models.py
    ├── views.py
    └── urls.py

How to Run the Project
1. Create a virtual environment
python -m venv venv
2. Activate the virtual environment

Windows:

venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Run the Django development server
python manage.py runserver

The API will be available at:

http://127.0.0.1:8000/
API Endpoints
Reporter Endpoints
Method	Endpoint	Description
POST	/api/reporters/	Create a new reporter
GET	/api/reporters/	Get all reporters
GET	/api/reporters/?id=1	Get one reporter by ID
Issue Endpoints
Method	Endpoint	Description
POST	/api/issues/	Create a new issue
GET	/api/issues/	Get all issues
GET	/api/issues/?id=1	Get one issue by ID
GET	/api/issues/?status=open	Filter issues by status
OOP Design

The project uses an abstract base class called BaseEntity.

Both Reporter and Issue inherit from BaseEntity.

The Issue class is further extended using inheritance:

BaseEntity
├── Reporter
└── Issue
    ├── CriticalIssue
    └── LowPriorityIssue

CriticalIssue and LowPriorityIssue override the describe() method to provide different messages based on issue priority.

Example:

CriticalIssue:
[URGENT] Login button not working on mobile — needs immediate attention
Data Storage

This project uses JSON files instead of a database.

reporters.json
issues.json

When a new reporter or issue is created, the data is validated and then stored in the corresponding JSON file.

Design Decision

One design decision I made was to keep the entity logic separate from the API request logic.

The OOP classes such as:

Reporter
Issue
CriticalIssue
LowPriorityIssue

are stored in:

issues/models.py

The HTTP request and response logic is stored in:

issues/views.py

This separation keeps validation and entity behavior independent from Django request-handling logic and makes the project easier to understand and maintain.

API Testing with Postman
Reporter API — GET Success

The following request retrieves all reporters successfully.

GET /api/reporters/

Expected status:

200 OK

Reporter API — POST Success

The following request creates a new reporter.

POST /api/reporters/

Expected status:

201 Created

Issue API — POST Success

The following request creates a new issue successfully.

POST /api/issues/

Expected status:

201 Created

For a critical issue, the API also returns a custom message from the CriticalIssue subclass.

Issue API — Validation Failure

This request demonstrates validation when an invalid issue is submitted.

Example:

{
  "id": 2,
  "title": "",
  "description": "Testing title validation",
  "status": "open",
  "priority": "high",
  "reporter_id": 1
}

Expected status:

400 Bad Request

Expected response:

{
  "error": "Title cannot be empty"
}

Issue API — Not Found

This request searches for an issue ID that does not exist.

GET /api/issues/?id=999

Expected status:

404 Not Found

Expected response:

{
  "error": "Issue not found"
}

HTTP Status Codes Tested
Status Code	Meaning	Example
200	Request successful	Get reporters/issues
201	Resource created successfully	Create reporter/issue
400	Validation failure	Empty issue title
404	Resource not found	Issue ID 999
405	HTTP method not supported	Unsupported request method
Technologies Used
Python
Django
JSON
Postman
Git
GitHub