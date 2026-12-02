"""
Tracks which SG_API release r1_ros has been validated against.
"""
from r1_ros.tests.testing import get_installed_sg_api_version

SUPPORTED_SG_API_VERSION = "Release/v0.1.3"


def is_sg_api_version_supported() -> bool:
    """True if the installed SG_API version matches the pinned version."""
    return get_installed_sg_api_version() == SUPPORTED_SG_API_VERSION
