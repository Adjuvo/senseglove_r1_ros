"""
Shared pytest fixtures for r1_ros's SG_API-adapter tests.
"""
import pytest

from SG_API import SG_main

from r1_ros.main.r1_manager import R1Manager
from r1_ros.tests.testing import sim_device


@pytest.fixture
def sim_device_id():
    with sim_device(SG_main) as device_id:
        yield device_id


class _StubR1Manager(R1Manager):
    """Stand-in for R1Manager that skips Node.__init__."""

    def __init__(self):
        pass

    def get_clock(self):
        from rclpy.clock import Clock
        return Clock()


@pytest.fixture
def stub_r1_manager():
    return _StubR1Manager()
