# Aetheris Framework

**Advanced Red Team Toolkit for Phishing Simulation & Security Testing**

Aetheris adalah framework modern untuk simulasi serangan phishing tingkat lanjut yang dirancang untuk tim red team profesional. Dengan menggabungkan kecerdasan buatan, teknik evasion canggih, dan integrasi dengan berbagai platform, Aetheris mampu mensimulasikan ancaman setara dengan toolkit darkweb, namun tetap dalam koridor etika dan legal (hanya untuk pengujian dengan izin).

## Fitur Utama
- AI-Powered Target Profiling & Lure Generation
- Reverse Proxy dengan Session Hijacking & 2FA Bypass
- Domain Fronting & Typosquatting
- Dynamic Page Cloning dengan Headless Browser
- Blockchain Domain Support (ENS, Unstoppable)
- Multi-Channel Delivery (Email, SMS, WhatsApp, OAuth)
- Threat Intelligence Integration (Google Safe Browsing, PhishTank)
- AI-Generated Dynamic Fingerprint
- WebSocket MITM untuk Push Notification 2FA
- Automated Cleanup & Anti-Forensics
- Continuous Learning & Retraining
**Tested On Ubuntu**
## Instalasi
```bash
git clone https://github.com/eldoree4/aetheris.git
cd aetheris
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -e .
