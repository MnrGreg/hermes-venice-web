import logging
from . import schemas, tools

logger = logging.getLogger(__name__)

def register(ctx):
    ctx.register_tool(
        name="venice_web_search",
        toolset="venice_web",
        schema=schemas.VENICE_WEB_SEARCH,
        handler=tools.venice_web_search,
    )
    ctx.register_tool(
        name="venice_web_scrape",
        toolset="venice_web",
        schema=schemas.VENICE_WEB_SCRAPE,
        handler=tools.venice_web_scrape,
    )
    logger.info("✅ Venice Web plugin loaded (search + scrape)")
