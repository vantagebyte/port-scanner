from main import system_name

def test_system_name():
    assert system_name(22) == 'ssh'
    
def test_unknown_port():
    assert system_name(65000) == 'unknown'