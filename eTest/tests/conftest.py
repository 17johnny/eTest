import pytest
from env import Env
import logging

@pytest.fixture(scope="session")
def env():
    return Env

@pytest.fixture(scope="session",autouse=True)
def session_setup_teardown():
    logging.info("开始执行session级别的setup")
    #session级的setup，可在下面继续编写setup
    yield
    logging.info("开始执行session级别的teardown")
    #session级的teardown，可在下面继续编写teardown