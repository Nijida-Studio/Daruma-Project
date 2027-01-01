<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — asciidoctor 2.0.26-1

[Work task #427](https://github.com/Nijida-Studio/Daruma-Project/issues/427)

## Verification summary

2027-01-01. The verified official gem was staged in an isolated directory and activated with native Ruby 4.1.0; initial CLI/mandoc rendering passed for all three actual libzypp manpages. The revised helper removed the redundant cached installer and fresh staging passed: gem activation, HTML and rendered manpage, no `.gem` archive in the binary stage. Original upstream `rake test:all` collection was blocked with missing Nokogiri and Cucumber, before any test assertions ran. **Original regression-suite pass count is not established (no successful complete test run).** Source-only RPM generated twice; five digest checks passed for the revised artifact, unsigned, no binary RPM claimed.

## Known errors

No upstream functional error established. The initial missing-provider errors are acceptance blockers, not a verified runtime fault in Asciidoctor. Native Ruby logged deprecation warnings for `CGI::Util` and `sprintf` alias fallback during the original suite attempt; their functional effect has not been determined and assertions were not reached. No patch or waiver is justified yet.

## Acceptance and limitations

### Local migration

No binary build, signature verification, or RPM installation yet. Fresh cache-free staging used Daruma Ruby, isolated GEM_HOME and staged GEM_PATH plus the native bundled gem directory to load `logger` 1.7.0. A GEM_PATH limited solely to the isolated stage cannot load the separately bundled logger. The RPM should be reinstalled through its package manager rather than rely on `gem pristine`, which may need to download the discarded installer archive again.

### Clean-guest acceptance

Pending [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397). The original regression target is still required. Test providers specified by upstream are concurrent-ruby, cucumber, erubi, haml, minitest, nokogiri, rake, slim, tilt, asciimath, coderay, net-ftp, open-uri-cached and rouge, in the ranges declared in the SPEC. Ruby 4.1 supplies newer minitest and rake than upstream's specified 5.22 and 12.3 series; matching test providers and all transitive dependencies must be resolved separately. Optional coverage/docs and opt-in Python Pygments are not runtime requirements. No test assertions weakened or silently skipped.

### Other limitations

The core is only a package-specific build requirement for libzypp, not a general Virgin build-base dependency. No optional converter or syntax highlighter is bundled as a separate RPM. The gem itself is platform-independent and contains no native compiled code; the native Ruby interpreter provides execution. No public release or clean-guest acceptance yet.
