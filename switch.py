from flow_rule import FlowRule

class Switch:
    def __init__(self, switch_id):
        self.switch_id = switch_id
        self.flow_table = []

    def add_rule(self, rule):
        self.flow_table.append(rule)

    def display_rules(self):
        return [rule.display() for rule in self.flow_table]

    def active_rules(self):
        return [rule.display() for rule in self.flow_table if rule.is_active()]

    def unused_rules(self):
        return [rule.display() for rule in self.flow_table if not rule.is_active()]