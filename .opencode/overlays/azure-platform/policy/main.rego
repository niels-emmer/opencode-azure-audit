package main

deny[msg] {
  some i
  rc := input.resource_changes[i]
  rc.type == "azurerm_network_security_group"
  some j
  rule := rc.change.after.security_rule[j]
  rule.direction == "Inbound"
  rule.access == "Allow"
  rule.destination_port_range == "22"
  msg := "Avoid inbound SSH (22) allow rules in Azure NSGs."
}

deny[msg] {
  some i
  rc := input.resource_changes[i]
  rc.change.after.tags == null
  msg := sprintf("Resource '%s' is missing tags.", [rc.address])
}
