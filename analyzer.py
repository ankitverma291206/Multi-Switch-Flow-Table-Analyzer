class FlowAnalyzer:
    def __init__(self):
        self.switches = []

    def add_switch(self, switch):
        self.switches.append(switch)

    def analyze(self):
        result = {}
        for switch in self.switches:
            result[switch.switch_id] = {
                "Active Rules": switch.active_rules(),
                "Unused Rules": switch.unused_rules()
            }
        return result