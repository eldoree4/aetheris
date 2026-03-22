"""Manage SSL certificates via Let's Encrypt."""
import subprocess
import logging
import os

logger = logging.getLogger(__name__)

class CertManager:
    def __init__(self, certbot_path: str = 'certbot', email: str = 'admin@example.com'):
        self.certbot = certbot_path
        self.email = email

    def obtain_certificate(self, domain: str, webroot: str = '/var/www/html'):
        cmd = [
            self.certbot, 'certonly', '--webroot', '-w', webroot,
            '-d', domain, '--non-interactive', '--agree-tos',
            '--email', self.email, '--keep-until-expiring'
        ]
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            cert_path = f"/etc/letsencrypt/live/{domain}/fullchain.pem"
            key_path = f"/etc/letsencrypt/live/{domain}/privkey.pem"
            return cert_path, key_path
        except subprocess.CalledProcessError as e:
            logger.error(f"Certbot failed: {e.stderr}")
            return None, None

    def renew_certificates(self):
        subprocess.run([self.certbot, 'renew', '--quiet'], check=False)
