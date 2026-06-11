#!/usr/bin/env python3
"""
Phishing Detection System - CLI Tool
Analyzes URLs for phishing indicators and provides risk assessment
"""

import argparse
import sys
from urllib.parse import urlparse
from colorama import init, Fore, Style

from checks import (
    ip_check,
    length_check,
    https_check,
    shortener_check,
    blacklist_check,
    domain_check
)

# Initialize colorama for cross-platform colored terminal output
init(autoreset=True)

class PhishingDetector:
    def __init__(self):
        self.checks = [
            ip_check.check,
            length_check.check,
            https_check.check,
            shortener_check.check,
            blacklist_check.check,
            domain_check.check
        ]
    
    def analyze_url(self, url):
        """Analyze URL and return risk assessment"""
        # Validate URL format
        try:
            parsed_url = urlparse(url)
            if not parsed_url.netloc:
                return None, "Invalid URL format"
        except Exception as e:
            return None, f"Error parsing URL: {str(e)}"
        
        results = []
        total_score = 0
        
        # Run all checks
        for check_func in self.checks:
            try:
                result = check_func(url)
                results.append(result)
                total_score += result['score']
            except Exception as e:
                results.append({
                    'name': 'Unknown Check',
                    'status': 'ERROR',
                    'message': f'Check failed: {str(e)}',
                    'score': 0
                })
        
        # Calculate final verdict
        if total_score >= 60:
            verdict = "DANGEROUS"
        elif total_score >= 30:
            verdict = "SUSPICIOUS"
        else:
            verdict = "SAFE"
        
        return {
            'url': url,
            'checks': results,
            'total_score': total_score,
            'verdict': verdict
        }, None

    def print_results(self, analysis):
        """Print formatted analysis results"""
        print(f"\n{Fore.CYAN}=== Phishing Detection Analysis ==={Style.RESET_ALL}")
        print(f"URL: {analysis['url']}")
        print()
        
        # Print individual check results
        for check in analysis['checks']:
            status_color = self._get_status_color(check['status'])
            status_symbol = self._get_status_symbol(check['status'])
            
            print(f"{status_color}{status_symbol} {check['message']:<35} → {check['status']}{Style.RESET_ALL}")
        
        print()
        
        # Print final verdict
        verdict_color = self._get_verdict_color(analysis['verdict'])
        print(f"{verdict_color}Final Verdict: {analysis['verdict']} (Score: {analysis['total_score']}){Style.RESET_ALL}")
    
    def _get_status_color(self, status):
        """Get color for status"""
        if status in ['DANGEROUS', 'ERROR']:
            return Fore.RED
        elif status == 'SUSPICIOUS':
            return Fore.YELLOW
        else:
            return Fore.GREEN
    
    def _get_status_symbol(self, status):
        """Get symbol for status"""
        if status in ['DANGEROUS', 'ERROR']:
            return "[!]"
        elif status == 'SUSPICIOUS':
            return "[!]"
        else:
            return "[✓]"
    
    def _get_verdict_color(self, verdict):
        """Get color for final verdict"""
        if verdict == 'DANGEROUS':
            return Fore.RED + Style.BRIGHT
        elif verdict == 'SUSPICIOUS':
            return Fore.YELLOW + Style.BRIGHT
        else:
            return Fore.GREEN + Style.BRIGHT

def main():
    parser = argparse.ArgumentParser(
        description='Phishing Detection System - Analyze URLs for phishing indicators'
    )
    parser.add_argument(
        '--url', 
        required=True,
        help='URL to analyze for phishing indicators'
    )
    
    args = parser.parse_args()
    
    detector = PhishingDetector()
    analysis, error = detector.analyze_url(args.url)
    
    if error:
        print(f"{Fore.RED}Error: {error}{Style.RESET_ALL}")
        sys.exit(1)
    
    detector.print_results(analysis)
    
    # Exit with appropriate code
    if analysis['verdict'] == 'DANGEROUS':
        sys.exit(2)
    elif analysis['verdict'] == 'SUSPICIOUS':
        sys.exit(1)
    else:
        sys.exit(0)

if __name__ == "__main__":
    main()