FROM python:3.12-alpine
RUN apk update && apk upgrade --no-cache
WORKDIR /app
COPY app.py .
EXPOSE 5001
CMD ["python", "app.py"]