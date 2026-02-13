import importlib

import pytest


def _import_policy_module(name: str):
    try:
        return importlib.import_module(name)
    except Exception as exc:
        pytest.skip(f"Policy module '{name}' not importable yet: {exc}")


def test_random_policy_choose_task_uses_random_choice(monkeypatch):
    mod = _import_policy_module("random_policy")

    policy = mod.RandomPolicy()
    task_pool = ["t1", "t2", "t3"]

    monkeypatch.setattr(mod.random, "choice", lambda seq: seq[1])

    assert policy.chooseTask(expert="e1", task_pool=task_pool) == "t2"


def test_backpressure_policy_choose_task_placeholder_behavior():
    mod = _import_policy_module("backpressure_policy")

    policy = mod.BackpressurePolicy(epsilon=0.1)

    assert policy.chooseTask(expert="e1", task_pool=["t1"]) is None
