"""Locate sprites relative to the repository, independent of the working directory."""

from pathlib import Path

import pygame

RESOURCES = Path(__file__).resolve().parent.parent / "resources"


def load(name):
    return pygame.image.load(str(RESOURCES / name))
