import asyncio
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def main() -> None:
    while True:
        logger.info("Worker heartbeat: council playbook monitor idle")
        await asyncio.sleep(60)


if __name__ == "__main__":
    asyncio.run(main())
