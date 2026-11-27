#Test for the project
import pytest
from project import get_bot_response
from project import history
from project import initialize_engine
def test_initialize_engine():
    engine = initialize_engine()
    assert engine is not None
    assert engine.getProperty('rate') in [150,200]
def test_response():
    assert get_bot_response("define hi") == "The definition of hi is: The word \"hi\" used as a greeting."
    b=get_bot_response("define akjh")
    assert isinstance(b, str)
    assert "Sorry" in b or "Say" in b
    inp=get_bot_response("weather in New York")
    assert isinstance(inp, str)
    assert "weather" in inp.lower() or "sorry" in inp.lower()
    inp=get_bot_response("tell me a joke")
    assert isinstance(inp, str)
    assert "joke" in inp.lower() or "sorry" in inp.lower() 
    r=get_bot_response("How are you?")
    assert isinstance(r, str)
    assert "Please" in r or "Sorry" in r
def test_history():
    assert history("om", "define hi", "yes") == "Conversation saved to chathistory.csv"