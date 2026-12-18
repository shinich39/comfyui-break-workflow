"""
@author: shinich39
@title: comfyui-break-workflow
@nickname: comfyui-break-workflow
@version: 1.0.2
@description: Break the execution, save the incompleted image then continue later.
"""

import json
from aiohttp import web
from server import PromptServer

from .nodes import *

_LOG_PREFIX = "comfyui-break-workflow"


@PromptServer.instance.routes.post("/shinich39/comfyui-break-workflow/log")
async def _log_to_python(request):
    try:
        payload = json.loads(await request.text())
    except (UnicodeDecodeError, ValueError):
        return web.Response(status=400)

    if not isinstance(payload, dict) or payload.get("level") not in {"log", "info", "debug", "warn", "error", "trace"}:
        return web.Response(status=400)

    message = str(payload.get("message", ""))[:131072]
    level = payload["level"].upper()
    prefix = f"[{_LOG_PREFIX}]"
    lines = message.splitlines() or [""]
    lines = [line[len(prefix):].lstrip() if line.startswith(prefix) else line for line in lines]
    print("\n".join(f"{prefix}[{level}] {line}" for line in lines), flush=True)
    return web.Response(status=204)

NODE_CLASS_MAPPINGS = {
  "BreakWorkflow": BreakWorkflow,
}

NODE_DISPLAY_NAME_MAPPINGS = {
  "BreakWorkflow": "Break",
}

WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
