import logging

# Logger setup
logging.basicConfig(
    level=logging.DEBUG,  # You can change this to INFO, ERROR, etc. based on need
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('library_app.log'),  # Log to a file
        logging.StreamHandler()  # Optionally log to the console as well
    ]
)

logger = logging.getLogger(__name__)
