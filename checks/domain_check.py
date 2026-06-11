"""
Suspicious Domain Check
Detects suspicious or lookalike domains (typosquatting)
"""

from urllib.parse import urlparse

def check(url):
    """Check for suspicious domain patterns"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        
        # Remove port if present
        if ':' in domain:
            domain = domain.split(':')[0]
        
        # Legitimate domains to check against
        legitimate_domains = [
            'google.com',
            'paypal.com',
            'amazon.com',
            'microsoft.com',
            'apple.com',
            'facebook.com',
            'twitter.com',
            'instagram.com',
            'linkedin.com',
            'youtube.com',
            'github.com',
            'stackoverflow.com',
            'bankofamerica.com',
            'chase.com',
            'wellsfargo.com',
            'citibank.com'
        ]
        
        # Suspicious keywords in domain
        suspicious_keywords = [
            'secure', 'verify', 'update', 'confirm', 'login', 'account',
            'suspended', 'limited', 'urgent', 'immediate', 'click',
            'banking', 'security', 'support'
        ]
        
        score = 0
        messages = []
        
        # Check for typosquatting
        for legit_domain in legitimate_domains:
            if _is_typosquatting(domain, legit_domain):
                score += 40
                messages.append(f'Possible typosquatting of {legit_domain}')
                break
        
        # Check for suspicious keywords
        found_keywords = [kw for kw in suspicious_keywords if kw in domain]
        if found_keywords:
            score += len(found_keywords) * 5
            messages.append(f'Suspicious keywords: {", ".join(found_keywords)}')
        
        # Check for excessive subdomains
        subdomain_count = domain.count('.')
        if subdomain_count > 3:
            score += 15
            messages.append(f'Excessive subdomains ({subdomain_count})')
        
        if score >= 40:
            status = 'DANGEROUS'
        elif score >= 15:
            status = 'SUSPICIOUS'
        else:
            status = 'OK'
        
        message = '; '.join(messages) if messages else 'Domain appears legitimate'
        
        return {
            'name': 'Domain Check',
            'status': status,
            'message': message,
            'score': score
        }
    
    except Exception as e:
        return {
            'name': 'Domain Check',
            'status': 'ERROR',
            'message': f'Check failed: {str(e)}',
            'score': 0
        }

def _is_typosquatting(domain, legitimate):
    """Simple typosquatting detection"""
    # Check if legitimate domain is contained but not exact match
    if legitimate in domain and domain != legitimate:
        return True
    
    # Check for character substitution (e.g., googIe.com)
    if len(domain) == len(legitimate):
        diff_count = sum(1 for a, b in zip(domain, legitimate) if a != b)
        if 1 <= diff_count <= 2:
            return True
    
    # Check for common character substitutions
    substitutions = {
        'o': '0',
        'i': '1',
        'l': '1',
        'e': '3',
        'a': '@',
        's': '5'
    }
    
    for original, substitute in substitutions.items():
        if substitute in domain and legitimate.replace(original, substitute) == domain:
            return True
    
    return False