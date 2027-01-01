<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-hoe 4.7.2-1

[Work task #467](https://github.com/Nijida-Studio/Daruma-Project/issues/467)

## Verification summary

2027-01-01. Original official tag `rake test` and `rake test:isolated` passed in preliminary native verification and the regular DBS build using Ruby4.1.0, Rake13.4.2, Minitest6.1.0, RDoc8.2 and Bundler4.1.4: **38 runs, 140 assertions, 0 failures, 0 errors, 0 skips**, plus all five original files passed isolated, no bad tests. Actual native staged and extracted main-only gem activation, CLI help and new project generation passed, including functional hidden `.autotest.erb`. Two nonempty noarch binaries and one SRPM; all 15 RPM6 digest checks valid; unsigned. Main/doc contain 40+3 unique paths; no shared Ruby directory ownership.

## Known errors

No established functional runtime error. Initial recipe's wrapper check expected native Ruby without the upstream warning option; actual RubyGems wrapper uses the correct Daruma Ruby `-w` shebang. The corrected recipe explicitly validates that flag and the exact 19 library files and eight templates. No source or test correction was required. Generated project templates contain intentional upstream `FIX` placeholders as expected; they are not defective installed source files.

## Acceptance and limitations

### Local migration

Both binary RPMs were locally signed, installed and verified on 2027-01-01. Normal RPM6 signature, digest, transaction, package and database checks passed; installed Ruby activation, expected Rake version and capability resolution passed. The candidate contains source-identical runtime files and templates, RubyGems-installed metadata and a native wrapper with warning flag. The actual extracted main alone creates its isolated template directory and project; optional docs not required. Reinstall via RPM rather than relying on gem pristine, which may need to retrieve the discarded installer.

### Clean-guest acceptance

Pending native clean-guest RPM installation and integration with Minitest5.26.2's original test suite. Verify actual native Ruby and bundled Rake capability, and explicit gem activation. No public release claimed.

### Other limitations

- Original ordinary CI and isolated target complete; optional SimpleCov coverage target and separate documentation/publish tasks were not run. No claim of those results or coverage threshold. Ordinary tests retain all assertions.
- Rake~13.0 is a genuine gem dependency supplied by Ruby4.1; direct owning RPM requirement instead of a fabricated separate RPM capability. Hoe's published development RDoc7..<9 is satisfied by actual installed RDoc8.2. Native Ruby is constrained to 4.1.x because its gem path names that ABI.
- `sow` initializes a user template directory and creates a project; verification used private HOME and destination only. No existing user template/project modified. No upstream source patch, translation or debug package needed.
