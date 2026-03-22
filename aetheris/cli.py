"""Command-line interface for Aetheris."""
import click
import asyncio
import logging
from aetheris.core.orchestrator import CampaignOrchestrator
from aetheris.reporting.dashboard import app as dashboard_app

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@click.group()
def cli():
    """Aetheris CLI."""
    pass

@cli.command()
@click.option('--config', '-c', required=True, help='Path to campaign config YAML')
def run(config):
    """Run a phishing campaign."""
    async def main():
        orchestrator = CampaignOrchestrator(config)
        await orchestrator.start()
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Campaign interrupted by user")
    except Exception as e:
        logger.error(f"Campaign failed: {e}")

@cli.command()
@click.option('--port', default=5000, help='Dashboard port')
def dashboard(port):
    """Start monitoring dashboard."""
    dashboard_app.start(port)

if __name__ == '__main__':
    cli()
