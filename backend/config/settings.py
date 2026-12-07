
"""
Django settings for HEEM project.
"""

import os
from pathlib import Path
import dj_database_url


# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent


# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

def _load_env_file():
    env_file = BASE_DIR / '.env'

    if not env_file.exists():
        return

    for line in env_file.read_text(encoding='utf-8').splitlines():
        line = line.strip()

        if not line or line.startswith('#') or '=' not in line:
            continue

        key, value = line.split('=', 1)
        os.environ.setdefault(
            key.strip(),
            value.strip().strip('"\'')
        )


_load_env_file()


# =========================================================
# SECURITY
# =========================================================

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', '')

if not SECRET_KEY:
    raise ValueError("DJANGO_SECRET_KEY is missing from .env")

DEBUG = os.environ.get('DJANGO_DEBUG', 'False').lower() == 'true'

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',')
    if host.strip()
]


# =========================================================
# APPLICATIONS
# =========================================================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'rest_framework.authtoken',
    'corsheaders',
    'storages',

    'shop',
    'accounts',
    'shopping',
    'support',
]


# =========================================================
# MIDDLEWARE
# =========================================================

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'corsheaders.middleware.CorsMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# =========================================================
# CORS & CSRF
# =========================================================

FRONTEND_URL = os.environ.get(
    'FRONTEND_URL',
    'http://localhost:5173'
).strip().rstrip('/')


CORS_ALLOWED_ORIGINS = [
    FRONTEND_URL,
    "https://heemofficial.com",
    "https://heem-clothing-brand-pi.vercel.app",
]

CSRF_TRUSTED_ORIGINS = [
    FRONTEND_URL,
    "https://heemofficial.com",
    "https://heem-clothing-brand-pi.vercel.app",
]


# FRONTEND_URL = 'http://localhost:5173'
# =========================================================
# URL CONFIGURATION
# =========================================================

ROOT_URLCONF = 'config.urls'

WSGI_APPLICATION = 'config.wsgi.application'


# =========================================================
# TEMPLATES
# =========================================================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# =========================================================
# DATABASE
# Supabase PostgreSQL / Local SQLite
# =========================================================

DATABASE_URL = os.environ.get('DATABASE_URL', '').strip()


DATABASES = {
    'default': dj_database_url.config(
        default=DATABASE_URL,
        conn_max_age=600,
        ssl_require=True,
    ),

    'legacy': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    },
}





# =========================================================
# PASSWORD VALIDATION
# =========================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


PASSWORD_RESET_TIMEOUT = 3600


# =========================================================
# INTERNATIONALIZATION
# =========================================================

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'Asia/Dhaka'

USE_I18N = True

USE_TZ = True


# =========================================================
# STATIC & MEDIA FILES
# =========================================================

STATIC_URL = 'static/'

STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'

MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


# =========================================================
# CLOUDFLARE R2 STORAGE
# =========================================================

if os.environ.get('R2_BUCKET_NAME', '').strip():

    STORAGES = {
        'default': {
            'BACKEND': 'storages.backends.s3.S3Storage',
            'OPTIONS': {
                'bucket_name': os.environ['R2_BUCKET_NAME'].strip(),

                'endpoint_url': (
                    f"https://{os.environ['R2_ACCOUNT_ID'].strip()}"
                    ".r2.cloudflarestorage.com"
                ),

                'access_key': os.environ['R2_ACCESS_KEY_ID'].strip(),

                'secret_key': os.environ['R2_SECRET_ACCESS_KEY'].strip(),

                'region_name': 'auto',

                'custom_domain': (
                    os.environ['R2_PUBLIC_DOMAIN']
                    .strip()
                    .replace('https://', '')
                    .rstrip('/')
                ),

                'querystring_auth': False,

                'file_overwrite': False,

                'signature_version': 's3v4',
            },
        },
        'staticfiles': {
    'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
},

         
    }


# =========================================================
# EMAIL CONFIGURATION
# =========================================================

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}


BREVO_API_KEY = os.environ.get('BREVO_API_KEY', '').strip()

BREVO_SENDER_EMAIL = os.environ.get(
    'BREVO_SENDER_EMAIL', ''
).strip()

BREVO_SENDER_NAME = os.environ.get(
    'BREVO_SENDER_NAME', 'HEEM'
).strip()

EMAIL_DEV_CONSOLE = (
    os.environ.get('EMAIL_DEV_CONSOLE', '').strip() == '1'
)


# =========================================================
# SOCIAL LOGIN
# =========================================================

GOOGLE_CLIENT_ID = os.environ.get(
    'GOOGLE_CLIENT_ID', ''
).strip()

FACEBOOK_APP_ID = os.environ.get(
    'FACEBOOK_APP_ID', ''
).strip()

FACEBOOK_APP_SECRET = os.environ.get(
    'FACEBOOK_APP_SECRET', ''
).strip()


# =========================================================
# DJANGO REST FRAMEWORK
# =========================================================

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],

    'DEFAULT_THROTTLE_RATES': {
        'auth': '10/min',
        'contact': '5/hour',
        'returns': '10/day',
        'guest_checkout': '20/hour',
        'track': '30/min',
    },
}


# =========================================================
# FRONTEND
# =========================================================



# =========================================================
# HEEM STORE RULES
# =========================================================

DELIVERY_CHARGE_DHAKA = 80

DELIVERY_CHARGE_OUTSIDE = 130

FREE_DELIVERY_OVER = 10000

RETURN_WINDOW_DAYS = 7

HEEM_BKASH_NUMBER = os.environ.get(
    'HEEM_BKASH_NUMBER', '01830096509'
).strip()

HEEM_NAGAD_NUMBER = os.environ.get(
    'HEEM_NAGAD_NUMBER', '01830096509'
).strip()

HEEM_ROCKET_NUMBER = os.environ.get(
    'HEEM_ROCKET_NUMBER', ''
).strip()

MAX_QTY_PER_ITEM = 10




# =========================================================
# PRODUCTION SECURITY
# =========================================================

if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

    SECURE_SSL_REDIRECT = True

    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = 'DENY'