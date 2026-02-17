from .base import *
import os

DEBUG = False

ALLOWED_HOSTS = ['your-app-name.azurewebsites.net']

STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
