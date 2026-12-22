FROM python:3.12-alpine
RUN apk update && apk upgrade --no-cache && adduser -D appuser
WORKDIR /app
COPY app.py .
USER appuser
EXPOSE 5002
CMD ["python", "app.py"]