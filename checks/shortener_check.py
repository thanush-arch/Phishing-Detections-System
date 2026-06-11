"""
URL Shortener Check
Detects known URL shortening services
"""

from urllib.parse import urlparse

def check(url):
    """Check if URL uses a known shortening service"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        
        # Known URL shortening services
        shorteners = [
            'bit.ly',
            'tinyurl.com',
            'goo.gl',
            'short.link',
            'ow.ly',
            't.co',
            'is.gd',
            'buff.ly',
            'adf.ly',
            'bl.ink',
            'lnkd.in',
            'youtu.be',
            'fb.me',
            'amzn.to'
        ]
        
        for shortener in shorteners:
            if shortener in domain:
                return {
                    'name': 'URL Shortener Check',
                    'status': 'SUSPICIOUS',
                    'message': f'URL shortener detected: {shortener}',
                    'score': 25
                }
        
        return {
            'name': 'URL Shortener Check',
            'status': 'OK',
            'message': 'No URL shortener detected',
            'score': 0
        }
    
    except Exception as e:
        return {
            'name': 'URL Shortener Check',
            'status': 'ERROR',
            'message': f'Check failed: {str(e)}',
            'score': 0
        }