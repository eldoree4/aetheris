"""Campaign orchestrator - integrates all components."""
import asyncio
import yaml
import logging
from typing import Dict, List, Optional

from aetheris.ai_engine.profiler import TargetProfiler
from aetheris.ai_engine.generator import LureGenerator
from aetheris.ai_engine.content_adaptation import ContentAdapter
from aetheris.ai_engine.fingerprint_ai import DynamicFingerprintGenerator
from aetheris.proxy_engine.server import PhishingProxy
from aetheris.proxy_engine.spa_handler import SPAHandler
from aetheris.proxy_engine.mobile_emulation import MobileEmulator
from aetheris.proxy_engine.websocket_mitm import WebSocketMITM
from aetheris.evasion_engine.dga import DomainGenerator
from aetheris.evasion_engine.typosquatter import Typosquatter
from aetheris.integrations.threat_intel import ThreatIntelChecker
from aetheris.utils.cleanup import AntiForensics
from aetheris.ai_engine.continuous_learning import ContinuousLearner
from aetheris.delivery_engine.email import EmailSender
from aetheris.delivery_engine.sms import SMSSender
from aetheris.delivery_engine.whatsapp import WhatsAppSender

logger = logging.getLogger(__name__)

class CampaignOrchestrator:
    def __init__(self, config_path: str):
        with open(config_path) as f:
            self.config = yaml.safe_load(f)

        ai_config = self.config.get('ai', {})
        self.profiler = TargetProfiler(**ai_config)
        self.generator = LureGenerator(**ai_config)
        self.content_adapter = ContentAdapter(**ai_config)
        self.fingerprint_gen = DynamicFingerprintGenerator(**ai_config)
        self.learner = ContinuousLearner()

        self.spa_handler = SPAHandler()
        self.mobile_emulator = MobileEmulator()
        self.ws_mitm = WebSocketMITM()

        evasion_config = self.config.get('evasion', {})
        self.dga = DomainGenerator(**evasion_config.get('dga', {}))
        
        typosquatting_config = evasion_config.get('typosquatting', {})
        self.typosquatter = Typosquatter(**typosquatting_config) if typosquatting_config else None

        threat_config = self.config.get('threat_intel', {})
        self.threat_intel = ThreatIntelChecker(**threat_config)

        delivery_config = self.config.get('delivery', {})
        self.email_sender = EmailSender(**delivery_config.get('email', {}))
        self.sms_sender = SMSSender(**delivery_config.get('sms', {}))
        self.whatsapp_sender = WhatsAppSender(**delivery_config.get('whatsapp', {}))

        cleanup_config = self.config.get('cleanup', {})
        self.cleaner = AntiForensics(cleanup_config)

        self.proxy = None

    async def start(self):
        """Start the campaign."""
        logger.info("Starting campaign: %s", self.config['campaign']['name'])
        logger.info("Campaign will run for %s seconds", self.config['campaign']['duration'])
        
        domains = self.dga.generate()
        logger.info("Generated domains: %s", domains[:3])
        
        if self.config['campaign']['name'] == "Test Campaign" or self.config['campaign']['name'] == "Log Test Campaign":
            logger.info("Test campaign - no actual phishing will be sent")
            logger.info("If you want to run a real campaign, edit config/real_campaign.yaml")
            await asyncio.sleep(5)
            return
        
        clean_domain = domains[0] if domains else "test.com"
        logger.info("Using domain: %s", clean_domain)
        
        proxy_config = self.config.get('proxy', {})
        self.proxy = PhishingProxy(
            target_domain=proxy_config.get('target_domain', 'example.com'),
            listen_port=proxy_config.get('listen_port', 8080),
            ssl_cert=proxy_config.get('ssl_cert'),
            mode=proxy_config.get('mode', 'reverse_proxy')
        )
        
        # Run proxy in background thread
        self.proxy.run_in_thread()
        
        await asyncio.sleep(self.config['campaign']['duration'])
        
        await self.stop()
    
    async def stop(self):
        """Stop campaign and cleanup."""
        if self.proxy:
            self.proxy.stop()
        logger.info("Campaign stopped.")
