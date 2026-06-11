"""
HTTPS Check
Checks for HTTP vs HTTPS usage
"""

from urllib.parse import urlparse

def check(url):
    """Check if URL uses HTTPS"""
    try:
        parsed = urlparse(url)
        scheme = parsed.scheme.lower()
        
        if scheme == 'http':
            return {
                'name': 'HTTPS Check',
                'status': 'SUSPICIOUS',
                'message': 'No HTTPS detected',
                'score': 10
            }
        elif scheme == 'https':
            return {
                'name': 'HTTPS Check',
                'status': 'OK',
                'message': 'HTTPS protocol used',
                'score': 0
            }
        else:
            return {
                'name': 'HTTPS Check',
                'status': 'SUSPICIOUS',
                'message': f'Unknown protocol: {scheme}',
                'score': 20
            }
    
    except Exception as e:
        return {
            'name': 'HTTPS Check',
            'status': 'ERROR',
            'message': f'Check failed: {str(e)}',
            'score': 0
        }