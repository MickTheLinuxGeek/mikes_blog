from allauth.account.adapter import DefaultAccountAdapter
from allauth.account.utils import user_email
from django.conf import settings
from django.contrib.sites.shortcuts import get_current_site
from django.urls import reverse
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from django.utils.html import strip_tags


class CustomAccountAdapter(DefaultAccountAdapter):
    """
    Custom account adapter for handling email verification and other account operations.
    """
    
    def send_confirmation_mail(self, request, emailconfirmation, signup):
        """
        Send email confirmation with custom template and styling.
        """
        current_site = get_current_site(request)
        activate_url = self.get_email_confirmation_url(request, emailconfirmation)
        
        # Context for email template
        ctx = {
            "user": emailconfirmation.email_address.user,
            "activate_url": activate_url,
            "current_site": current_site,
            "key": emailconfirmation.key,
            "signup": signup,
        }
        
        # Email subject
        if signup:
            email_template = "account/email/email_confirmation_signup"
            subject = f"Welcome to {current_site.name} - Please confirm your email"
        else:
            email_template = "account/email/email_confirmation"
            subject = f"Please confirm your email address - {current_site.name}"
        
        # Render email content
        html_content = render_to_string(f"{email_template}.html", ctx, request=request)
        text_content = render_to_string(f"{email_template}.txt", ctx, request=request)
        
        # Create email message
        msg = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[emailconfirmation.email_address.email]
        )
        msg.attach_alternative(html_content, "text/html")
        msg.send()
    
    def get_email_confirmation_url(self, request, emailconfirmation):
        """
        Constructs the email confirmation (activation) url.
        """
        url = reverse("account_confirm_email", args=[emailconfirmation.key])
        ret = self.build_absolute_uri(request, url)
        return ret
    
    def is_open_for_signup(self, request):
        """
        Whether to allow sign ups.
        """
        return getattr(settings, "ACCOUNT_ALLOW_REGISTRATION", True)
    
    def clean_email(self, email):
        """
        Validates an email value. You can hook into this if you want to
        (dynamically) restrict what email addresses can be chosen.
        """
        return email.lower()
    
    def save_user(self, request, user, form, commit=True):
        """
        Saves a new `User` instance using information provided in the
        signup form.
        """
        from allauth.account.utils import user_email, user_field, user_username
        
        data = form.cleaned_data
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        email = data.get("email")
        username = data.get("username")
        
        user_email(user, email)
        user_username(user, username)
        
        if first_name:
            user_field(user, "first_name", first_name)
        if last_name:
            user_field(user, "last_name", last_name)
        
        if "password1" in data:
            user.set_password(data["password1"])
        else:
            user.set_unusable_password()
        
        self.populate_username(request, user)
        
        if commit:
            # Ability not to commit makes it easier to derive from
            # this adapter by adding
            user.save()
        
        return user
    
    def confirm_email(self, request, email_address):
        """
        Marks the email address as confirmed on the db
        """
        email_address.verified = True
        email_address.set_as_primary(conditional=True)
        email_address.save()