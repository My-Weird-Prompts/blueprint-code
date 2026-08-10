# BP-5.2 — The My Weird Prompts Blueprint
# Chapter 5
#
# Excerpted from: modal_app/stages/generate_generic.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# ...
_HOOK_REGISTRY: dict = {}


def register_hook(name: str):
    """Decorator to register a pre-script hook function."""
    def decorator(fn):
        _HOOK_REGISTRY[name] = fn
        return fn
    return decorator


def get_hook(name: str):
    """Get a registered hook by name. Returns None if not found."""
    return _HOOK_REGISTRY.get(name)


# ...
_SCRIPT_GEN_REGISTRY: dict = {}


def register_script_generator(name: str):
    """Decorator to register a multi-round script generator."""
    def decorator(fn):
        _SCRIPT_GEN_REGISTRY[name] = fn
        return fn
    return decorator


def get_script_generator(name: str):
    """Get a registered script generator by name."""
    return _SCRIPT_GEN_REGISTRY.get(name)
