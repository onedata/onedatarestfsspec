"""Configuration handling for OnedataRESTFSSpec."""

import os
from typing import Any, Dict, List, Union


def get_onedata_config_from_env() -> (
    Dict[str, Union[str, List[str], bool, float, None]]
):
    """Get Onedata configuration from environment variables.

    Returns
    -------
    dict
        Configuration from environment variables
    """
    onezone_host = os.environ.get("ONEDATA_ONEZONE_HOST")
    token = os.environ.get("ONEDATA_TOKEN")

    timeout_str = os.environ.get("ONEDATA_TIMEOUT", "30")
    timeout = 30.0 if not timeout_str or timeout_str == "" else float(timeout_str)

    providers_str = os.environ.get("ONEDATA_PREFERRED_PROVIDERS")
    providers = (
        providers_str.split(",") if providers_str and providers_str.strip() else None
    )

    verify_ssl_str = os.environ.get("ONEDATA_VERIFY_SSL", "true")
    verify_ssl = (
        verify_ssl_str.lower() in ("true", "1")
        if verify_ssl_str and verify_ssl_str.strip()
        else True
    )

    metrics_enabled_str = os.environ.get("ONEDATA_METRICS_ENABLED", "")
    metrics_enabled = metrics_enabled_str.lower() in ("true", "1")

    return {
        "onezone_host": onezone_host if onezone_host and onezone_host.strip() else None,
        "token": token if token and token.strip() else None,
        "preferred_providers": providers,
        "verify_ssl": verify_ssl,
        "timeout": timeout,
        "metrics_enabled": metrics_enabled,
    }


def merge_config(
    url_config: Dict[str, Any],
    env_config: Dict[str, Any],
    explicit_config: Dict[str, Any],
) -> Dict[str, Any]:
    """Merge configuration from different sources.

    Priority: explicit_config > url_config > env_config

    Parameters
    ----------
    url_config : dict
        Configuration from URL
    env_config : dict
        Configuration from environment
    explicit_config : dict
        Explicitly provided configuration

    Returns
    -------
    dict
        Merged configuration
    """
    config = {}

    # Start with environment config
    for key, value in env_config.items():
        if value is not None:
            config[key] = value

    # Override with URL config
    for key, value in url_config.items():
        if value is not None:
            config[key] = value

    # Override with explicit config
    for key, value in explicit_config.items():
        if value is not None:
            config[key] = value

    return config
