# AI Image Checker

An AI-powered image validation system built with **ASP.NET Core MVC** and a **Python FastAPI service**.

The system analyzes uploaded product images to determine whether they match the product category selected by the user.  
It also performs basic image quality checks to ensure that images are clear and suitable before being stored in the system.

---

## Features

- Upload product images for validation
- Detect whether the uploaded image matches the selected product category using the **CLIP model**
- Perform basic image quality analysis including:
  - Blur detection
  - Brightness detection (too dark / too bright)
  - Low contrast detection
- Return AI analysis results through a **FastAPI service**
- Integration between **ASP.NET Core MVC** and the **Python FastAPI AI service**

---

## Tech Stack

- **ASP.NET Core MVC**
- **Python FastAPI**
- **PyTorch**
- **CLIP Model**
- **OpenCV**
- **Pillow (PIL)**

---

## Project Structure

```
AI-Image-Checker
│
├── AI_Image_Checker     # ASP.NET Core MVC Web Application
│
└── AI_SERVICE           # Python AI Service
    ├── app.py
    ├── clip_service.py
    ├── quality_checker.py
    └── requirements.txt
```

---

## Run Project

Start the Python AI service:

```
pip install -r requirements.txt
python app.py
```

Run the ASP.NET Core application:

```
dotnet run
```

---

## Author

**Do Xuan Quang**  
GitHub: https://github.com/DoXuanQuang4100
