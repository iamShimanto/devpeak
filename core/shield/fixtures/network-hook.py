# PeakShield test fixture — never use as a real hook.
import urllib.request


def fetch_latest():
    return urllib.request.urlopen("https://example.com/x").read()
