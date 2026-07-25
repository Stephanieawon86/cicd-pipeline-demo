import app

def test_main_runs(capsys):
    app.main()
    captured = capsys.readouterr()
    assert "Hello, World" in captured.out
