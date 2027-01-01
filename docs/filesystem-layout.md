# Daruma filesystem layout

## Graphical application launchers

Expose Daruma graphical applications through individual native macOS `.app` launchers in `/Applications/Daruma/`. Daruma's shared skeleton package should own the common folder; each graphical application's RPM owns only its own launcher bundle. Command-line tools remain accessible through the normal Daruma command paths. Do not create launchers for purely command-line programs.

Each Daruma launcher has a valid `Contents/Info.plist`, application type (`CFBundlePackageType=APPL`), a unique stable bundle identifier, display name, version, native executable, suitable icon and the best matching Apple `LSApplicationCategoryType` value. Localize launcher names/resources in English, German and Japanese where appropriate. Use [Apple's documented application categories](https://developer.apple.com/documentation/bundleresources/information-property-list/lsapplicationcategorytype), not invented category identifiers. The category declares app metadata; confirm actual Spotlight behavior rather than assuming it creates a Daruma category or folder.

Use a small native launch implementation. Where upstream provides a macOS application bundle, preserve it and its resource/signature structure; the Daruma launcher opens the installed target without modifying an upstream-signed bundle. Use an explicit package-owned target path and normal macOS launch services. Do not use a privileged launcher or hide additional installations. Avoid duplicate app presentation; verify that the intended launcher appears and launches correctly in Finder/Spotlight, that the target behaves normally, and that update and removal clean up only the owning RPM's launcher.

The Daruma launcher is a package integration artifact, not an upstream source patch. Where software already supports macOS but lacks suitable native bundle integration, consider offering a generic improvement upstream. Keep Daruma-specific directories and launcher policy local. The first practical integration test is the native GUI Emacs package, followed by other graphical packages; no launcher or folder has been installed merely by documenting this convention.
