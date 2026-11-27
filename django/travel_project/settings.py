import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
IS_VERCEL = bool(os.environ.get("VERCEL") or os.environ.get("VERCEL_URL"))
SECRET_KEY = os.environ.get("SECRET_KEY")
if not SECRET_KEY:
    if IS_VERCEL:
        raise ImproperlyConfigured("Set SECRET_KEY in the Vercel project environment.")
    SECRET_KEY = "django-insecure-local-development-only"
DEBUG = os.environ.get("DEBUG", "False" if IS_VERCEL else "True").lower() == "true"
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
for hostname in (os.environ.get("RENDER_EXTERNAL_HOSTNAME"), os.environ.get("VERCEL_URL"), os.environ.get("VERCEL_PROJECT_PRODUCTION_URL")):
    if hostname:
        ALLOWED_HOSTS.append(hostname)
INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    "planner",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware", "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware", "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware", "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "travel_project.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"], "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request", "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]
WSGI_APPLICATION = "travel_project.wsgi.application"
database_url = os.environ.get("DATABASE_URL")
if IS_VERCEL and not database_url:
    raise ImproperlyConfigured("Set DATABASE_URL to a persistent PostgreSQL database in Vercel.")
DATABASES = {"default": dj_database_url.config(
    default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
    conn_max_age=0 if IS_VERCEL else 600,
    conn_health_checks=True,
)}
if IS_VERCEL:
    DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "trip_list"
LOGOUT_REDIRECT_URL = "home"

if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    CSRF_TRUSTED_ORIGINS = [
        f"https://{hostname}" for hostname in (
            os.environ.get("RENDER_EXTERNAL_HOSTNAME"),
            os.environ.get("VERCEL_URL"),
            os.environ.get("VERCEL_PROJECT_PRODUCTION_URL"),
        ) if hostname
    ]
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
