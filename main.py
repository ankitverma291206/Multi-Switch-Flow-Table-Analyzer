from switch import Switch
from flow_rule import FlowRule
from analyzer import FlowAnalyzer

switch1 = Switch("Switch-1")
switch2 = Switch("Switch-2")

switch1.add_rule(FlowRule(1, "10.0.0.1", "10.0.0.2", "FORWARD", 50))
switch1.add_rule(FlowRule(2, "10.0.0.3", "10.0.0.4", "DROP", 0))

switch2.add_rule(FlowRule(3, "10.0.0.5", "10.0.0.6", "FORWARD", 100))
switch2.add_rule(FlowRule(4, "10.0.0.7", "10.0.0.8", "DROP", 0))

analyzer = FlowAnalyzer()
analyzer.add_switch(switch1)
analyzer.add_switch(switch2)

report = analyzer.analyze()

for switch, details in report.items():
    print(f"\n{switch}")
    print("Active Rules:")
    for rule in details["Active Rules"]:
        print(rule)

    print("Unused Rules:")
    for rule in details["Unused Rules"]:
        print(rule)