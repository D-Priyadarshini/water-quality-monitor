# water-quality-monitor
Enables real-time water quality monitoring for communities and authorities, providing open data dashboards, user reports, and alerts for contamination
# 💧 Water Quality Monitor

A web-based platform that enables water quality monitoring for communities and authorities through interactive dashboards, water station information, user reports, and contamination alerts.

## 🚀 Project Overview

Water Quality Monitor is designed to provide a centralized platform for monitoring water stations and managing water-related information.

The application supports different stakeholders, including citizens, NGOs, and authorities, by providing dashboards and collaboration features.

## ✨ Features

- **User Authentication:** User registration and login.
- **Water Station Monitoring:** Manage and view water station information.
- **Interactive Map:** Visualize water station locations.
- **NGO Dashboard:** Dedicated dashboard for NGO activities.
- **Collaboration Management:** Enable collaboration between stakeholders.
- **Partner Activity:** View partner activities.
- **Shared Reports:** Manage and access shared reports.
- **Water Quality Information:** Access water-related readings and reports.

## 🛠️ Tech Stack

### Backend
- Python
- FastAPI
- REST APIs

### Frontend
- React.js
- JavaScript
- HTML
- CSS
- Tailwind CSS

### Database
- Add your actual database technology here.

## 📂 Project Structure

```text
water-quality-monitor/
│
├── backend/
│   ├── data/
│   ├── predictive/
│   ├── routes/
│   │   ├── alerts.py
│   │   ├── collaborations.py
│   │   ├── ngo.py
│   │   ├── readings.py
│   │   ├── reports.py
│   │   ├── stations.py
│   │   └── who.py
│   ├── services/
│   ├── main.py
│   └── schemas.py
│
├── frontend/
│   └── app/
│       └── src/
│           ├── components/
│           ├── pages/
│           └── services/
│
├── .gitignore
├── LICENSE
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/D-Priyadarshini/water-quality-monitor.git
```

### 2. Navigate to the Project

```bash
cd water-quality-monitor
```

### 3. Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install the project dependencies using the backend requirements file, if provided:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

### 4. Frontend Setup

Open another terminal and navigate to:

```bash
cd water-quality-monitor/frontend/app
```

Install dependencies:

```bash
npm install
```

Start the React application:

```bash
npm start
```

## 🌐 Access the Application

- Frontend: http://localhost:3000
- Backend: http://127.0.0.1:8000
- FastAPI Swagger Documentation: http://127.0.0.1:8000/docs

## 👩‍💻 Project

**Water Quality Monitor**

Developed as part of a collaborative project.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
