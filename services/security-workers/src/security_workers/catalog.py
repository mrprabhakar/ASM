from dataclasses import dataclass

from asm_common.queue import JobKind, QueueName


@dataclass(frozen=True)
class WorkerProfile:
    kind: JobKind
    queue: QueueName
    tools: tuple[str, ...]
    passive_only: bool


WORKER_PROFILES: dict[str, WorkerProfile] = {
    "discovery": WorkerProfile(
        kind=JobKind.DISCOVERY,
        queue=QueueName.DISCOVERY,
        tools=("amass", "subfinder", "assetfinder", "ct-logs", "whois", "asn-sources"),
        passive_only=True,
    ),
    "validation": WorkerProfile(
        kind=JobKind.VALIDATION,
        queue=QueueName.VALIDATION,
        tools=("dns", "nmap", "rustscan", "naabu", "httpx"),
        passive_only=False,
    ),
    "osint": WorkerProfile(
        kind=JobKind.OSINT,
        queue=QueueName.OSINT,
        tools=("whois", "securitytrails", "shodan", "censys", "theharvester", "github-search"),
        passive_only=True,
    ),
    "security-assessment": WorkerProfile(
        kind=JobKind.SECURITY_ASSESSMENT,
        queue=QueueName.SECURITY_ASSESSMENT,
        tools=("nuclei", "testssl", "nikto", "nmap-nse", "sslscan", "httpx", "dnsx"),
        passive_only=False,
    ),
    "technology-fingerprinting": WorkerProfile(
        kind=JobKind.TECHNOLOGY_FINGERPRINTING,
        queue=QueueName.TECHNOLOGY_FINGERPRINTING,
        tools=("whatweb", "wappalyzer-patterns", "wafw00f"),
        passive_only=False,
    ),
    "cloud-exposure": WorkerProfile(
        kind=JobKind.CLOUD_EXPOSURE,
        queue=QueueName.CLOUD_EXPOSURE,
        tools=("aws-s3", "azure-blob", "gcp-bucket"),
        passive_only=False,
    ),
}

