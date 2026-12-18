# -*- coding: utf-8 -*-
"""
ram_cache.py - 執行緒安全的有上限 LRU + TTL 記憶體快取模組
專為 500+ 用戶並發環境設計，避免 Streamlit @st.cache_resource 長期運行發生記憶體洩漏 (OOM)。
"""

from collections import OrderedDict
import threading
import time
from typing import Any, List, Optional


class BoundedTTLCache:
    """
    執行緒安全的有上限 LRU + TTL 快取，相容基礎 dict 介面：
    - 超過 maxsize 時依 LRU (最近最少使用) 自動淘汰最舊條目
    - 超過 ttl (秒) 自動視為過期並清理
    """

    def __init__(self, maxsize: int = 200, ttl: Optional[float] = None):
        if maxsize <= 0:
            raise ValueError("maxsize must be positive")
        self.maxsize = int(maxsize)
        self.ttl = float(ttl) if ttl is not None else None
        self._data: OrderedDict = OrderedDict()
        self._lock = threading.RLock()

    def _now(self) -> float:
        return time.monotonic()

    def _purge_expired_locked(self, now: Optional[float] = None) -> None:
        if self.ttl is None:
            return
        cur = self._now() if now is None else now
        expired_keys = [
            k for k, (expires_at, _) in self._data.items()
            if expires_at is not None and expires_at <= cur
        ]
        for k in expired_keys:
            self._data.pop(k, None)

    def __getitem__(self, key: Any) -> Any:
        with self._lock:
            item = self._data.get(key)
            if item is None:
                raise KeyError(key)
            expires_at, val = item
            if expires_at is not None and expires_at <= self._now():
                self._data.pop(key, None)
                raise KeyError(key)
            self._data.move_to_end(key)
            return val

    def __setitem__(self, key: Any, value: Any) -> None:
        with self._lock:
            now = self._now()
            self._purge_expired_locked(now)
            expires_at = (now + self.ttl) if self.ttl is not None else None
            if key in self._data:
                self._data.move_to_end(key)
            self._data[key] = (expires_at, value)
            while len(self._data) > self.maxsize:
                self._data.popitem(last=False)

    def get(self, key: Any, default: Any = None) -> Any:
        with self._lock:
            try:
                return self[key]
            except KeyError:
                return default

    def __contains__(self, key: Any) -> bool:
        with self._lock:
            item = self._data.get(key)
            if item is None:
                return False
            expires_at, _ = item
            if expires_at is not None and expires_at <= self._now():
                self._data.pop(key, None)
                return False
            return True

    def pop(self, key: Any, *args: Any) -> Any:
        with self._lock:
            if len(args) > 1:
                raise TypeError(f"pop expected at most 2 arguments, got {1 + len(args)}")
            item = self._data.pop(key, None)
            if item is None:
                if args:
                    return args[0]
                raise KeyError(key)
            expires_at, val = item
            if expires_at is not None and expires_at <= self._now():
                if args:
                    return args[0]
                raise KeyError(key)
            return val

    def keys(self) -> List[Any]:
        with self._lock:
            self._purge_expired_locked()
            return list(self._data.keys())

    def clear(self) -> None:
        with self._lock:
            self._data.clear()

    def __len__(self) -> int:
        with self._lock:
            self._purge_expired_locked()
            return len(self._data)


class BoundedTTLSet:
    """
    執行緒安全的有上限 LRU + TTL 集合，用於去重標記（例如每日使用者 profile 同步去重）。
    """

    def __init__(self, maxsize: int = 500, ttl: Optional[float] = None):
        self._cache = BoundedTTLCache(maxsize=maxsize, ttl=ttl)

    def add(self, item: Any) -> None:
        self._cache[item] = True

    def __contains__(self, item: Any) -> bool:
        return item in self._cache

    def discard(self, item: Any) -> None:
        self._cache.pop(item, None)

    def clear(self) -> None:
        self._cache.clear()

    def __len__(self) -> int:
        return len(self._cache)
