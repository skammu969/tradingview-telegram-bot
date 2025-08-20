import os
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
from flask import Flask, request, jsonify
import requests

# --- Basic Configuration ---
app = Flask(__name__)

# Load environment variables
# For local development, you can use a .env file with python-dotenv,
# but for Render, we set these in the dashboard.
SECRET_KEY = os.getenv('SECRET_KEY')
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

# --- Pre-flight Checks ---
# Ensure all required environment variables are set
if not all([SECRET_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID]):
    error_message = "CRITICAL: Missing one or more required environment variables (SECRET_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)."
    print(error_message) # Print to console for server logs
    # In a real-world scenario, you might want to exit or prevent the app from starting.
    # For simplicity in deployment, we log the error. The endpoints will fail gracefully.

# --- Logging Configuration ---
log_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
log_file = 'app.log'

# Use a rotating file handler to prevent log files from growing indefinitely
# 1MB per file, keeping the last 5 logs.
file_handler = RotatingFileHandler(log_file, maxBytes=1024 * 1024, backupCount=5)
file_handler.setFormatter(log_formatter)
file_handler.setLevel(logging.INFO)

# Also log to console
stream_handler = logging.StreamHandler()
stream_handler.setFormatter(log_formatter)
stream_handler.setLevel(logging.INFO)

# Get the root logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)
logger.addHandler(file_handler)
logger.addHandler