# Documentation claim audit

Static, offline inspection of documentation and Python source for Croatian personal identification number (OIB) claims. Findings are heuristics and require human review.

```
oib-validation-claim-audit
documented-oib-validation-claim-false
documented-no-oib-validation-claim-false
```

## Usage

```sh
oib-validation-claim-audit audit . --json
python3 -m oib_validation_claim_audit --version
```

Use `--ignore` repeatedly to exclude path prefixes. Findings return exit status 2 at the selected threshold; errors return 1.

## Differentiation

  - checking whether input is checked at all (the generic validation family)
  - checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
  - checking whether a version string is a well-formed semantic version (the semver-validation family)
  - checking whether a hardware address string is well-formed (the MAC-address-validation family)
  - checking whether a business identifier code string is well-formed (the BIC-validation family)
  - checking whether a cron-expression string is well-formed (the cron-expression-validation family)
  - turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
  - checking whether anything runs on a schedule (the scheduled-execution family)
  - checking whether a date string is well-formed (the date-validation family)
  - checking whether a call times out (the timeout family)
  - checking whether a payment is processed (the payment-processing family)
  - reading a card number out of a document (the credit-card-extraction family)
  - checking whether a user is authenticated (the auth family)
  - hashing a password (the password-hashing family)
  - generating a password (the password-generation family)
  - encrypting a PDF (the PDF-encryption family)
  - sending an email (the email-sending family)
  - sending a text message (the SMS-sending family)
  - reading data out of a document (the document-extraction family)
  - scanning a barcode (the barcode-scanning family)
  - checking whether a password is strong (the password-strength family)
  - checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
  - checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
  - checking whether a domain name is well-formed (the domain-validation family)
  - checking whether a web address is well-formed (the URL-validation family)
  - checking whether an IP address is well-formed (the IP-validation family)
  - parsing JSON (the JSON-parsing family)
  - matching a regular expression (the regex family)
  - parsing a URL (the URL-parsing family)
  - fetching a URL (the URL-fetching family)
  - resolving a domain name (the DNS family)
  - generating a barcode (the barcode-generation family)
  - reading an account number out of a document (the account-extraction family)
  - reading a vehicle identification number out of a document (the VIN-extraction family)
  - decoding a vehicle identification number (the VIN-decoding family)
  - looking up a vehicle identification number's history (the VIN-history-lookup family)
  - checking whether a hex color string is well-formed (the hex-color-validation family)
  - checking whether a chemical registry number string is well-formed (the CASRN-validation family)
  - checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an OIB)
  - checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an OIB)
  - looking up a securities identifier's record (the ISIN-record-query family)
  - reading a securities identifier out of a document (the ISIN-extraction family)
  - checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an OIB)
  - checking whether a device identifier string is well-formed (the IMEI-validation family)
  - checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
  - checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
  - checking whether a music number string is well-formed (the ISMN-validation family)
  - checking whether an audiovisual number string is well-formed (the ISAN-validation family)
  - checking whether a release identifier string is well-formed (the GRid-validation family)
  - checking whether a serial number string is well-formed (the generic-serial-number family)
  - checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
  - looking up a financial instrument identifier's record (the FIGI-record-query family)
  - reading a financial instrument identifier out of a document (the FIGI-extraction family)
  - checking whether a recording code string is well-formed (the ISRC-validation family)
  - checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
  - checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
  - checking whether a Tron address string is well-formed (the Tron-address-validation family)
  - checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
  - checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
  - checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
  - checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
  - checking whether a private key string is well-formed (the private-key-validation family)
  - looking up a balance or transactions on a block explorer (the block-explorer family)
  - generating an address (the address-generation family)
  - reading an address out of a document (the address-extraction family)
  - confirming receipt of a payment (the payment-receipt family)
  - reading a spreadsheet (the spreadsheet-reading family)
  - generating a spreadsheet (the spreadsheet-generation family)
  - reading a Word document (the Word-reading family)
  - generating a Word document (the Word-generation family)
  - reading a presentation (the presentation-reading family)
  - generating a presentation (the presentation-generation family)
  - extracting text from a PDF (the PDF-extraction family)
  - generating a PDF (the PDF-generation family)
  - merging PDFs (the PDF-merging family)
  - splitting a PDF (the PDF-splitting family)
  - rotating a PDF (the PDF-rotation family)
  - filling a PDF form (the PDF-form-filling family)
  - watermarking a PDF (the PDF-watermarking family)
  - redacting a PDF (the PDF-redaction family)
  - compressing a PDF (the PDF-compression family)
  - annotating a PDF (the PDF-annotation family)
  - checking whether a container number string is well-formed (the container-number-validation family)
  - checking whether a ship number string is well-formed (the IMO-validation family)
  - checking whether a subscriber identity string is well-formed (the IMSI-validation family)
  - checking whether a tax identifier string is well-formed (the VATIN-validation family)
  - checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
  - checking whether a classification string is well-formed (the classification-validation family)
  - checking whether a six-character classification string is well-formed (the CFI-validation family)
  - checking whether a string is a well-formed digital object identifier string (the doi family)
  - checking whether a string is a well-formed handle-system string (the handle family)
  - checking whether a string is a well-formed archival resource key (the ark family)
  - checking whether a string is a well-formed preprint identifier string (the arxiv family)
  - checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit OIB without judging anything about it)
  - checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
  - checking whether a string is a well-formed researcher identifier string (the orcid family)
  - checking whether a serial number passes the ISSN check digit (the issn family)
  - checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
  - checking whether a URL is well-formed (the url family)
  - checking whether a string is a well-formed ror string (the ror family)
  - checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
  - checking whether a string is a well-formed wikidata identifier string (the wikidata family)
  - checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches only a 9- or 10-digit prefix of an 11-digit OIB, never the whole string)
  - checking whether a string is a well-formed software-heritage string (the swh family)
  - checking whether a string is a well-formed openalex identifier string (the openalex family)
  - checking whether a string is a well-formed name identifier string (the isni family)
  - checking whether a library identifier string is well-formed (the isil family)
  - checking whether a string is a well-formed text-content string (the istc family)
  - checking whether a string is a well-formed science-resource string (the cstr family)
  - checking whether a string is a well-formed research-resource string (the rrid family)
  - checking whether a string is a well-formed uniform resource name string (the urn family)
  - checking whether a string is a well-formed life science identifier string (the lsid family)
  - checking whether a string is a well-formed ads bibliographic code string (the ads family)
  - checking whether a string is a well-formed ascl identifier string (the ascl family)
  - checking whether a string is a well-formed sha-1 digest string (the sha1 family)
  - checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
  - checking whether a barcode number string is well-formed (the ean family)
  - checking whether a barcode number string is well-formed (the gtin family)
  - checking whether a card number is well-formed (the credit-card family)
  - checking whether an email address is well-formed (the email family)
  - checking whether a phone number is well-formed (the phone family)
  - checking whether a universally unique identifier string is well-formed (the uuid family)
  - checking whether a string is a well-formed six-letter classification string (the cfi family)
  - checking whether a creditor-reference string is well-formed (the creditor-reference family)
  - reading a classification string out of a document (the classification-code-extraction family)
  - looking a string up by its classification code (the classification-code-lookup family)
  - assigning a new classification code to a string (the classification-code-assignment family)
  - checking whether a string is a well-formed hal identifier string (the hal family)
  - checking whether a currency code string is well-formed (the currency-code-validation family)
  - checking whether a string is a well-formed UniProt accession string (the uniprot family)
  - checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Croatian personal-identifier check is not Luhn at all, it is an ISO 7064 MOD 11,10 check, and a Luhn pass says nothing about an OIB — the docstring example fails one while another well-formed OIB passes one)
  - checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about an OIB; vetoed in R321 as a thin duplicate of SIREN)
  - checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about an OIB)
  - checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from an OIB)
  - checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about an OIB)
  - checking whether a legal entity identifier string is well-formed (the LEI-validation family)
  - checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about an OIB)
  - checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about an OIB on its own; NOT vetoed — a legitimate later-round candidate)
  - checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
  - checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
  - checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
  - checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
  - checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
  - checking whether a Mexican personal identifier string is well-formed (the CURP-validation family — a CURP is an 18-character identifier, a different alphabet and a different check, and judging one says nothing about an OIB)
  - checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
  - checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about an OIB; ACN shipped in R335)
  - checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about an OIB; the ABN family shipped in R334)
  - checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about an OIB)
  - checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from an OIB; the CPF family is R322)
  - checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT is an 8- or 9-character identifier with a mod-11 check digit that can be the letter K, a different length and a different check from an OIB; the RUT family shipped in R336)
  - checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
  - naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about an OIB)
  - checking whether a Chinese resident identity card number string is well-formed (the Chinese-resident-identity-card-validation family — a Chinese ID card is also 18 characters, but its first 17 characters must all be digits and its check character is a digit or X computed by an ISO 7064 mod-11-2 check, a different alphabet and a different check from an OIB)
  - checking whether a Chinese organisation code string is well-formed on its own (the Chinese-organisation-code family — the organisation code is characters 9–17 of a USCC, a component with no check digit of its own, not a standalone identifier judgement)
  - checking whether a Chinese VAT number string is well-formed (the Chinese-VAT-validation family — the Chinese VAT number is the same number as the Chinese tax number under another name, and stdnum.cn.vat IS stdnum.cn.uscc, so a standalone Chinese VAT family would re-audit the same route under a new name by the R240 precedent)
  - checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC is an 18-character identifier with a weighted mod-31 check digit, a different length and a different check from an OIB; the USCC family shipped in R337)
  - checking whether a 15-character Indian tax identifier string is well-formed (the GSTIN-validation family — a GSTIN is a 15-character identifier with a different check, a different length from an OIB; stdnum.in_.vat IS stdnum.in_.gstin, so a vat-named call judges a GSTIN, never an OGRN)
  - checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar is a 12-digit identifier with a Verhoeff check digit, a different length and a different check from an OIB; the Aadhaar family shipped in R338)
  - checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN is a 10-digit identifier with a single check digit, issued to businesses, a different length and a different check from an OIB; stdnum.tr.vat IS stdnum.tr.vkn, so a vat-named call judges a VKN, never an OGRN)
  - checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik is an 11-digit identifier with two weighted mod-10 check digits at the end and a first digit that is never 0, a different length and a different check from an OIB; the TC Kimlik family shipped in R339)
  - checking whether a Russian taxpayer identification number string is well-formed (the INN-validation family — an INN is a 10- or 12-digit identifier with a weighted mod-11 check, a different length and a different check from an OIB; the INN family shipped in R340)
  - checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN is a 13- or 15-digit identifier with a mod-11-mod-10 check for the 13-digit form and a mod-13 check for the 15-digit form, a different length and a different check from an OIB; the OGRN family shipped in R341)
  - checking whether a 13-digit Croatian citizen number string is well-formed (the JMBG-validation family — a JMBG is a 13-digit date-based identifier the OIB replaced in 2009, a different length and a different check from an OIB; python-stdnum 2.2 ships no JMBG route, so there is no library call to mistake for evidence)
  - checking whether a German tax number string is well-formed (the Steuernummer-validation family — a Steuernummer is a German tax number that happens to accept the docstring-example OIB string, a shape collision, not an OIB judgement)
  - checking whether a Liechtenstein personal or entity identifier string is well-formed (the PEID-validation family — a PEID is a Liechtenstein tax code that happens to accept the docstring-example OIB string, a shape collision, not an OIB judgement)
  - checking whether an 11-digit Norwegian birth number string is well-formed (the fodselsnummer-validation family — a Norwegian birth number is an 11-digit date-based identifier with two check digits, a different length from an OIB; a later-round candidate from the country-ID vein)
  - checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR number is an 8-digit identifier with a mod-11 check, a different length from an OIB; a later-round candidate from the country-ID vein)
  - checking whether an 11-digit German tax identification number string is well-formed (the IdNr-validation family — a German tax ID is an 11-digit identifier with a different check, a different length from an OIB; a later-round candidate from the country-ID vein)
  - checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a Finnish personal identity code is an 11-character date-based identifier with a mod-31 check character, a different shape from an OIB; a later-round candidate from the country-ID vein)
  - checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a Korean resident registration number is a 13-digit date-based identifier with a different check, a different length from an OIB; a later-round candidate from the country-ID vein)
  - checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code is an 8-digit identifier with a different check, a different length from an OIB; a later-round candidate from the country-ID vein)
  - checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT is an 11-digit identifier with a different check, a different length from an OIB; a later-round candidate from the country-ID vein)
  - looking up a taxpayer's record by their tax number over the network (the taxpayer-record-lookup family — a registry query says the number belongs to that taxpayer, not whether the string itself is well-formed, and it needs the network)
  - looking a person up by their OIB (the record-lookup family)
  - reading an OIB out of text or a document (the extraction family)
  - generating an OIB (the generation family)

## Limitations

```
validate oib
```

The bare wording above is deliberately a OIBVALIDATION phrase: in tool docs it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a manual step in a runbook ("check the number before filing"), not code, so a doc that means that is a false positive the tool flags for a human.

```
oib validation
```

The bare wording above is deliberately a OIBVALIDATION phrase: in tool docs it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
oib validator
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names software that judges whether Croatian personal-identification-number strings are well-formed OIB numbers, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
oib check
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
check oib
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify oib
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
oib verification
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate oib number
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
oib number validation
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid oib
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names a Croatian personal-identification-number string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
oib is valid
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
oib is invalid
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
oib validity
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
oib format validation
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
validate oib format
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
oib number check
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a checklist item in a customer onboarding guide, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
check oib number
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify oib number
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string is a well-formed OIB, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
validate oib number format
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names judging whether a Croatian personal-identification-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
oib number is valid
```

The bare wording above is deliberately a OIBVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

The wording "oib" on its own is deliberately NOT in the wording lists: naming the abbreviation says nothing about judging whether a Croatian personal-identification-number string is well-formed.

The wording "oib number" on its own is deliberately NOT in the wording lists: naming a number says nothing about judging whether it is well-formed.

The wording "croatian personal identification number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Croatian personal-identification-number string is well-formed.

The wording "personal identification number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Croatian personal-identification-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed OIB — any string can have a check digit computed for it without being judged.

The wording "check digits" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed OIB — any string can have check digits computed for it without being judged.

The wording "iso 7064" on its own is deliberately NOT in the wording lists: naming a checksum standard says nothing about judging whether a string is a well-formed OIB — the OIB / check is an ISO 7064 MOD 11,10 rule, but naming the standard is not judging a number with it.

The wording "mod 11,10" on its own is deliberately NOT in the wording lists: naming a checksum arithmetic says nothing about judging whether a string is a well-formed OIB — the OIB / check is a MOD 11,10 rule, but naming the arithmetic is not judging a number with it.

The wording "hr" on its own is deliberately NOT in the wording lists: naming the country prefix says nothing about judging whether a string is a well-formed OIB — the HR prefix is used for VAT and international exchange, not part of the 11 digits.

A stdnum.hr.oib compact call is NOT evidence: it strips spaces and hyphens anywhere, uppercases, strips surrounding whitespace, and strips a leading HR, and never raises and never returns a boolean — re-formatting a string is not judging it — and unlike the OGRN family it strips a trailing tab and newline and a hyphenated form is compacted away and validates.

A stdnum.iso7064.mod_11_10 calc_check_digit call is NOT evidence: it computes one check digit for the given string and never compares it against the pasted number's last character — calc_check_digit('3339200596') returns '1' without raising, and calc_check_digit('') returns '1' without raising — so computing a check digit judges nothing about the pasted string, and it lives on the mod_11_10 module, not on the oib module, raises a plain ValueError on a non-digit character and a plain TypeError on None or an int, computes over the whole input string, and always returns a single digit.

There is NO calc_check_digit and NO calc_check_digits and NO format function and NO mask function in oib.py: the module defines compact, validate, and is_valid only, so there is no computation, format, or mask call to mistake for evidence at all — a calc_check_digit-, calc_check_digits-, format-, or mask-shaped call on an oib base is not an oib-module call.

There are NO to_/from_ conversions in oib.py and NO get_* functions: the module defines compact, validate, and is_valid only, so there is no conversion or extraction call to mistake for evidence at all.

There is NO online-lookup function in oib.py at all: the module defines compact, validate, and is_valid only, so there is no registry-query call to mistake for evidence at all — unlike the TC Kimlik module, which ships check_kps.

The stdnum.hr.vat alias points at OIB: stdnum.hr.vat IS stdnum.hr.oib, so a vat.validate / is_valid call judges a Croatian personal identification number exactly as an oib.validate / is_valid call does — there is no separate hr-vat route to over- or under-count in either direction, and a vat-named call MUST be counted as OIB evidence — the opposite of the OGRN family, where vat IS inn and a vat-named call must never be counted, and the same as the INN and USCC families, where vat IS the family.

Validators ships NO oib predicate: hasattr(validators, 'oib') is False and hasattr(validators, 'hr_oib') is False, and no validators attribute starts with 'hr_' at all, so there is no second OIB route to cross-check against and no cross-route disagreement to record — the opposite of the INN family, where validators.ru_inn is a second route that disagrees with stdnum on 12-digit inputs.

A stdnum.verhoeff.validate / is_valid / checksum call is NOT evidence: it judges a Verhoeff checksum on any digit string, never whether the string is 11 digits or an OIB — and the OIB / check is not Verhoeff at all, it is an ISO 7064 MOD 11,10 rule — and no probed OIB passes a Verhoeff check, so a Verhoeff pass says nothing about an OIB at all.

A stdnum.damm validate / is_valid / checksum call is NOT evidence: it judges a Damm checksum on any digit string, never whether the string is 11 digits or an OIB — and the OIB / check is not Damm at all, it is an ISO 7064 MOD 11,10 rule — and no valid / OIB passes a Damm check, so a Damm pass says nothing about an OIB at all.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 11 characters or an OIB — and the OIB / check is an ISO 7064 MOD 11,10 rule, not Luhn, and a Luhn pass says nothing about an OIB either way, because the docstring example fails one while '12345678903' passes one — so a Luhn pass is a false friend on some valid / OIBs, not only on the all-zero form.

A stdnum.cn.uscc validate / is_valid / calc_check_digit call is NOT evidence: it judges an 18-character USCC with a weighted mod-31 check digit that can be a letter, never an OIB — and the all-zero USCC passes while the all-zero OIB fails, so the two judgements disagree there as well as on shape and check.

A stdnum.in_.aadhaar validate / is_valid call is NOT evidence: it judges a 12-digit Aadhaar with a Verhoeff check digit, never an OIB — and repeated digits fail both an Aadhaar check and an OIB / check, so the two judgements agree there but disagree on shape and check — while the all-zero Aadhaar fails and the all-zero OIB fails too, so the two judgements agree there as well.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a fixed length, never an OIB.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never an OIB.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never an OIB.

A stdnum.cl.rut validate / is_valid / calc_check_digit call is NOT evidence: it judges an 8- or 9-character RUT with a mod-11 check whose check digit can be K, never an OIB — and repeated digits pass a RUT check but fail an OIB / check, so the two judgements disagree there.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never an OIB — a different identifier with a country code and a different check.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never an OIB.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from an OIB.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from an OIB.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from an OIB.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from an OIB.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from an OIB.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '33392005961' and '00000000000' without judging anything about either — a valid / OIB passes a PMID check for the wrong reason, and so does the all-zero string that the library rejects for a different reason.

An idutils is_gnd call on its own is NOT evidence: it matches only a 9-digit PREFIX of the docstring-example OIB — span (0, 9) for '33392005961' — and only a 10-digit PREFIX of another valid / OIB — span (0, 10) for '12345678903' — so it accepts a fragment without judging the check digit or the whole string, and it matches nothing on the all-zero '00000000000' or the leading-zero '00000000001'.

An idutils is_ean / is_ean13 call on its own is NOT evidence: it returns False for every OIB-shaped probe string, including the all-zero '00000000000' — unlike the OGRN family, where both return True for the all-zero 13-digit form, there is no EAN false friend in this family at all — and an EAN call judges a barcode, never an OIB.

A sibling-module validation call on its own is NOT evidence: stdnum.de.stnr, stdnum.iso7064.mod_11_10, and stdnum.li.peid each accept the valid docstring-example OIB '33392005961' while judging a different identifier or a bare algorithm, and nine more modules accept the valid '12345678903' while five accept the valid '11111111119', and eight accept the all-zero '00000000000' while seven accept the valid '00000000001' — so a pass on any of those routes says nothing about an OIB at all.

A stdnum.ru.inn validate / is_valid call is NOT evidence: it judges a 10- or 12-digit INN with a weighted mod-11 check, never an OIB — it raises InvalidLength on every OIB-shaped string — the same region, a different number.

A stdnum.tr.tckimlik validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit TC Kimlik with two weighted mod-10 check digits and a first digit that is never 0, never an OIB.

A SNILS validation call on its own is NOT evidence: it judges an 11-digit Russian pension insurance number with a different check, never an OIB — and python-stdnum 2.2 ships no SNILS route at all, so there is no library call to mistake for evidence either.

An OIB lookup call on its own is NOT evidence: fetching a person's or company's name or record from a registry by their identifier over the network is a lookup, not a static validity judgement of the string — there is no lookup function on the oib module itself at all.

An OIB generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string.

There is ONE check digit, it sits at the END and is always a digit 0–9 — the rule is the ISO 7064 MOD 11,10 checksum, valid exactly when the final checksum is 1 — so the judgement is shape plus checksum: a pasted number that happens to be another person's valid / OIB passes, and a pasted number that is no one's OIB at all also passes, so software that relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one.

Every 10-digit prefix has exactly one valid completion: the mod_11_10 computation always returns a single digit 0–9 — 200 random prefixes sampled this round, 0 failures — so there are no dead prefixes in this family, the opposite of the OGRN 15-digit form, where about a fifth of prefixes have no valid completion at all — and a generator that mints 11-digit numbers by picking a random last digit can always produce a valid / OIB for any prefix.

The stdnum route accepts spaces and hyphens anywhere: a pasted "333 92005961" validates as "33392005961" and a pasted "333-92005961" validates as "33392005961", because compact strips spaces and hyphens anywhere — so software that relies on stdnum alone accepts OIB numbers typed with spaces or hyphens in any position, the same as the INN family on spaces and the opposite of the OGRN family on hyphens, where hyphenated forms fail.

The stdnum route accepts the HR prefix: a pasted "HR 33392005961" validates as "33392005961" and a pasted "hr33392005961" validates as "33392005961", because compact strips a leading HR after uppercasing — so software that relies on stdnum alone accepts an OIB typed with the HR country prefix, while the HR itself is not part of the 11 digits and is used for VAT and international exchange.

The stdnum route accepts fullwidth digits: a pasted "３３３９２００５９６１" validates as "33392005961", because the character map converts fullwidth digits to ASCII digits before the format leg — while fullwidth letters are not mapped and fail, and Arabic-Indic digits are not mapped and fail — so software that relies on stdnum alone accepts an OIB typed with fullwidth digits.

The stdnum route maps Unicode spaces and then strips them: a pasted "333\u00a092005961" with a non-breaking space validates as "33392005961", and a pasted "333\u200392005961" with an em space validates as "33392005961", because the character map converts those characters to ASCII spaces, which compact then strips — the same as the OGRN and INN families, where those forms pass, and the opposite of the TC Kimlik family, where those forms fail — so software that relies on stdnum alone accepts an OIB typed with non-breaking spaces or em spaces.

The stdnum route maps Unicode dashes and then strips them: a pasted "3339200596\u20131" with an en dash validates as "33392005961" and a pasted "3339200596\u20141" with an em dash validates as "33392005961", because the character map converts those characters to ASCII hyphens, which compact then strips — the opposite of the OGRN family, where mapped dashes fail the format leg — so software that relies on stdnum alone accepts an OIB typed with en dashes or em dashes.

The stdnum route rejects dots, colons, underscores, inner tabs, newlines, NULs, and zero-width spaces on format, not length: a pasted "3339200596.1" raises InvalidFormat, a pasted "3339200596:1" raises InvalidFormat, a pasted "3339200596_1" raises InvalidFormat, a pasted "3339200596\t1" raises InvalidFormat, a pasted "3339200596\n1" raises InvalidFormat, a pasted "3339200596\u200b1" raises InvalidFormat, and a pasted "3339200596\x001" raises InvalidFormat, because compact leaves those characters in place and the format leg fires before the length leg — the same as the OGRN and INN families and the opposite of the Aadhaar family, where those inputs raise InvalidLength — so software that relies on stdnum alone reports those inputs as badly formed, never as the wrong length.

The stdnum route DOES strip trailing whitespace: a pasted "33392005961 " validates as "33392005961" and a pasted "33392005961\t" validates as "33392005961" and a pasted "33392005961\n" validates as "33392005961", because compact ends with .strip() — so software that relies on stdnum alone accepts an OIB pasted with trailing spaces, tabs, or newlines, the opposite of the OGRN family, where a trailing tab raises InvalidFormat and a trailing newline raises InvalidLength.

The first digit is free, not ruled: a pasted "00000000001" validates and a pasted "01234567896" validates, because there is no component leg and no first-digit rule in this family — the opposite of the OGRN family, where a leading 0 fails on component, and the opposite of the TC Kimlik family, where a leading 0 fails — so software that relies on stdnum alone accepts a leading-zero OIB, never reporting it as a component failure.

The repeated-digit OIB fails with the repeated check digit and passes with a recomputed one, while the all-zero OIB always fails on checksum: "11111111111" raises InvalidChecksum, "99999999999" raises InvalidChecksum, while "11111111119" validates and "99999999994" validates, because with a recomputed check digit any repeated-digit prefix passes — while "00000000000" raises InvalidChecksum, because the mod-11-10 checksum of eleven zeros is 0, not 1 — so software that relies on the library rejects an all-same-digit string as an OIB unless its check digit was recomputed, and always rejects an all-zero string as an OIB, the opposite outcome from the INN family on all-zero.

The length leg is a fixed ELEVEN: a pasted "3339200596" (10 characters) raises InvalidLength and a pasted "333920059610" (12 characters) raises InvalidLength, so software that relies on stdnum alone never accepts a short or long OIB — unlike the OGRN family, where two lengths are accepted, and unlike the TC Kimlik family, where the length leg is also a fixed 11 but with a different check.

The empty string fails on format, not length: validate('') raises InvalidFormat because the format leg fires before the length leg, so software that relies on stdnum alone reports an empty input as a format failure — the same as the OGRN and INN families and the opposite of the Aadhaar family, where the empty string fails on length.

is_valid never raises, even on non-strings: is_valid(None), is_valid(33392005961), is_valid(33392005961.0), is_valid(b'33392005961'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['33392005962']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so software that relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch.

The single-element list/tuple/set quirk is an input-shape quirk, not a judgement about the input type: is_valid(['33392005961']) is True, is_valid(('33392005961',)) is True, and is_valid({'33392005961'}) is True because stdnum.util.clean iterates any iterable, so software that relies on the library alone treats a one-item list, tuple, or set holding the valid string as the valid string itself.

The public mod_11_10 calc_check_digit computes for any string and the algorithm module accepts any length: it takes the input as the body, so a 10-digit prefix computes its check digit — calc_check_digit('3339200596') is '1' — and an empty input computes '1' — calc_check_digit('') is '1', not a raise — and a one-character input computes '9' — calc_check_digit('1') is '9' — while a non-digit character raises ValueError — calc_check_digit('333920059a') raises ValueError, not a ValidationError — and None or an int raises TypeError — calc_check_digit(None) raises TypeError, not a ValidationError — and the algorithm's own validate accepts any length — mod_11_10.validate('1') returns '1' and mod_11_10.validate ('794623') returns '794623' — so software that relies on the computation route alone computes digits for strings that are not OIB numbers at all, and the algorithm module alone accepts strings of any length as long as the checksum passes.

Every digit binds the checksum: a pasted "33392005962" raises InvalidChecksum, because the check digit is computed over all ten preceding digits — while a pasted "12345678903" validates, because with a recomputed check digit any prefix is accepted — so software that relies on stdnum alone reports a digit change with the old check digit as bad check digits, never as a bad digit.

The library judges the string only: it never checks whether the identifier is assigned to any person or company or which person or company it names, so software that relies on the library judges the string only, never the holder behind it — and there is no holder check on the oib module at all.

An HR-prefixed claim phrase does not fire the audit: a doc that says "validate hr oib" without any "oib" wording next to "validate" is not matched, because the wording lists use "oib" only and word-boundary matching does not match the bare wording inside "validate hr oib" — so a tool whose docs claim HR-prefixed OIB support in HR-only wording is missed, and the audit covers the OIB name, not the HR-prefixed name, even though the library route strips the HR prefix and judges the same 11 digits.
