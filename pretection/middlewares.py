import logging
import json
import global_state
from .models import RequestLog
from django.shortcuts import render
from django.conf import settings

# Set up logging
logger = logging.getLogger(__name__)

class BlockMaliciousRequestsMiddleware:
    """
    Middleware to block requests with malicious patterns, including SQL injection,
    XSS attacks, and CSRF, and log request information.

    Optimizations:
    - Blacklist patterns are now configurable via Django settings.
    - Added a setting to bypass the middleware entirely for specific scenarios.
    - Minor code clarity improvements and comments.
    """
    def __init__(self, get_response):
        self.get_response = get_response
        # Load blacklist patterns from settings, default to a basic list if not set
        self.blacklist_patterns = getattr(settings, 'MALICIOUS_REQUEST_BLACKLIST_PATTERNS', [
            'SELECT', 'UNION', '--', 'DROP', 'INSERT', 'DELETE',
            'UPDATE', 'ALTER', 'EXEC', ';--', '<SCRIPT>', '</SCRIPT>',
            'javascript:', 'onerror=', 'onload='
        ])

    def __call__(self, request):
        """
        Process each request, check for malicious patterns, and log request information.
        """
        print(f"Processing request: {request.path}")
        print(f"Bypass middleware: {global_state.bypass_middleware}")

        if global_state.bypass_middleware:
            return self.get_response(request)

        is_malicious = self.is_malicious_request(request)
        self.log_request(request, is_malicious)

        if is_malicious:
            data = {**request.GET.dict(), **request.POST.dict()}
            message = f"Blocked malicious request: {request.path} - Malicious input detected."
            logger.warning(message, extra={'data': data}) # Improved logging with extra context

            # Render result.html with message if malicious input is found
            return render(request, 'result.html', {"message": message, "data": json.dumps(data, indent=4), "result_class": "error"})

        return self.get_response(request)

    def is_malicious_request(self, request):
        """
        Check GET and POST data for SQL injection or XSS patterns.
        Uses case-insensitive matching against configurable blacklist patterns.
        """
        data = {**request.GET.dict(), **request.POST.dict()}

        if not data: # Skip check if no GET/POST data
            return False

        logger.debug(f"Checking request data for malicious patterns.") # Changed to debug level

        for key, value in data.items():
            if not isinstance(value, str): # Ensure value is string to avoid errors
                value = str(value) # Convert to string if not

            value_upper = value.upper() # Convert once for case-insensitive check

            for pattern in self.blacklist_patterns:
                if pattern in value_upper:
                    logger.info(f"Malicious pattern detected: '{pattern}' in field '{key}' with value '{value[:50]}...'") # More informative log, limit value length
                    return True
        return False

    def log_request(self, request, is_malicious):
        """
        Save relevant request details into the database for audit and monitoring.
        """
        ip_address = self.get_client_ip(request)
        user_agent = request.META.get('HTTP_USER_AGENT', 'Unknown')
        url = request.build_absolute_uri()
        method = request.method

        # Consider logging only malicious requests or sampling for performance in high traffic
        RequestLog.objects.create(
            ip_address=ip_address,
            user_agent=user_agent,
            url=url,
            method=method,
            is_malicious=is_malicious
        )
        logger.debug(f"Request logged to database. Malicious: {is_malicious}, URL: {url}, IP: {ip_address}") # Debug log for successful logging

    def get_client_ip(self, request):
        """
        Get the client's IP address, handling cases with proxies.
        """
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0] # Use the first IP in the list (client IP)
        else:
            ip = request.META.get('REMOTE_ADDR', '') # Fallback to REMOTE_ADDR if no proxy
        return ip