from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection, init_db
from datetime import date

app = Flask(__name__)

init_db()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/application", methods = ["GET"])
def application():
    search = request.args.get("search", "")
    status = request.args.get("status", "")
    
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
    
        cursor.execute(
            """
            SELECT * FROM application
            WHERE (company LIKE ? OR job_title LIKE ?)
            AND (? = '' OR status = ?)
            """, (f"%{search}%", f"%{search}%", status, status)
            )
    
        rows = cursor.fetchall()
    
        cursor.execute("SELECT COUNT(*) FROM application")
    
        total_applications = cursor.fetchone()[0]
    
        cursor.execute("""
            SELECT COUNT(*) FROM application
            WHERE status = ?
            """, ("Interview",))

        total_interviews = cursor.fetchone()[0]
    
        cursor.execute("""
            SELECT COUNT(*) FROM application
            WHERE status = ?
            """, ("Offer",))

        total_offers = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*) FROM application
            WHERE status = ?
            """, ("Rejected",))

        total_rejections = cursor.fetchone()[0]

    finally:    
    
        conn.close()
    
    return render_template(
        "application.html",
        application=rows, 
        search=search,
        status=status,
        total_applications=total_applications,
        total_interviews=total_interviews,
        total_offers = total_offers,
        total_rejections = total_rejections,
    )

@app.route("/application/<int:application_id>/status", methods=["POST"])
def update_status(application_id):
    new_status = request.form.get("status")

    allowed_statuses = [
        "Applied",
        "Shortlisted",
        "Assessment",
        "Interview",
        "Offer",
        "Rejected",
        "Withdrawn"
    ]

    if new_status not in allowed_statuses:
        return redirect(url_for("application"))

    conn = get_db_connection()
    try:
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE application SET status = ? WHERE id = ?",
            (new_status, application_id)
        )
        
        if cursor.rowcount == 0:
            return "Application not found.", 404

        conn.commit()
    finally:
        conn.close()

    return redirect(url_for("application"))

@app.route("/add", methods=["GET"])
def show_add_application():
    return render_template("add_application.html", today=date.today().isoformat())

@app.route("/add_application", methods=["POST"])
def add_application():
    company = request.form.get("company", "").strip()
    job_title = request.form.get("job_title", "").strip()
    location =  request.form.get("location", "").strip()
    applied_date =  request.form.get("applied_date", "").strip()
    status =  request.form.get("status", "").strip()
    application_source = request.form.get("application_source", "").strip()
    
    allowed_statuses = [
        "Applied",
        "Shortlisted",
        "Assessment",
        "Interview",
        "Offer",
        "Rejected",
        "Withdrawn"
    ]
    
    if not all([company, job_title, location, applied_date, status]):
        return "All fields are required.", 400
    
    if applied_date > date.today().isoformat():
        return "Application date cannot be in the future.", 400
    
    if (len(company) >100 or len(job_title) > 100 or len(location) > 100 or len(application_source) > 100):
        return "Company, Job Title, and Location must not exceed 100 characters.", 400
    
    if status not in allowed_statuses:
        return "Invalid application status.", 400
    
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
    
        cursor.execute("""
                       INSERT INTO application
                       (company, job_title, location, status, applied_date, application_source)
                       VALUES(?, ?, ?, ?, ?, ?)
                       """, 
                      (company, job_title, location, status, applied_date, application_source)
                       )
        conn.commit()
    finally:
        conn.close()
    
    return redirect(url_for("application"))

@app.route("/application/<int:application_id>/delete", methods=["POST"])
def delete_application(application_id):
    conn = get_db_connection()
    try:
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM application WHERE id = ?",
            (application_id,)
        )
        
        if cursor.rowcount == 0:
            return "Application not found.", 404

        conn.commit()
    finally:
        conn.close()

    return redirect(url_for("application"))

@app.route("/application/<int:application_id>/edit", methods=["GET"])
def edit_application(application_id):
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
    
        cursor.execute("""
            SELECT * FROM application WHERE id = ?
            """,
            (application_id,)
            )
    
        application = cursor.fetchone()
    finally:
        conn.close()
    
    if application is None:
        return "Application not found", 404 
    
    return render_template("edit_application.html", application=application, today=date.today().isoformat())

@app.route("/application/<int:application_id>/edit", methods=["POST"])
def update_application(application_id):
    company = request.form.get("company", "").strip()
    job_title = request.form.get("job_title", "").strip()
    location = request.form.get("location", "").strip()
    applied_date = request.form.get("applied_date", "").strip()
    status = request.form.get("status", "").strip()
    application_source = request.form.get("application_source", "").strip()
    
    allowed_statuses = [
        "Applied",
        "Shortlisted",
        "Assessment",
        "Interview",
        "Offer",
        "Rejected",
        "Withdrawn"
    ]
    
    if not all([company, job_title, location, applied_date, status]):
        return "All fields are required.", 400
    
    if applied_date > date.today().isoformat():
        return "Application date cannot be in the future.", 400
    
    if (len(company) > 100 or len(job_title) > 100 or len(location) > 100 or len(application_source) > 100):
        return "Company, Job Title, and Location must not exceed 100 characters.", 400
    
    if status not in allowed_statuses:
        return "Invalid application status.", 400
    
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
    
        cursor.execute("""
                UPDATE application
                SET company = ?, job_title = ?, location = ?, applied_date = ?, status = ?, application_source = ?
                WHERE id = ?
                """, (company, job_title, location, applied_date, status, application_source, application_id))
        
        if cursor.rowcount == 0:
            return "Application not found.", 404
    
        conn.commit()
    finally:
        conn.close()
    
    return redirect(url_for("application"))
 
if __name__ == "__main__":
    print(app.url_map)
    app.run(debug=True) 