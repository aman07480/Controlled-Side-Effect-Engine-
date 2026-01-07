# side_effects/executor.py
from importlib import import_module
from side_effects.registry import SIDE_EFFECTS

def execute(effect):
    if not can_execute(effect):
        effect.status = "FAILED"
        effect.save()
        return

    module_path = SIDE_EFFECTS[effect.type]
    module, func = module_path.rsplit(".", 1)

    handler = getattr(import_module(module), func)
    handler(effect.payload)

    effect.status = "DONE"
    effect.save()
