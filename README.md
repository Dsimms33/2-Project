# Web Scanner

This Python script scans a website and reports information about all HTML forms found on the page. It is useful for basic web reconnaissance and security analysis.

## Features
- Fetches a web page and parses its HTML.
- Detects and lists all `<form>` elements.
- Shows each form's action URL and HTTP method (GET/POST).
- Warns if a form submits data over an insecure (HTTP) connection.
- Uses a realistic User-Agent to avoid being blocked by some sites.

## Requirements
- Python 3.x
- `requests` library
- `beautifulsoup4` library
- `certifi` library

Install dependencies with:
```
pip install requests beautifulsoup4 certifi
```

## Usage
Run the script from the command line:
```
python web_scanner.py https://example.com
```
Or, if you don't provide a URL as an argument, it will prompt you to enter one.

## Example Output
```
Status code: 200

Found 1 form(s) on the page.

Form #1:
  Action: https://example.com/post
  Method: POST
  [!] Warning: Form action is not secure (HTTP)
    Input: name='username', type='text'
    Input: name='password', type='password'
```

## Disclaimer
This tool is for educational and ethical use only. Do not scan websites without permission.
