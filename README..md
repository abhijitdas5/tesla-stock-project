Tesla Live Stock Dashboard

A real-time Tesla stock dashboard built using Flask, JavaScript, and Chart.js.

---

 Features

- Live stock price (auto update every 10 seconds)
- Dynamic price change (green/red)
- Live updating graph
- Smooth UI with modern design
- Auto browser open on run

---

 Tech Stack

- Python (Flask)
- JavaScript (Fetch API)
- Chart.js
- yfinance (stock data)

---

 Project Structure

tesla-stock-project/

│── app.py
│── predict.py
│── requirements.txt
│── README.md

├── templates/
│   └── index.html

├── static/
│   ├── TSLA.css
│   └── graph.png

---

 Run the Project

1. Install dependencies

pip install -r requirements.txt

---

2. Run the app

py app.py

---

3. Open in browser

http://127.0.0.1:5000

---

 How It Works

- Flask fetches stock data using yfinance
- Backend provides "/data" and "/graph-data" APIs
- JavaScript updates price & graph every 10 seconds
- Graph updates without page reload

---

 Note

- Data may have slight delay (not real-time)
- This project is for learning purpose

---

 Author

Abhijit Das