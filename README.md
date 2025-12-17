YT Clone

Quick start

1. Backend

- cd backend
- npm install
- npm run seed
- npm start

2. Python recommender

- python3 -m venv venv
- source venv/bin/activate
- pip install -r services/python/requirements.txt
- python services/python/recommender.py

3. Java processor

- cd services/java
- chmod +x run_java.sh
- ./run_java.sh

4. Generate PDF of project

- pip install reportlab
- python scripts/generate_pdf.py

Notes

- The project serves the frontend on http://localhost:3000
- Replace sample videos with your own royalty-free videos before publishing if desired
