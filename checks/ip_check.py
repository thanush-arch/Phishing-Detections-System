"""
IP Address Check
Detects URLs that use IP addresses instead of domain names
"""

import re
from urllib.parse import urlparse

def check(url):
    """Check if URL uses IP address instead of domain name"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.split(':')[0]  # Remove port if present
        
        # IPv4 pattern
        ipv4_pattern = r'^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
        
        # IPv6 pattern (simplified)
        ipv6_pattern = r'^\[?([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}\]?$'
        
        if re.match(ipv4_pattern, domain) or re.match(ipv6_pattern, domain):
            return {
                'name': 'IP Address Check',
                'status': 'DANGEROUS',
                'message': 'IP-based URL detected',
                'score': 40
            }
        else:
            return {
                'name': 'IP Address Check',
                'status': 'OK',
                'message': 'Domain name used',
                'score': 0
            }
    
    except Exception as e:
        return {
            'name': 'IP Address Check',
            'status': 'ERROR',
            'message': f'Check failed: {str(e)}',
            'score': 0
        }