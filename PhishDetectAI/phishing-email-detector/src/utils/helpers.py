def validate_email_link(link):
    # Function to validate if a link is a well-formed URL
    import re
    regex = re.compile(
        r'^(?:http|ftp)s?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}|'  # IPv4
        r'\[?[A-F0-9]*:[A-F0-9:]+\]?)'  # IPv6
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return re.match(regex, link) is not None

def format_email_output(email_data):
    # Function to format email data for display
    formatted_output = f"Subject: {email_data['subject']}\n"
    formatted_output += f"Body: {email_data['body']}\n"
    formatted_output += f"Links: {', '.join(email_data['links'])}\n"
    return formatted_output

def handle_api_response(response):
    # Function to handle API responses and return relevant data
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API request failed with status code: {response.status_code}")