from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VOLUME = ROOT / "data/bitget_xau_xag_volume_raw_20260228T073000Z.csv"


def test_archived_market_observations_regenerate_the_actual_volume_chart(tmp_path):
    report = tmp_path / "volume.html"
    subprocess.run([
        sys.executable, str(ROOT / "local_volume_report.py"), str(VOLUME), str(report),
    ], cwd=ROOT, check=True, timeout=45)
    content = report.read_text()
    assert "XAUUSDT Perp Volume" in content
    assert "XAGUSDT Perp Volume" in content
    assert "Bitget Minutely USDT Volume" in content
    assert "Traditional markets closed" in content
