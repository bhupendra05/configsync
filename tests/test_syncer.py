import tempfile, os
from pathlib import Path
from configsync import diff_envs

def test_in_sync():
    a = {"HOST": "localhost", "PORT": "5432"}
    b = {"HOST": "localhost", "PORT": "5432"}
    diff = diff_envs(a, b, print_report=False)
    assert diff.is_synced

def test_missing_key():
    diff = diff_envs({"A": "1", "B": "2"}, {"A": "1"}, print_report=False)
    assert "B" in diff.only_in_a

def test_value_differs():
    diff = diff_envs({"URL": "staging-db"}, {"URL": "prod-db"}, print_report=False)
    assert "URL" in diff.value_differs

def test_env_file(tmp_path):
    f1 = tmp_path / ".env.a"; f1.write_text("X=1\nY=2\n")
    f2 = tmp_path / ".env.b"; f2.write_text("X=1\n")
    diff = diff_envs(f1, f2, print_report=False)
    assert "Y" in diff.only_in_a
