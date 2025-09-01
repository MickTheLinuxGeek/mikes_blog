"""
Django settings for blog_backend project.

This configuration supports both development and production environments
using environment variables loaded through the custom env_loader module.
"""

import os
from pathlib import Path
from config.env_loader import get_env, get_database_url, get_redis_url, is_production, is_development

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# =============================================================================
# CORE SETTINGS
# =============================================================================

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = get_env('SECRET_KEY', 'django-insecure-j3&*qg*s5)(h*yz3*%z)&jtsr@^rtimjs^u90+ip-lc7ocmn45')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = get_env('DEBUG', True, cast=bool)

# Allowed hosts
ALLOWED_HOSTS = get_env('ALLOWED_HOSTS', ['localhost', '127.0.0.1'], cast=list)

# =============================================================================
# APPLICATION DEFINITION
# =============================================================================

DJANGO_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

THIRD_PARTY_APPS = [
    'rest_framework',
    'corsheaders',
]

LOCAL_APPS = [
    'blog',
    'accounts',
    'comments',
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

# =============================================================================
# MIDDLEWARE CONFIGURATION
# =============================================================================

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'blog_backend.urls'

# =============================================================================
# TEMPLATES CONFIGURATION
# =============================================================================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'blog_backend.wsgi.application'

# =============================================================================
# DATABASE CONFIGURATION
# =============================================================================

# Default to SQLite for development, PostgreSQL for production
if is_production():
    # Production database configuration
    import dj_database_url
    DATABASES = {
        'default': dj_database_url.parse(get_database_url())
    }
else:
    # Development database configuration
    database_url = get_env('DATABASE_URL')
    if database_url and database_url.startswith('postgresql'):
        import dj_database_url
        DATABASES = {
            'default': dj_database_url.parse(database_url)
        }
    else:
        # Fallback to SQLite for development
        DATABASES = {
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': BASE_DIR / 'db.sqlite3',
            }
        }

# =============================================================================
# CACHE CONFIGURATION
# =============================================================================

# Redis cache configuration
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': get_redis_url(),
        'KEY_PREFIX': 'blog_cache',
        'TIMEOUT': 300,  # 5 minutes default timeout
    }
}

# Session configuration
SESSION_ENGINE = 'django.contrib.sessions.backends.cache'
SESSION_CACHE_ALIAS = 'default'
SESSION_COOKIE_AGE = 86400  # 24 hours

# =============================================================================
# PASSWORD VALIDATION
# =============================================================================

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

# =============================================================================
# INTERNATIONALIZATION
# =============================================================================

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# =============================================================================
# STATIC AND MEDIA FILES
# =============================================================================

# Static files (CSS, JavaScript, Images)
STATIC_URL = get_env('STATIC_URL', '/static/')
STATIC_ROOT = BASE_DIR / get_env('STATIC_ROOT', 'staticfiles')

# Media files (User uploads)
MEDIA_URL = get_env('MEDIA_URL', '/media/')
MEDIA_ROOT = BASE_DIR / get_env('MEDIA_ROOT', 'media')

# =============================================================================
# DJANGO REST FRAMEWORK CONFIGURATION
# =============================================================================

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ] + (['rest_framework.renderers.BrowsableAPIRenderer'] if DEBUG else []),
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    }
}

# =============================================================================
# CORS CONFIGURATION
# =============================================================================

# CORS settings
CORS_ALLOWED_ORIGINS = get_env('CORS_ALLOWED_ORIGINS', [
    "http://localhost:3000",
    "http://127.0.0.1:3000"
], cast=list)

CORS_ALLOW_CREDENTIALS = True

# Allow all origins in development only
if is_development():
    CORS_ALLOW_ALL_ORIGINS = get_env('CORS_ALLOW_ALL_ORIGINS', False, cast=bool)

# =============================================================================
# CELERY CONFIGURATION
# =============================================================================

# Celery settings
CELERY_BROKER_URL = get_env('CELERY_BROKER_URL', get_redis_url())
CELERY_RESULT_BACKEND = get_env('CELERY_RESULT_BACKEND', get_redis_url())
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = TIME_ZONE

# =============================================================================
# EMAIL CONFIGURATION
# =============================================================================

# Email settings
EMAIL_BACKEND = get_env('EMAIL_BACKEND', 'django.core.mail.backends.console.EmailBackend')

if not is_development():
    EMAIL_HOST = get_env('EMAIL_HOST')
    EMAIL_PORT = get_env('EMAIL_PORT', 587, cast=int)
    EMAIL_USE_TLS = get_env('EMAIL_USE_TLS', True, cast=bool)
    EMAIL_HOST_USER = get_env('EMAIL_HOST_USER')
    EMAIL_HOST_PASSWORD = get_env('EMAIL_HOST_PASSWORD')
    DEFAULT_FROM_EMAIL = get_env('DEFAULT_FROM_EMAIL', EMAIL_HOST_USER)

# =============================================================================
# SECURITY SETTINGS
# =============================================================================

if is_production():
    # Production security settings
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    SECURE_HSTS_SECONDS = 31536000  # 1 year
    SECURE_SSL_REDIRECT = get_env('SECURE_SSL_REDIRECT', True, cast=bool)
    SESSION_COOKIE_SECURE = get_env('SESSION_COOKIE_SECURE', True, cast=bool)
    CSRF_COOKIE_SECURE = get_env('CSRF_COOKIE_SECURE', True, cast=bool)
    X_FRAME_OPTIONS = 'DENY'
    
    # Additional security headers
    SECURE_REFERRER_POLICY = 'strict-origin-when-cross-origin'
    SECURE_CROSS_ORIGIN_OPENER_POLICY = 'same-origin'

# =============================================================================
# LOGGING CONFIGURATION
# =============================================================================

LOG_LEVEL = get_env('LOG_LEVEL', 'INFO')

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': LOG_LEVEL,
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
            'formatter': 'verbose',
        },
        'console': {
            'level': LOG_LEVEL,
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': LOG_LEVEL,
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file'],
            'level': LOG_LEVEL,
            'propagate': False,
        },
        'blog': {
            'handlers': ['console', 'file'],
            'level': LOG_LEVEL,
            'propagate': False,
        },
    },
}

# Create logs directory if it doesn't exist
os.makedirs(BASE_DIR / 'logs', exist_ok=True)

# =============================================================================
# DEVELOPMENT SETTINGS
# =============================================================================

if is_development():
    # Development-specific settings
    INTERNAL_IPS = ['127.0.0.1', 'localhost']
    
    # Enable debug toolbar if requested
    if get_env('ENABLE_DEBUG_TOOLBAR', False, cast=bool):
        INSTALLED_APPS += ['debug_toolbar']
        MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
    
    # Enable django extensions if requested
    if get_env('ENABLE_DJANGO_EXTENSIONS', False, cast=bool):
        INSTALLED_APPS += ['django_extensions']

# =============================================================================
# MISCELLANEOUS SETTINGS
# =============================================================================

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# File upload settings
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB

# Timezone
USE_TZ = True
