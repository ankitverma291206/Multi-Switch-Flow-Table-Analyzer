class FlowRule:
    def __init__(self, rule_id, source, destination, action, packet_count=0):
        self.rule_id = rule_id
        self.source = source
        self.destination = destination
        self.action = action
        self.packet_count = packet_count

    def is_active(self):
        return self.packet_count > 0

    def display(self):
        status = "Active" if self.is_active() else "Unused"
        return {
            "Rule ID": self.rule_id,
            "Source": self.source,
            "Destination": self.destination,
            "Action": self.action,
            "Packet Count": self.packet_count,
            "Status": status
        }