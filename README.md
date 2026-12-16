# Job Application Tracker

A web-based application built with Python and Flask to help users manage and track their job applications in one place.

## Features

- Add new job applications
- View all saved applications
- Edit application details
- Delete applications
- Update application status
- Search by company name or job title
- Filter applications by status
- View dashboard counts for total applications, interviews, offers, and rejections
- Store application data using SQLite
- Record the application source (e.g., Internshala, Shine, LinkedIn, or referrals)

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
job_application_tracker/
│
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── application.html
│   ├── add_application.html
│   └── edit_application.html
│
└── static/
    └── css/
        └── style.css
```

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/r-tarunn/job-application-tracker.git
   ```

2. Navigate into the project directory:

   ```bash
   cd job_application_tracker
   ```

3. Create a virtual environment:

   ```bash
   python3 -m venv venv
   ```

4. Activate the virtual environment:

   ```bash
   source venv/bin/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   python app.py
   ```

7. Open the local URL shown in your terminal in a web browser.

## Database

The application uses SQLite to store job application details, including company name, job title, location, application status, applied date, and application source. The database is initialized automatically when the application starts.

## Purpose

This project was developed to practise Python programming, Flask web development, database operations, and building a practical web application.

## Screenshots

### Home Page
![Home Page](static/images/home.png)

### Job Applications Dashboard
![Dashboard](static/images/dashboard.png)

### Add Application
![Add Application](static/images/add-application.png)

### Edit Application
![Edit Application](static/images/edit-application.png)