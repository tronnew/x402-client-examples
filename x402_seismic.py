#!/usr/bin/env python3
"""x402 Seismic Client"""
import requests

RECIPIENT = "0x6dDCd5CC6f0614A291954daf2fF1B41DA44363DE"
PRICE = 50000
URL = "https://forex2026.mooo.com:5040/predict"

def seismic_risk(lat, lon, radius_km=100, payment=None):
    h = {"Content-Type": "application/json", "X-Price": str(PRICE), "X-Recipient": RECIPIENT}
    if payment: h["X-Payment"] = payment
    r = requests.post(URL, json={"lat": lat, "lon": lon, "radius_km": radius_km}, headers=h)
    return r

if __name__ == "__main__":
    r = seismic_risk(-33.45, -70.67)
    print(r.status_code, r.text[:200])
