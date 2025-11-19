**Task--Messaging System using Flask, Celery, RabbitMQ, Nginx, and Gunicorn**

This project explains an asynchronous messaging system built using Flask, Celery, RabbitMQ, Gunicorn, and Nginx.
It provides two operations: sending an email asynchronously and logging the current server time.
The system can be accessed locally and publicly using ngrok.

**PROJECT FEATURES**

Send email asynchronously using Celery and RabbitMQ

Log the current server time

Application served using Gunicorn

Reverse proxy handled by Nginx

Public accessibility using ngrok

SMTP configuration using environment variables

**SCREENSHOTS**

1.Celery Worker Running(Terminal 1)
<img width="1366" height="768" alt="Screenshot (47)" src="https://github.com/user-attachments/assets/bd0741ca-9303-4ef9-822a-5063c6e2c86f" />
2.Gunicorn Server Running (Terminal 2)
<img width="1366" height="768" alt="Screenshot (50)" src="https://github.com/user-attachments/assets/56f5ef42-9106-4316-b1e2-4c830dfb17d3" />
3.Nginx Status (Terminal 3)
<img width="1366" height="768" alt="Screenshot (53)" src="https://github.com/user-attachments/assets/a8200acf-52f4-48d6-8dbf-73eddcc868c2" />
4.ngrok Public URL Window
<img width="1366" height="768" alt="Screenshot (48)" src="https://github.com/user-attachments/assets/b78170b4-79b6-45f3-a08c-458d974096f6" />
5.Public API Output using ngrok
<img width="1366" height="768" alt="Screenshot (49)" src="https://github.com/user-attachments/assets/3904bdc9-2d8f-4cb8-9577-18aa31c4375c" />
6.Mail sent successfully

![WhatsApp Image 2025-11-19 at 5 49 13 PM](https://github.com/user-attachments/assets/dd79b157-516d-49bd-b1af-e2430862672f)

**API ENDPOINTS**

Send email asynchronously:
/action?sendmail=<email_address>

Log current time:
/action?talktome

Application status:
/

**PROJECT STRUCTURE**

messaging-system
app.py Flask application
celery_app.py Celery configuration
tasks.py Celery tasks
requirements.txt Dependencies
app.log Log file
venv Virtual environment
.env Environment variables

**INSTALLATION**

Clone repository
git clone https://github.com/
<username>/messaging-system.git
cd messaging-system

Create virtual environment
python3 -m venv venv
source venv/bin/activate

Install dependencies
pip install -r requirements.txt

**RUNNING THE SYSTEM**

Make sure RabbitMQ is running

Start Celery worker in Terminal 1
celery -A celery_app.celery worker --loglevel=info

Start the application using Gunicorn in Terminal 2
gunicorn -w 3 -b 127.0.0.1:5000 app:app

Restart Nginx in Terminal 3
sudo systemctl restart nginx

Start ngrok in Terminal 3
ngrok http 80

This will generate a public URL such as
https://example.ngrok-free.dev

**TESTING**

Local testing
curl "http://localhost/action?talktome
"
curl "http://localhost/action?sendmail=test@example.com
"

Public testing
curl "https://<your-ngrok-url>/action?talktome"
curl "https://<your-ngrok-url>/action?sendmail=test@example.com
"
**ENVIRONMENT VARIABLES (.env FILE)**

CELERY_BROKER_URL=amqp://guest:guest@localhost:5672//
CELERY_RESULT_BACKEND=rpc://

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com

SMTP_PASSWORD=your_app_password
FROM_EMAIL=your_email@gmail.com

**CONCLUSION**

This system demonstrates asynchronous task processing with Celery and RabbitMQ.
It also shows production-style deployment using Flask, Gunicorn, Nginx, and ngrok.
It is suitable for learning, testing, and demonstration of background task execution.


