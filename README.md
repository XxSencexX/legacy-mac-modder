# Legacy Mac Modder

Legacy Mac Modder is a tiny, dependency-free Python utility for MacBook and iMac models from roughly 2004–2011. It detects the installed macOS/OS X version, prints a compatibility recommendation for Safari and Discord, and opens the relevant official download or web URL.

It is intentionally conservative: it does not bypass code signing, replace system frameworks, or bundle proprietary software. “Modding” here means making an informed, reversible compatibility setup for an older Mac.

## Quick start

On macOS:

```sh
python3 legacy_mac_modder.py
python3 legacy_mac_modder.py open-safari
python3 legacy_mac_modder.py open-discord
```

To preview a different machine from any OS:

```sh
python3 legacy_mac_modder.py --macos-version 10.11 status
python3 legacy_mac_modder.py --macos-version 10.14 json
```

## Compatibility notes

The catalog uses Apple documentation for Safari 5.1.10 on OS X 10.6.8 and Safari 9.1.3 on OS X 10.10.5/10.11.6. Discord's current desktop requirements are newer than this hardware generation, so the app only lists the last known Discord builds for High Sierra/Mojave and Catalina and warns that they are unsupported. On older systems it recommends Discord Web instead.

Old operating systems and browsers are unsafe for general web use. Keep the Mac offline or use it only for trusted, low-risk tasks when possible. Verify downloads and back up first.

## Development

No third-party dependencies are required. Run the smoke test:

```sh
python3 -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).

