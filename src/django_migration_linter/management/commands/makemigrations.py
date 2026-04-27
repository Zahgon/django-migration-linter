from __future__ import annotations

import os

from django.conf import settings
from django.core.management import CommandParser
from django.core.management.commands.makemigrations import (
    Command as MakeMigrationsCommand,
)
from django.db.migrations import Migration
from django.db.migrations.questioner import InteractiveMigrationQuestioner
from django.db.migrations.writer import MigrationWriter

from django_migration_linter import MigrationLinter

from ..utils import (
    configure_logging,
    extract_warnings_as_errors_option,
    register_linting_configuration_options,
)


def ask_should_keep_migration() -> bool:
    pass


def default_should_keep_migration():
    pass


class Command(MakeMigrationsCommand):
    help = "Creates new migration(s) for apps and lints them."

    def add_arguments(self, parser: CommandParser) -> None:
        pass

    def handle(self, *app_labels, **options):
        pass

    def write_migration_files(self, changes: dict[str, list[Migration]]) -> None:
        pass

    def delete_migration(self, migration: Migration) -> None:
        pass
