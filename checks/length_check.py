"""
URL Length Check
Flags abnormally long URLs (> 75 characters)
"""

def check(url):
    """Check if URL length exceeds 75 characters"""
    try:
        url_length = len(url)
        
        if url_length > 75:
            return {
                'name': 'URL Length Check',
                'status': 'SUSPICIOUS',
                'message': f'Long URL detected ({url_length} chars)',
                'score': 15
            }
        else:
            return {
                'name': 'URL Length Check',
                'status': 'OK',
                'message': 'URL length is normal',
                'score': 0
            }
    
    except Exception as e:
        return {
            'name': 'URL Length Check',
            'status': 'ERROR',
            'message': f'Check failed: {str(e)}',
            'score': 0
        }