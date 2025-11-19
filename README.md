Messaging System using Flask, Celery, RabbitMQ, Nginx, and Gunicorn
This project demonstrates an asynchronous messaging system built using Flask, Celery, RabbitMQ,
Nginx, and Gunicorn.
It allows sending emails asynchronously and logging the current server time.
The system is available locally and publicly using ngrok.
--------------------------------------------------------------------
Project Overview
This system has the following features:
1. Send email asynchronously using Celery and RabbitMQ.
2. Log the current server time.
3. API endpoints accessible locally and publicly.
4. Flask application served using Gunicorn.
5. Nginx reverse proxy to route incoming HTTP requests.
6. Public access using ngrok for testing.
--------------------------------------------------------------------
API Endpoints
Send Email (Asynchronous)
/action?sendmail=
Log Current Time
/action?talktome
Application Status
/
--------------------------------------------------------------------
Project Structure
messaging-system/
app.py Flask application
celery_app.py Celery configuration
tasks.py Celery tasks
requirements.txt Dependencies
app.log Log file
venv/ Virtual environment
.env Environment variables
--------------------------------------------------------------------
Installation
1. Clone repository:
git clone https://github.com//messaging-system.git
2. Create virtual environment:
python3 -m venv venv
source venv/bin/activate
3. Install dependencies:
pip install -r requirements.txt
--------------------------------------------------------------------
Running the System
1. Start Celery worker:
celery -A celery_app.celery worker --loglevel=info
2. Start Gunicorn:
gunicorn -w 3 -b 127.0.0.1:5000 app:app
3. Restart Nginx:
sudo systemctl restart nginx
4. Start ngrok:
ngrok http 80
--------------------------------------------------------------------
Testing
Local:
curl "http://localhost/action?talktome"
curl "http://localhost/action?sendmail=test@example.com"
Public:
curl "https:///action?talktome"
curl "https:///action?sendmail=test@example.com"
--------------------------------------------------------------------
Environment Variables (.env)
CELERY_BROKER_URL=amqp://guest:guest@localhost:5672//
CELERY_RESULT_BACKEND=rpc://
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
FROM_EMAIL=your_email@gmail.com
--------------------------------------------------------------------
Conclusion
This project demonstrates how to build and deploy an asynchronous messaging system using Flask,
Celery, RabbitMQ, Nginx, Gunicorn, and ngrok.
It highlights background task processing, reverse proxying, and production-style deployment.
