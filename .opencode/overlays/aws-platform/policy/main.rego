package main

deny[msg] {
  some i
  rc := input.resource_changes[i]
  rc.type == "aws_security_group"
  some j
  ingress := rc.change.after.ingress[j]
  ingress.from_port == 22
  ingress.to_port == 22
  some k
  ingress.cidr_blocks[k] == "0.0.0.0/0"
  msg := "Avoid public SSH ingress (22) on AWS security groups."
}

deny[msg] {
  some i
  rc := input.resource_changes[i]
  rc.change.after.tags == null
  msg := sprintf("Resource '%s' is missing tags.", [rc.address])
}
