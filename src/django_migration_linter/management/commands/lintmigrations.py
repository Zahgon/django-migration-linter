from __future__ import annotations

import configparser
import itertools
import os
import sys
from importlib import import_module
from typing import Any, Callable

import toml
from django.conf import settings
from django.core.management.base import BaseCommand, CommandParser

from ...constants import __version__
from ...migration_linter import MessageType, MigrationLinter
from ..utils import (
    configure_logging,
    extract_warnings_as_errors_option,
    register_linting_configuration_options,
)

CONFIG_NAME = "django_migration_linter"
PYPROJECT_TOML = "pyproject.toml"
DEFAULT_CONFIG_FILES = (
    f".{CONFIG_NAME}.cfg",
    "setup.cfg",
    "tox.ini",
)


class Command(BaseCommand):
    help = "Lint your migrations"

    def add_arguments(self, parser: CommandParser) -> None:
        pass

    def handle(self, *args, **options):
        pass

    @staticmethod
    def read_django_settings(options: dict[str, Any]) -> dict[str, Any]:
        pass

    @staticmethod
    def read_config_file(options: dict[str, Any]) -> dict[str, Any]:
        pass

    @staticmethod
    def read_toml_file(options: dict[str, Any]) -> dict[str, Any]:
        pass

    def get_version(self) -> str:
        pass
