"""Configuration module for UnQBot."""

from unqbot.config.loader import get_config_path, load_config
from unqbot.config.schema import Config

__all__ = ["Config", "load_config", "get_config_path"]
