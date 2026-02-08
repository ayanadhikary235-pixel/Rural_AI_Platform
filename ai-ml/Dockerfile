FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install tensorflow pandas shap fastapi uvicorn
CMD ["uvicorn", "inference:app", "--host", "0.0.0.0", "--port", "8001"]
