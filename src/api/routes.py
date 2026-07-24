# src/api/routes.py
# HIX AI APP — API Route Registry & Dispatcher

import json
import logging
from typing import Dict, Callable, Any

logger = logging.getLogger(__name__)


class RouteRegistry:
    def __init__(self, definition_path: str = "config/api_routes_definition.json"):
        self.routes: Dict[str, Dict] = {}
        self.handlers: Dict[str, Callable] = {}
        self._load_definition(definition_path)

    def _load_definition(self, path: str):
        try:
            with open(path, "r") as f:
                data = json.load(f)
            for r in data.get("routes", []):
                self.routes[r["id"]] = {**r, "active": True}
            logger.info(f"Loaded {len(self.routes)} route definitions")
        except FileNotFoundError:
            logger.warning("Route definition file not found")

    def register(self, route_id: str, handler: Callable):
        if route_id in self.routes:
            self.handlers[route_id] = handler
            self.routes[route_id]["handler"] = handler.__name__

    def dispatch(self, route_id: str, payload: Any = None) -> Dict:
        if route_id not in self.routes:
            return {"status": "error", "error": f"Route {route_id} not found"}
        route = self.routes[route_id]
        if not route.get("active"):
            return {"status": "error", "error": f"Route {route_id} inactive"}
        handler = self.handlers.get(route_id)
        if handler:
            try:
                result = handler(payload) if payload is not None else handler()
                return {"status": "ok", "route": route_id, "result": result}
            except Exception as e:
                logger.error(f"Route {route_id} handler error: {e}")
                return {"status": "error", "route": route_id, "error": str(e)}
        return {"status": "ok", "route": route_id,
                "method": route.get("method"),
                "endpoint": route.get("endpoint"),
                "description": route.get("description")}

    def status_all(self) -> Dict:
        return {rid: {k: v for k, v in r.items() if k != "handler"}
                for rid, r in self.routes.items()}

    def active_count(self) -> int:
        return sum(1 for r in self.routes.values() if r.get("active"))
