<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-net-ftp 0.3.9-1

[Work task #460](https://github.com/Nijida-Studio/Daruma-Project/issues/460)

## Verification summary

2027-01-01. Original official tag `bundle exec rake test` completed in preliminary native verification and regular DBS after only declaring already-installed bundled `ostruct` in a separate test Gemfile. Native Ruby 4.1.0, net-protocol 0.4.0, time 0.5.0, OpenSSL 4.1.0, Rake 13.4.2, Test::Unit 3.8.0, Bundler 4.1.4, ostruct 0.6.3: **85 tests, 491 assertions, 0 failures, 0 errors, 0 pendings, 0 omissions, 0 notifications**. Actual native staged and extracted gem activation and ordinary local FTP NOOP/QUIT passed. One noarch binary and one SRPM; all ten RPM6 digest checks valid; unsigned. Eleven explicit unique package paths, no shared Ruby directory ownership.

## Known errors

No established functional runtime error. The initial upstream test manifest omitted the already-installed `ostruct` test prerequisite for Ruby 4, resolved with extra declaration in a separate local test manifest. Initial packaging also exposed RubyGems explicit `--install-dir` excluding installed default gem providers; fixed by guarding private GEM_HOME, without reducing dependency checks. Both are described in [patches.md](patches.md). Original full suite passes after these harness/packaging corrections. The native OpenSSL library logged `OpenSSL::SSL::SSLSocket#stop` deprecation warnings during the original loopback FTPS fixtures. No assertion failed or was weakened, and no upstream change is claimed.

## Acceptance and limitations

### Local migration

The binary RPM was locally signed, installed and verified on 2027-01-01. Normal RPM6 signature, digest, transaction, package and database checks passed; installed Ruby activation, expected bundled dependencies and capability resolution passed. The candidate contains source-identical runtime library, original license and README, and RubyGems-generated installed gemspec; the original gem installer remains solely in Source1 of the SRPM. Actual isolated extracted activation and ordinary local loopback FTP passed. Reinstall via RPM rather than relying on gem pristine, which may need to retrieve the discarded installer.

### Clean-guest acceptance

Pending native clean-guest RPM installation and integration with Asciidoctor's original suite. Verify actual runtime capability resolution, native Ruby's default net-protocol/time and OpenSSL implementation, and local FTP/FTPS test fixtures. No public release claimed.

### Other limitations

The test servers use ordinary loopback fixtures, not external network targets or production service connections. Separate RPM capabilities for bundled net-protocol/time are not currently published by the Ruby RPM, so the real owning Ruby RPM is the direct requirement; the gem dependency metadata is preserved. Native Ruby is constrained to 4.1.x because its gem installation path names that ABI. No unnecessary standalone command, optional translation, debug or doc subpackage is emitted.
