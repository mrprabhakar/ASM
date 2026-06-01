import os
import time

import structlog

from asm_common.config import get_settings
from asm_common.queue import dequeue_job
from security_workers.catalog import WORKER_PROFILES
from security_workers.runner import WorkerRunner

logger = structlog.get_logger("security_worker")


def main() -> None:
    settings = get_settings()
    worker_name = os.getenv("WORKER_NAME", "validation")
    profile = WORKER_PROFILES[worker_name]
    allowlist = [item.strip() for item in settings.assessment_allowlist.split(",") if item.strip()]
    runner = WorkerRunner(profile, allowlist, settings.assessment_rate_limit_seconds)

    logger.info(
        "worker_started",
        worker=worker_name,
        queue=profile.queue.value,
        tools=profile.tools,
        passive_only=profile.passive_only,
    )
    while True:
        message = dequeue_job(profile.queue)
        if message is None:
            time.sleep(1)
            continue
        result = runner.process(message)
        logger.info("job_processed", worker=worker_name, job_id=message.job_id, result=result)


if __name__ == "__main__":
    main()

