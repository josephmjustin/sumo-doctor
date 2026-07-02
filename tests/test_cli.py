from click.testing import CliRunner

from sumo_doctor.cli import main


def test_help_exits_zero():
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0


def test_diagnose_nonexistent_network_exits_nonzero():
    runner = CliRunner()
    result = runner.invoke(main, ["diagnose", "--network", "nonexistent.xml"])
    assert result.exit_code != 0
