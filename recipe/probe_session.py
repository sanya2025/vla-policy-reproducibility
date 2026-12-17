#!/usr/bin/env python3
"""One empty-query session against a local policy server. Prints a JSON summary."""

from __future__ import annotations

import json
import sys
import time
from typing import Any

import msgpack
import numpy as np
import websocket

_NDARRAY = b'__ndarray__'


def _pack_default(obj: Any) -> Any:
    if isinstance(obj, np.ndarray):
        return {_NDARRAY: True, b'data': obj.tobytes(), b'dtype': str(obj.dtype), b'shape': list(obj.shape)}
    if isinstance(obj, np.generic):
        return obj.item()
    raise TypeError(f'unsupported type {type(obj)}')


def serialise(obj: Any) -> bytes:
    return msgpack.packb(obj, default=_pack_default, use_bin_type=True)


def _unpack_object(obj: Any) -> Any:
    if isinstance(obj, dict):
        if obj.get(_NDARRAY) is True or obj.get('__ndarray__') is True:
            data = obj.get(b'data', obj.get('data'))
            dtype = obj.get(b'dtype', obj.get('dtype'))
            shape = obj.get(b'shape', obj.get('shape'))
            return np.frombuffer(data, dtype=np.dtype(dtype)).reshape(shape)
        return {k.decode() if isinstance(k, bytes) else k: _unpack_object(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_unpack_object(v) for v in obj]
    if isinstance(obj, bytes):
        try:
            return obj.decode()
        except UnicodeDecodeError:
            return obj
    return obj


def deserialise(raw: bytes) -> Any:
    return _unpack_object(msgpack.unpackb(raw, raw=True))


def observation() -> dict[str, Any]:
    image = np.zeros((224, 224, 3), dtype=np.uint8)
    return {
        'robot_state.q': np.zeros(7, dtype=np.float32),
        'grip': 0.0,
        'image.wrist': image,
        'image.exterior': image,
        'task': 'pick up the object',
    }


def command_body(command: Any) -> Any:
    if isinstance(command, dict) and isinstance(command.get('__cmd__'), dict):
        return command['__cmd__']
    return command


def positions_of(step: dict[str, Any]) -> np.ndarray | None:
    command = command_body(step.get('robot_command'))
    if isinstance(command, dict):
        raw = command.get('positions', command.get('pose'))
        if raw is None:
            return None
        return np.asarray(raw, dtype=np.float64).reshape(-1)
    if isinstance(command, (list, np.ndarray)):
        return np.asarray(command, dtype=np.float64).reshape(-1)
    return None


def summarise_reply(reply: Any) -> dict[str, Any]:
    out: dict[str, Any] = {}
    if not isinstance(reply, dict):
        out['reply_type'] = type(reply).__name__
        return out
    if reply.get('status') == 'error' or reply.get('error'):
        out['error'] = str(reply.get('error') or reply)[:500]
        return out
    result = reply.get('result')
    if not isinstance(result, list):
        out['result_type'] = type(result).__name__
        return out
    out['chunk_length'] = len(result)
    rows = []
    finite = True
    grips = []
    command_type = None
    for step in result:
        if not isinstance(step, dict):
            finite = False
            continue
        command = command_body(step.get('robot_command'))
        if isinstance(command, dict) and command_type is None:
            command_type = command.get('type')
        pos = positions_of(step)
        if pos is None or not np.isfinite(pos).all():
            finite = False
            rows.append(None)
        else:
            rows.append(pos)
        grip = step.get('target_grip', step.get('grip'))
        if grip is None:
            finite = False
        else:
            value = float(np.asarray(grip).reshape(-1)[0])
            grips.append(value)
            finite = finite and bool(np.isfinite(value))
    out['command_type'] = command_type
    out['positions_width'] = None if not rows or rows[0] is None else int(rows[0].shape[0])
    out['all_finite'] = finite
    out['grips'] = grips
    if rows and all(row is not None for row in rows):
        stacked = np.stack(rows)
        out['positions'] = stacked.tolist()
    return out


def main() -> None:
    host = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
    token = sys.argv[3] if len(sys.argv) > 3 else 'test'
    warm_n = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    url = f'ws://{host}:{port}/api/v1/session'
    ws = websocket.create_connection(url, header=[f'Authorization: Bearer {token}'], timeout=120)
    ready = None
    deadline = time.time() + 120
    while time.time() < deadline:
        message = deserialise(ws.recv())
        if isinstance(message, dict) and message.get('status') == 'ready':
            ready = message
            break
    if ready is None:
        raise SystemExit('no ready handshake')
    meta = ready.get('meta') or {}
    session_id = ready.get('session_id')
    protocol_version = ready.get('protocol_version')

    def once() -> tuple[float, Any]:
        payload: dict[str, Any] = {'observation': observation()}
        if protocol_version is not None and int(protocol_version) >= 2:
            payload['session_id'] = session_id
        started = time.perf_counter()
        ws.send(serialise(payload), opcode=websocket.ABNF.OPCODE_BINARY)
        reply = deserialise(ws.recv())
        return time.perf_counter() - started, reply

    first_s, first = once()
    warm = []
    for _ in range(warm_n):
        seconds, _reply = once()
        warm.append(seconds)
    ws.close()
    summary = summarise_reply(first)
    report = {
        'session_url': url,
        'policy_query': None,
        'protocol_version': protocol_version,
        'action_fps': meta.get('action_fps'),
        'action_horizon_sec': meta.get('action_horizon_sec'),
        'compress_images': meta.get('compress_images'),
        'first_inference_s': first_s,
        'warm_s': warm,
        'warm_mean_s': float(np.mean(warm)) if warm else None,
        **summary,
    }
    json.dump(report, sys.stdout, indent=2)
    sys.stdout.write('\n')


if __name__ == '__main__':
    main()
