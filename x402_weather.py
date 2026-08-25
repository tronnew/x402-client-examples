#!/usr/bin/env python3
"""x402 Weather Client"""
import requests

RECIPIENT = "0x6dDCd5CC6f0614A291954daf2fF1B41DA44363DE"
PRICE = 50000
URL = "https://forex2026.mooo.com:5010/weather"

def call_weather(lat, lon, payment=None):
    h = {"Content-Type": "application/json", "Accept": "application/json",
         "X-Price": str(PRICE), "X-Recipient": RECIPIENT}
    if payment: h["X-Payment"] = payment
    r = requests.post(URL, json={"lat": lat, "lon": lon}, headers=h)
    return r

if __name__ == "__main__":
    r = call_weather(-33.4489, -70.6693)
    print(r.status_code, r.text[:200])
