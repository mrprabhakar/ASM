from neo4j import GraphDatabase

from asm_common.config import get_settings


def get_neo4j_driver():
    settings = get_settings()
    return GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    )


def neo4j_healthcheck() -> bool:
    with get_neo4j_driver() as driver:
        driver.verify_connectivity()
    return True

