import subprocess, sys

def test_cli_help():
    p = subprocess.run([sys.executable, '-m', 'mlm.cli', '-h'], capture_output=True, text=True)
    assert p.returncode == 0
    assert 'Movie List Manager' in p.stdout

