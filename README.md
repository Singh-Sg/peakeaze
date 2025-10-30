# invoicehub
# 🧾 Invoice & Payment Management System (DDD Architecture)

A clean, modular **Invoice and Payment Management System** built using **Django** and **Domain-Driven Design (DDD)** principles.  
This project demonstrates how to structure a Django application with clear domain separation, service layers, repositories, and use cases.

---

## 🚀 Features

- Create, update, delete, and retrieve **Invoices**
- Create, update, delete, and list **Payments** for invoices
- Automatic **invoice balance tracking** (remaining amount)
- Validation for payment currency, limits, and duplicate payments
- Clean architecture with **DDD principles**
- RESTful API using **Django REST Framework**
- Modular structure for scalability

---

## 🧩 Project Structure

invoice_and_payment/
│
├── invoices/
│ ├── application/
│ │ ├── create_invoice.py
│ │ ├── get_invoice.py
│ │ ├── update_invoice.py
│ │ └── delete_invoice.py
│ ├── domain/
│ │ ├── models.py
│ │ ├── services.py
│ │ └── value_objects.py
│ ├── infrastructure/
│ │ ├── models.py
│ │ ├── repositories.py
│ │ └── mappers.py
│ └── interface/
│ ├── serializers.py
│ └── views.py
│
├── payments/
│ ├── application/
│ │ ├── create_payment.py
│ │ ├── get_payments.py
│ │ ├── update_payment.py
│ │ └── delete_payment.py
│ ├── domain/
│ │ ├── models.py
│ │ └── services.py
│ ├── infrastructure/
│ │ ├── models.py
│ │ ├── repositories.py
│ │ └── mappers.py
│ └── interface/
│ ├── serializers.py
│ └── views.py
│
├── manage.py
└── requirements.txt


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/githubusername/invoicehub.git
cd invoicehub

### generate secret key using 
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
### and this secret key to .env

python -m venv venv
source venv/bin/activate  # On Windows use venv\Scripts\activate

pip install -r requirements.txt


python manage.py makemigrations
python manage.py migrate


python manage.py runserver





