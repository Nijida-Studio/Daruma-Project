<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-minitest-global_expectations 1.0.2-1

[Work task #489](https://github.com/Nijida-Studio/Daruma-Project/issues/489)

## Verification summary

Regular native DBS build passed. Full original functional suite (`bundle exec rake`) under Rake 13.4.2 with Minitest 5.26.2 and 6.1.0 passed 1 run/34 assertions and 1 run/36 assertions respectively, 0 failures, errors or skips. Both repeated against the exact staged gem and real dependency versions. No source patches, no altered assertions or test targets. Native Ruby owns all required bundled dependencies; Minitest5 is installed separately for the dual-version test.

## Known errors

None identified in verified functional profiles.

## Acceptance and limitations

### Local migration

Both locally signed binary RPMs were installed and verified on 2027-01-01. Normal trusted signature and transaction checks, RPM verification and database verification passed. Independent Bundler profiles loaded the installed gem and ran the unchanged upstream test with Minitest 5.26.2 (34 assertions) and 6.1.0 (36 assertions): zero failures, errors or skips. No previous package migration required.

### Clean-guest acceptance

Pending clean-guest rebuild/installation and eventual public release.

### Other limitations

The upstream separate coverage task is not part of its original functional CI profile and has not been run; other Ruby interpreters/OS profiles were not tested. Source tag is unsigned; verified exact archive and published SHA evidence, not an independent signer-key verification.
