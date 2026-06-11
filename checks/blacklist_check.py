"""
Blacklist Check
Checks URL domain against local blacklist of known phishing domains
"""

import os
from urllib.parse import urlparse

def check(url):
    """Check if domain is in blacklist"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        
        # Load blacklist
        blacklist_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'blacklist.txt')
        
        if not os.path.exists(blacklist_path):
            return {
                'name': 'Blacklist Check',
                'status': 'ERROR',
                'message': 'Blacklist file not found',
                'score': 0
            }
        
        with open(blacklist_path, 'r', encoding='utf-8') as f:
            blacklist = set(line.strip().lower() for line in f if line.strip() and not line.startswith('#'))
        
        if domain in blacklist:
            return {
                'name': 'Blacklist Check',
                'status': 'DANGEROUS',
                'message': 'Domain found in blacklist',
                'score': 50
            }
        else:
            return {
                'name': 'Blacklist Check',
                'status': 'OK',
                'message': 'Domain not in blacklist',
                'score': 0
            }
    
    except Exception as e:
        return {
            'name': 'Blacklist Check',
            'status': 'ERROR',
            'message': f'Check failed: {str(e)}',
            'score': 0
        }