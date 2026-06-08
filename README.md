Markdown
# 🌐 My-Site: Personal Portfolio & Backend Dashboard

Welcome to the repository of my personal website and portfolio dashboard! This project serves as a central hub to showcase my technical skills, professional journey, and the 5 major production-ready Backend projects I am building. It is structured using clean code principles, high modularity, and scalability in mind.

---

## 🚀 Project Overview

**My-Site** is a robust web application built with **Python** and **Django**. It is not just a static portfolio, but a fully dynamic backend system equipped with a dashboard to manage my projects, handle inbound communication from recruiters, and maintain core platform configurations.

### 🏗️ Architecture & Apps Breakdown
The codebase is decoupled inside a `src/` directory to maintain a clean project structure, containing three specialized Django applications:
* **`core/`**: The backbone of the project. Manages global configurations, shared models, reusable components, and potential blog/metadata structures.
* **`projects/`**: The dynamic portfolio engine. Responsible for storing, managing, and showcasing my top 5 backend applications through structured data.
* **`contact/`**: Communication gateway. Processes incoming inquiries, feedback, and recruitment proposals securely with input validation.

---

## 🛠️ Tech Stack & Tools

* **Language:** Python 3.10+
* **Framework:** Django (Robust, MTV architecture, secure by default)
* **Database:** PostgreSQL (Production-grade relational database)
* **DevOps & Version Control:** Git, GitHub
* **Environment Management:** Virtualenv

---

## ✨ Features

-   **Clean Architecture:** Strict separation of concerns using Django apps within a centralized `src/` directory.
-   **Dynamic Project Management:** Dynamically renders project details, technical stack, and GitHub repository links.
-   **Secure Contact System:** Implements clean input processing to receive and log inquiries from potential clients and recruiters.
-   **Production-Ready DB:** Powered by PostgreSQL for efficient query execution and data persistence.

---
