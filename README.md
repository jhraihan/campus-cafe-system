# UNICAFE | Smart Dining 🍔⏱️

A full-stack Django web application built to streamline campus dining. Conceptualized for bustling academic environments like Independent University, Bangladesh, UNICAFE allows students to browse local food options, add items to a digital cart, and schedule a precise pickup time—completely eliminating cafeteria lines.

## ✨ Features

* **Smart Pre-ordering:** Users can select menu items, specify quantities, and set a custom pickup time.
* **Asynchronous Checkout API:** Custom JSON-based API endpoint (`/api/checkout/`) handles cart processing and order generation without page reloads.
* **Role-Based Access Control (RBAC):** Distinct experiences for standard users (students) and staff members.
* **Staff Dashboard:** Real-time tracking of pending orders, completed order history, and total revenue aggregation.
* **Automated Menu Seeding:** System automatically generates default best-seller items if the database is empty upon initialization.

## 🛠️ Tech Stack

* **Backend:** Python, Django
* **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
* **Database:** SQLite (Development) / PostgreSQL (Ready)
* **Architecture:** MVT (Model-View-Template)
