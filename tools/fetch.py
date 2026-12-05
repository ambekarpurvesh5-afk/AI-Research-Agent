import requests
import trafilatura
from urllib.parse import urlparse
from ipaddress import ip_address

def validate_url(url):
    prased = urlparse(url)
    if prased.scheme not in ("http","https"):
        raise ValueError("Only HTTP and HTTPS URLs are allowed.")
    if not prased.hostname:
        raise ValueError("Invalid URL")
    hostname = prased.hostname.lower()
    if hostname=="localhost" or hostname.endswith(".localhost"):
        raise ValueError("Local address are not allowed.")
    try:
        address = ip_address(hostname)
        if not address.is_global:
            raise ValueError("Private or reserved IP address are not allowed.")
    except Exception as error:
        if str(error) == "Private or reserved IP address are not allowed.":
            raise

def fetch_page(url):
    validate_url(url)
    headers = {"User-Agent":"ResearchAgent/1.0"}
    try:
        response = requests.get(url, headers=headers,timeout=20, allow_redirects=False)
        response.raise_for_status()
        content_type = response.headers.get("Content-Type","").lower()
        if "text/html" not in content_type:
            raise ValueError("URL does not contain any html file.")
        download = response.text
        extracted_text = trafilatura.extract(download, include_comments=False, include_tables=True)
        if not extracted_text:
            raise ValueError("Could not extract readable text.")
        return {
            "url": url,
            "title": response.url,
            "content": extracted_text[:15000]
        }
    except Exception as error:
        raise ValueError(f"Page fetching failed: {error}")from error