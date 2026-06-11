# Phishing Detection System

A command-line tool for analyzing URLs and detecting potential phishing attempts using rule-based analysis.

## Features

- **IP Address Detection**: Flags URLs using IP addresses instead of domain names
- **URL Length Analysis**: Identifies abnormally long URLs (>75 characters)
- **HTTPS/HTTP Check**: Verifies secure protocol usage
- **URL Shortener Detection**: Identifies known URL shortening services
- **Blacklist Matching**: Checks against local database of known phishing domains
- **Domain Analysis**: Detects typosquatting and suspicious domain patterns
- **Color-coded Output**: Easy-to-read terminal results with risk indicators

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py --url <URL_TO_ANALYZE>
```

### Examples

```bash
# Analyze a legitimate URL
python main.py --url https://google.com

# Analyze a suspicious URL
python main.py --url http://g00gle.com/verify-account

# Analyze an IP-based URL
python main.py --url http://192.168.1.1/login
```

## Output

The tool provides:
- Individual check results with color-coded status indicators
- Final verdict: SAFE, SUSPICIOUS, or DANGEROUS
- Risk score (0-100+)
- Detailed explanations for each flagged issue

Example output:
```
=== Phishing Detection Analysis ===
URL: http://g00gle.com/verify-account

[✓] Domain name used                    → OK
[!] Long URL detected (45 chars)       → SUSPICIOUS
[!] No HTTPS detected                   → SUSPICIOUS
[✓] No URL shortener detected           → OK
[✓] Domain not in blacklist             → OK
[!] Possible typosquatting of google.com → DANGEROUS

Final Verdict: DANGEROUS (Score: 55)
```

## Risk Assessment

- **SAFE** (0-29): URL appears legitimate
- **SUSPICIOUS** (30-59): URL has some concerning indicators
- **DANGEROUS** (60+): URL is likely a phishing attempt

## Exit Codes

- 0: SAFE
- 1: SUSPICIOUS
- 2: DANGEROUS

## Requirements

- Python 3.8+
- colorama (for colored terminal output)

## Project Structure

```
phishing-detection-system/
├── main.py                 # CLI entry point
├── requirements.txt        # Dependencies
├── README.md              # Documentation
├── checks/                # Detection modules
│   ├── __init__.py
│   ├── ip_check.py        # IP address detection
│   ├── length_check.py    # URL length analysis
│   ├── https_check.py     # HTTPS/HTTP check
│   ├── shortener_check.py # URL shortener detection
│   ├── blacklist_check.py # Blacklist matching
│   └── domain_check.py    # Domain analysis
└── data/
    └── blacklist.txt      # Known phishing domains
```

## Contributing

This tool serves as a foundation for more advanced detection methods. Future enhancements could include:

- Machine learning-based detection
- Real-time threat intelligence integration
- Browser extension
- API endpoint
- Enhanced domain reputation checking

## License

This project is for educational and security research purposes.