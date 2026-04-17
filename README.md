# 🏠 House Price Prediction (ML Web App)

A machine learning web application that predicts California house prices based on property and neighbourhood features. Built using Python, Flask, and scikit-learn.

---

## 📁 Project Structure

```
house-price-prediction/
│
├── models/                # generated after training
├── templates/
│   └── index.html
├── app.py
├── train.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/mishratanisha968-gif/house-price-prediction.git
cd house-price-prediction
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the model (IMPORTANT)

```bash
python train.py
```

👉 This will generate the required `.pkl` files inside the `models/` folder.

### 5. Run the app

```bash
python app.py
```

### 6. Open in browser

```
http://127.0.0.1:5000
```

---

## 🧠 Model Details

* **Dataset**: California Housing Dataset (from sklearn)
* **Algorithm**: Random Forest Regressor
* **Features used**:

  * Median Income
  * House Age
  * Average Rooms
  * Average Bedrooms
  * Population
  * Average Occupancy
  * Latitude
  * Longitude

---

## 🖥️ Features

* Clean UI with structured input sections
* Real-time house price prediction
* Price categorization (Budget → Luxury)
* Property insights (income level, property age, etc.)
* Error handling for server issues

---

## 📦 Tech Stack

| Layer    | Technology            |
| -------- | --------------------- |
| Frontend | HTML, CSS, JavaScript |
| Backend  | Python, Flask         |
| ML Model | scikit-learn          |
| Data     | NumPy, Pickle         |

---

## 🚀 Future Improvements

* Deploy the app (Render / AWS / Vercel)
* Add user authentication
* Improve UI with modern frameworks (React)
* Use advanced ML models (XGBoost, Gradient Boosting)
* Add real-world dataset integration

---

## 👤 Author

**Tanisha Mishra**
GitHub: https://github.com/mishratanisha968-gif
