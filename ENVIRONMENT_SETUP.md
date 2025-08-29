# Environment Variables Setup Guide

This guide explains how to configure environment variables for the Modern Personal Blog Application.

## Overview

The application uses environment variables to manage configuration across different environments (development, staging, production). This approach provides:

- **Security**: Sensitive data like API keys and passwords are not stored in code
- **Flexibility**: Easy configuration changes without code modifications
- **Environment Separation**: Different settings for development, staging, and production

## File Structure

```
├── .env.example          # Template with all available variables
├── .env.development      # Development environment defaults
├── .env.production       # Production environment template
├── .env                  # Your local environment file (create from .env.example)
└── .gitignore           # Ensures .env files are not committed
```

## Quick Setup

### 1. Create Your Local Environment File

```bash
# Copy the example file
cp .env.example .env

# Edit the file with your specific values
nano .env  # or use your preferred editor
```

### 2. Update Required Variables

At minimum, update these variables in your `.env` file:

```bash
# Django Secret Key (generate a new one for production)
SECRET_KEY=your-unique-secret-key-here

# Database credentials (if different from defaults)
POSTGRES_PASSWORD=your-secure-password

# Email configuration (for notifications)
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-app-password

# TinyMCE API Key (get from https://www.tiny.cloud/)
TINYMCE_API_KEY=your-tinymce-api-key
```

## Environment Variables Reference

### General Settings

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `ENVIRONMENT` | Current environment | `development` | No |
| `DEBUG` | Enable debug mode | `1` (dev), `0` (prod) | No |

### Django Backend

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `SECRET_KEY` | Django secret key | `dev-secret-key...` | **Yes** |
| `ALLOWED_HOSTS` | Comma-separated allowed hosts | `localhost,127.0.0.1` | No |
| `CORS_ALLOWED_ORIGINS` | Comma-separated CORS origins | `http://localhost:3000` | No |

### Database Configuration

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | Complete database URL | Auto-generated | No |
| `POSTGRES_DB` | Database name | `blog_db` | No |
| `POSTGRES_USER` | Database user | `blog_user` | No |
| `POSTGRES_PASSWORD` | Database password | `blog_password` | **Yes** |
| `POSTGRES_HOST` | Database host | `localhost` | No |
| `POSTGRES_PORT` | Database port | `5432` | No |

### Redis Cache

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `REDIS_URL` | Complete Redis URL | Auto-generated | No |
| `REDIS_HOST` | Redis host | `localhost` | No |
| `REDIS_PORT` | Redis port | `6379` | No |
| `REDIS_DB` | Redis database number | `0` | No |

### Email Configuration

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `EMAIL_BACKEND` | Django email backend | `console` (dev) | No |
| `EMAIL_HOST` | SMTP server host | `smtp.gmail.com` | No |
| `EMAIL_PORT` | SMTP server port | `587` | No |
| `EMAIL_USE_TLS` | Use TLS encryption | `1` | No |
| `EMAIL_HOST_USER` | SMTP username | - | **Yes** (prod) |
| `EMAIL_HOST_PASSWORD` | SMTP password | - | **Yes** (prod) |
| `DEFAULT_FROM_EMAIL` | Default sender email | - | **Yes** (prod) |

### Security Settings

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `JWT_ACCESS_TOKEN_LIFETIME` | Access token lifetime (minutes) | `15` | No |
| `JWT_REFRESH_TOKEN_LIFETIME` | Refresh token lifetime (days) | `7` | No |
| `SESSION_COOKIE_SECURE` | Secure session cookies | `0` (dev), `1` (prod) | No |
| `CSRF_COOKIE_SECURE` | Secure CSRF cookies | `0` (dev), `1` (prod) | No |

### Frontend React

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `REACT_APP_API_URL` | Backend API URL | `http://localhost:8000/api` | **Yes** |
| `REACT_APP_TINYMCE_API_KEY` | TinyMCE editor API key | `no-api-key` | **Yes** |
| `REACT_APP_GOOGLE_ANALYTICS_ID` | Google Analytics tracking ID | - | No |
| `REACT_APP_SENTRY_DSN` | Sentry error tracking DSN | - | No |

### Third-Party Services

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `TINYMCE_API_KEY` | TinyMCE API key | - | **Yes** |
| `GOOGLE_ANALYTICS_ID` | Google Analytics ID | - | No |
| `SENTRY_DSN` | Sentry DSN for error tracking | - | No |

### Cloud Storage (AWS S3)

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `USE_S3` | Enable S3 storage | `0` | No |
| `AWS_ACCESS_KEY_ID` | AWS access key | - | No |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key | - | No |
| `AWS_STORAGE_BUCKET_NAME` | S3 bucket name | - | No |
| `AWS_S3_REGION_NAME` | AWS region | `us-east-1` | No |

## Environment-Specific Setup

### Development Environment

For local development, use the provided `.env.development` file or create your own `.env`:

```bash
cp .env.development .env
```

Key development settings:
- `DEBUG=1` - Enables Django debug mode
- `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend` - Prints emails to console
- `USE_S3=0` - Uses local file storage

### Production Environment

For production deployment:

1. Copy the production template:
   ```bash
   cp .env.production .env
   ```

2. **CRITICAL**: Update these security-sensitive variables:
   ```bash
   SECRET_KEY=generate-a-new-secure-secret-key
   POSTGRES_PASSWORD=secure-database-password
   EMAIL_HOST_PASSWORD=secure-email-password
   ```

3. Configure your domain:
   ```bash
   ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
   CORS_ALLOWED_ORIGINS=https://yourdomain.com
   ```

## Security Best Practices

### 🔒 Secret Key Generation

Generate a secure Django secret key:

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Or use online generators (ensure they're from trusted sources).

### 🔒 Database Security

- Use strong passwords (minimum 12 characters)
- Restrict database access to application servers only
- Enable SSL connections in production

### 🔒 Email Security

- Use app-specific passwords for Gmail
- Consider using dedicated email services (SendGrid, Mailgun)
- Enable 2FA on email accounts

### 🔒 API Keys

- Rotate API keys regularly
- Use environment-specific keys
- Monitor API key usage

## Docker Integration

The application automatically loads environment variables in Docker:

### Development with Docker

```bash
# Uses .env.development by default
docker-compose -f docker-compose.dev.yml up
```

### Production with Docker

```bash
# Create production environment file
cp .env.production .env

# Update variables in .env
nano .env

# Deploy
docker-compose up -d
```

## Troubleshooting

### Common Issues

1. **Environment variables not loading**
   - Ensure file is named exactly `.env`
   - Check file permissions
   - Verify no trailing spaces in variable names

2. **Database connection errors**
   - Verify database credentials
   - Check if database server is running
   - Ensure network connectivity

3. **CORS errors in frontend**
   - Update `CORS_ALLOWED_ORIGINS`
   - Check frontend `REACT_APP_API_URL`

4. **Email not working**
   - Verify SMTP credentials
   - Check firewall settings
   - Test with email service provider

### Validation Commands

Check if environment variables are loaded correctly:

```bash
# Backend (Django shell)
python manage.py shell
>>> from django.conf import settings
>>> print(settings.SECRET_KEY[:10] + "...")

# Frontend (browser console)
console.log(window.env || 'No env object found');
```

## Getting API Keys

### TinyMCE API Key
1. Visit [TinyMCE Cloud](https://www.tiny.cloud/)
2. Sign up for a free account
3. Get your API key from the dashboard
4. Add to `REACT_APP_TINYMCE_API_KEY`

### Google Analytics
1. Visit [Google Analytics](https://analytics.google.com/)
2. Create a new property
3. Get your tracking ID (GA-XXXXXXXXX-X)
4. Add to `REACT_APP_GOOGLE_ANALYTICS_ID`

### Sentry (Error Tracking)
1. Visit [Sentry.io](https://sentry.io/)
2. Create a new project
3. Get your DSN from project settings
4. Add to `REACT_APP_SENTRY_DSN`

## Support

If you encounter issues with environment configuration:

1. Check this documentation
2. Verify your `.env` file syntax
3. Review the `.env.example` for reference
4. Check application logs for specific error messages

---

**⚠️ Security Warning**: Never commit actual `.env` files to version control. Only commit `.env.example` files with placeholder values.