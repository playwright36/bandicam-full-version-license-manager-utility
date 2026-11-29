# -*- coding: utf-8 -*-
"""Bandicam Full Version Pro Edition (v3.6.8) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "Bandicam Full Version Pro Edition"
    version: str = "v3.6.8"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
