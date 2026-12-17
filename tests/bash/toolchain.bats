#!/usr/bin/env bats

@test "Bash 5 or newer is available" {
  [ "${BASH_VERSINFO[0]}" -ge 5 ]
}

@test "ShellCheck is installed" {
  run shellcheck --version
  [ "$status" -eq 0 ]
}

@test "shfmt is installed" {
  run shfmt --version
  [ "$status" -eq 0 ]
}
