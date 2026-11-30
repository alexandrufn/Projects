"""Plain-language 'why does this matter' text for every signal the analyzer can raise."""

# (substring of the signal text, lower-case) -> explanation. First match wins, so specific entries come first.
EXPLANATIONS = (
    ("listed in a known-", "The exact URL appears in a public threat feed (OpenPhish / URLhaus), so other analysts have already seen it used in real attacks. This is the strongest evidence the tool can have."),
    ("serves other urls listed", "Other URLs on this same host are in a threat feed. The host is probably compromised or attacker-owned, so even a new path on it deserves suspicion."),
    ("virustotal threat label", "The family or label that antivirus engines gave this file. Useful for looking up how the malware behaves and how to clean it up."),
    ("virustotal has no record", "VirusTotal has never seen this item. That is not proof it is safe: brand-new attack pages are often unknown. The item was not submitted for scanning."),
    ("virustotal: 0 of", "None of the antivirus and URL-scanning engines on VirusTotal flag this item. That is reassuring, but very new attacks can be missed."),
    ("virustotal: ", "VirusTotal combines dozens of antivirus and URL-scanning engines. Several engines agreeing that the item is bad is far stronger evidence than any single heuristic in this tool."),
    ("payload sha256", "A fingerprint of the file this URL serves. It was read from VirusTotal, so nothing was downloaded here. Search it in reports, blogs or a sandbox to learn what the file does."),
    ("clickfix", "The page tells visitors to press Win+R and paste a command. That makes the user run attacker code by hand and bypasses browser protections. A very common current infection trick."),
    ("cryptocurrency-miner", "The page loads a known coin-mining script that would use your CPU and power for the attacker's profit."),
    ("disguised as a web page", "The server labelled the answer as a web page but the first bytes are really a program or archive. Attackers do this to slip malware past simple filters. The rest was never downloaded."),
    ("file download", "Opening this link makes the browser save a file instead of showing a page. Unexpected downloads are the usual way malware is delivered. The file was not read or saved here."),
    ("points to an executable", "The address ends in a program or script type (.exe, .js, .iso, .lnk ...). Legitimate sites rarely send these to ordinary visitors, but malware campaigns do it constantly."),
    ("points to an archive", "The link leads to a compressed archive. Attackers pack malware in ZIP/RAR files to hide it from mail and web filters, so treat unexpected archives with care."),
    ("hidden iframe", "A page-within-a-page that visitors cannot see. It is a classic way to load exploit code or a second malicious site silently while the visitor sees something harmless."),
    ("obfuscated javascript", "The page's script is deliberately scrambled with eval/atob/unescape calls. Honest sites seldom hide their code; malware and phishing kits do, to evade scanners."),
    ("hex-escaped", "Long strings written as escape codes make the script unreadable on purpose, a common trick to hide malicious payloads from scanners."),
    ("posts credentials to a different domain", "The login form sends whatever you type to another website than the one you see. That is exactly how phishing pages steal passwords."),
    ("password field", "The page asks for a password. That is normal on real login pages, so it is only a hint, but together with other signals it points to credential theft."),
    ("submits over plain http", "Credentials would travel unencrypted. Real banks and mail providers use HTTPS, so this is unusual and also unsafe for the visitor."),
    ("payment card", "The page has input fields for card numbers, CVV or IBAN. Fake shops and 'payment update' pages use these to steal financial details."),
    ("page title mentions", "The page presents itself as a well-known brand, yet the domain does not belong to that brand. Impersonating trusted names is the core of phishing."),
    ("lookalike", "The domain is spelled almost like a famous brand (a swapped letter, or a digit instead of a letter). Victims glance at the address and believe it is genuine."),
    ("used in domain", "A famous brand name is inside the domain, but the registered domain belongs to someone else (for example brand-secure-login.xyz). It borrows the brand's credibility."),
    ("appears in url path", "A brand name appears in the path of an unrelated site. Phishers copy brand names into paths to make a link look official."),
    ("fake security-alert", "Scare messages claiming the computer is infected, with a phone number or button. These scams push people to install remote-access tools or pay for fake support."),
    ("account-suspension", "Urgent wording about suspended accounts or identity verification. Pressure to act immediately is a staple of phishing."),
    ("right-click disabled", "Blocking right-click and 'view source' stops visitors and researchers from inspecting the page. Legitimate sites have little reason to do it."),
    ("meta-refresh", "The page quietly forwards the browser to another domain. Redirect hops are used to hide the final malicious destination from scanners."),
    ("raw ip address", "Real services use domain names. A bare IP address is typical of throwaway servers, malware command hosts and phishing pages that never bothered to register a domain."),
    ("obfuscated numeric ip", "The address is written as a long decimal or hex number that browsers still resolve to an IP. The only reason to do this is to disguise the destination."),
    ("prefix makes the url look", "Text that looks like a trusted website sits before the @ sign, but the browser actually visits whatever comes after it. This is a deliberate disguise."),
    ("'user@' in url", "Everything before the @ is ignored by the browser; only the part after it is the real host. Attackers put a trusted-looking name first to fool a quick glance."),
    ("punycode", "Internationalised domains can use look-alike characters from other alphabets (an 'а' that is not an 'a'). Attackers register them to impersonate real brands."),
    ("random-looking", "The domain looks machine-generated. Malware often creates many random domains so its controllers are hard to block."),
    ("high-abuse tld", "Some cheap domain endings are heavily used by scammers and malware because registration is nearly free and rarely policed. The ending alone is not proof, only a nudge."),
    ("link shortener", "Shorteners hide the real destination, so the link could lead anywhere. The tool follows the redirect and judges the landing page too."),
    ("registered only", "Phishing and malware sites are usually set up days before an attack and abandoned soon after. A brand-new domain is therefore a meaningful risk factor."),
    ("domain registered", "Phishing and malware sites are usually set up days before an attack and abandoned soon after. A very recent registration is a meaningful risk factor."),
    ("domain is young", "Domains younger than three months are over-represented in abuse. It is a mild hint rather than proof."),
    ("domain is established", "A domain that has existed for years is less likely to be a throwaway attack site, so this lowers the score slightly."),
    ("does not resolve", "The name has no DNS record right now: the site may be taken down, not yet live, or mistyped. Nothing could be checked, so treat the result as incomplete."),
    ("self-signed", "The site's HTTPS certificate was issued by the site itself rather than a trusted authority, so the padlock proves nothing. Legitimate public sites do not do this."),
    ("expired certificate", "The HTTPS certificate is out of date. Neglected or abandoned sites, including hijacked ones, often look like this."),
    ("does not match the host", "The certificate was issued for a different website name, which can mean impersonation or a misconfigured, untrustworthy server."),
    ("issuer not in this pc", "This computer does not know the authority that signed the certificate. That is usually a gap in the local trust store or a corporate proxy, not an attack, so it carries almost no weight."),
    ("certificate not trusted", "A browser would show a certificate warning for this site, so its encryption cannot be relied on."),
    ("issued only", "The HTTPS certificate was created within the last few days. Attack sites often get one right before launch, although many legitimate new sites do too."),
    ("redirects before", "The link bounces through several addresses before landing. Long chains are used to hide the real destination and dodge blocklists."),
    ("redirect loop", "The redirects never settle on a page. Broken or deliberately evasive redirect logic is typical of traffic-distribution systems used by scams."),
    ("redirects to another domain", "The link ends up on a different site than it started on. Combined with other signals, that suggests the first address is only a disguise."),
    ("redirect lands on a well-known", "The redirect ends on a major trusted service, which lowers the score a little."),
    ("private/internal address", "The name points to a private network address. The tool refuses to connect there, so a hostile link cannot probe your internal network."),
    ("non-standard port", "Normal websites use ports 80 or 443. An unusual port often means a quick-and-dirty server set up for an attack."),
    ("long url", "Very long addresses can bury the real host or hide tracking and payload data in the query string."),
    ("nested subdomains", "Many dot-separated parts push the real domain to the end, where people do not look. Example: login.bank.com.attacker.top."),
    ("several hyphens", "Domains stuffed with hyphens (secure-account-verify-login...) are a common phishing pattern imitating official wording."),
    ("many digits", "Digits mixed into a domain name are common in disposable or generated addresses."),
    ("login-style keywords over plain http", "The address mentions login or account words but is not encrypted. Real login pages are served over HTTPS."),
    ("sensitive keywords", "Words such as login, verify, secure or password in the address are typical bait. Real sites use them too, so they matter mostly when combined with other signals."),
    ("keyword '", "A login or account word in the address. Common on real sites and harmless on its own, so it carries little weight."),
    ("percent-encoded", "Heavy URL-encoding can hide what the address really contains from quick inspection and from simple filters."),
    ("another url embedded", "A second web address inside the first often means an open redirect or a lure that forwards you elsewhere."),
    ("malformed url", "The address is not built correctly, which is typical of sloppy lures or attempts to confuse parsers."),
    ("well-known legitimate", "This domain is on the built-in list of major trusted services, which lowers the score. A trusted domain can still host a compromised page, so check the exact path."),
    ("body deliberately not read", "The URL looks like a file (program or archive), so the tool did not read the response at all. It judged the address and reputation only."),
    ("page could not be fetched", "The tool could not read the page: the site may be offline, may block automated visits, or your network may require a proxy. The verdict is based on the address and reputation only, so treat it as less certain."),
    ("not a valid http", "The input could not be understood as a web address or file hash, so nothing was checked."),
    ("file hashes need", "Looking up a file hash requires a VirusTotal API key. Enter one, tick the VirusTotal box and run again."),
    ("analysis error", "Something went wrong while checking this item, so the result is not reliable. Try again or check the item manually."),
    ("quota exceeded", "VirusTotal limits how many lookups a key may do. Wait a while or lower the requests-per-minute setting."),
    ("rejected the api key", "VirusTotal did not accept the API key. Check it was copied completely."),
    ("response is a", "The server answered with a non-page file type such as an image or PDF, not a web page."),
    ("http ", "The server answered with an error status, so there may be no real content behind the link."),
)

FALLBACK = ("This is one of the checks that contributes to the risk score. "
            "Select the row to see every signal together with its weight.")
CLEAN = ("No red flags found in the URL structure, reputation lookups or page content. "
         "Still be careful with links you did not expect.")


def explain(signal_text):
    """Plain-language 'why this matters' for one signal."""
    t = (signal_text or "").lower()
    for key, why in EXPLANATIONS:
        if key in t:
            return why
    return FALLBACK


def missing(signal_texts):
    """Helper for tests: signal texts that only get the generic fallback."""
    return [s for s in signal_texts if explain(s) == FALLBACK]
