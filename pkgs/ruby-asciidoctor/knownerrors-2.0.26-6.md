<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-asciidoctor 2.0.26-6

[Work task #511](https://github.com/Nijida-Studio/Daruma-Project/issues/511)

## Verification summary

2027-01-01. The unchanged original suite passed twice under native Ruby 4.1 with the modern private provider graph (2,766 tests, 5,687 assertions; 58 scenarios, 180 steps; zero failures, errors or skips). The second pass used the R6 source-derived offline bundle. Source RPM built, all five unsigned digest checks passed.

## Known errors

No runtime error was established. Nonfatal Ruby warnings about CGI::Util, Object fallback for sprintf, and Temple loading Prism were observed. Initial private Nokogiri compilation selected older Apple SDK headers and inherited Homebrew flags; rebuilding with explicit Daruma libxml2 2.15.4 headers and libxslt 1.1.45 succeeded with matching compiled/loaded versions and native linkage. No tests or functional assertions were suppressed.

## Acceptance and limitations

### Local migration

No binary RPM, signature or installation. Test providers were staged only in private gem directories; their individual original suites and native RPM packaging remain separately required.

### Clean-guest acceptance

Pending [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) and [#444](https://github.com/Nijida-Studio/Daruma-Project/issues/444). Normal RPM build correctly rejects unresolved direct BuildRequires: asciimath, coderay, concurrent-ruby, cucumber, erubi >=1.13.1, haml, nokogiri, open-uri-cached, rouge, slim and tilt. Transitive providers also require native package acceptance.

### Other limitations

No public release. The unchanged original published gem remains the runtime staging input; isolated compatibility evidence is not final build or installation acceptance.
