"""Main entry point for YouTube to TikTok Tool."""

import sys
import os
from pathlib import Path
from config.logger import get_logger
from src.ui.cli import CLIInterface

sys.path.insert(0, str(Path(__file__).resolve().parent))

logger = get_logger()


def main():
    """Main function - start the tool."""
    try:
        logger.info("=" * 60)
        logger.info("🎬 YouTube to TikTok Auto Tool v1.0")
        logger.info("=" * 60)
        
        if "--setup" in sys.argv or "-s" in sys.argv:
            from src.ui.cli import setup_wizard
            setup_wizard()
            return
        
        cli = CLIInterface()
        cli.run()
        
    except KeyboardInterrupt:
        logger.info("\n⏹️  Tool stopped by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
