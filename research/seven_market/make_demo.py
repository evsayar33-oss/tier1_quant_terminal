"""Emit synthetic input for the command-line smoke test."""
import json
from test_seven_market import fixture, execution, bar
from seven_market import card

if __name__ == "__main__":
    packet=fixture("BTC")
    print(json.dumps({"asset":"BTC", "packet":packet,
                      "execution":execution(card("BTC",packet),[bar(4,4,105,130,95,105)])}))
