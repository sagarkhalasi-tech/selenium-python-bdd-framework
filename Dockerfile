FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# The browser runs on the Selenium Grid; this container only runs behave and the demo website.
CMD ["behave", "-f", "html", "-o", "reports/behave-report.html", "-f", "progress"]
