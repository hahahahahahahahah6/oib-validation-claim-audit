import contextlib
import importlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from oib_validation_claim_audit.audit import audit, claims, evidence, main, prose
from oib_validation_claim_audit.phrases import OIBVALIDATION as YES, NOTOIBVALIDATION as NO, GENERIC_NAMES as NAMES, README_PROSE_BAN

FULLWIDTH = '３３３９２００５９６１'
ARABIC = '٣٣٣٩٢٠٠٥٩٦١'


class Tests(unittest.TestCase):
    def test_lists(self):
        for seq, n in ((YES, 50), (NO, 24), (NAMES, 24)):
            self.assertEqual(len(set(seq)), n)
        self.assertEqual(len(README_PROSE_BAN), 74)
        self.assertEqual(list(README_PROSE_BAN), list(YES) + list(NO))
        self.assertFalse(set(YES) & set(NO) or set(YES) & set(NAMES) or set(NO) & set(NAMES))
        for name in NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), YES)
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertTrue(any(x in phrase for x in YES))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0])
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims('documented oib validation claim false'), (True, False))
        self.assertEqual(claims('oib validation claim audit'), (True, False))
        self.assertEqual(claims('documented no oib validation claim false'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate oib\n```')), (False, False))
        self.assertTrue(claims(prose('`validate oib`'))[0])
        self.assertEqual(claims('does not validate oib'), (False, True))
        self.assertEqual(claims('oib'), (False, False))
        self.assertEqual(claims('oib number'), (False, False))

    def test_routes_and_live(self):
        for mod in ('oib', 'vat'):
            for source in ('from stdnum.hr.' + mod + ' import validate as v\nv(x)',
                           'import stdnum.hr.' + mod + ' as v\nv.is_valid(x)',
                           'from stdnum.hr import ' + mod + '\n' + mod + '.validate(x)'):
                with self.subTest(source=source):
                    self.assertTrue(evidence(source))
        for source in ('from stdnum.hr.oib import validate\nvalidate(x)',
                       'from stdnum.hr.oib import is_valid\nis_valid(x)',
                       'from stdnum.hr.oib import validate as v\nv(x)',
                       'import stdnum.hr.oib\nstdnum.hr.oib.validate(x)',
                       'import stdnum.hr.oib\nstdnum.hr.oib.is_valid(x)',
                       'import stdnum\nstdnum.hr.oib.validate(x)',
                       'import stdnum.hr\nstdnum.hr.oib.validate(x)',
                       'import stdnum.hr.oib as v\nv.validate(x)',
                       'from stdnum.hr import oib\noib.is_valid(x)',
                       'from stdnum.hr import vat\nvat.validate(x)',
                       'from stdnum.hr import vat\nvat.is_valid(x)',
                       'import stdnum.hr\nstdnum.hr.vat.validate(x)',
                       'import stdnum\nstdnum.hr.vat.validate(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ('validate(x)', 'obj.validate(x)',
                       'from stdnum.hr.oib import validate\ndef validate(x): pass\nvalidate(x)',
                       'stdnum.hr.vat.validate(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            from stdnum.hr import oib, vat
            from stdnum import exceptions
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        good = ['33392005961', 'HR 33392005961', 'HR33392005961', 'hr 33392005961',
                '18683136487', '12345678903', '00000000001', '01234567896', '10000000000',
                '20000000009', '50000000006', '98765432106', '11111111119', '99999999994',
                '333 92005961', '333-92005961', '33392005961 ', '33392005961\t', '33392005961\n',
                '333\u00a092005961', '333\u200392005961', '3339200596\u20131', '3339200596\u20141',
                FULLWIDTH]
        bad = ['33392005962', 'HR 33392005962', '12345678901', '99999999999', '00000000000',
               '11111111111', '3339200596', '333920059610', '', 'HR', '33392005961X',
               '3339200596.1', '3339200596:1', '3339200596_1', '3339200596+1',
               '3339200596\t1', '3339200596\n1', '3339200596\u200b1', '3339200596\x001',
               ARABIC, None, 33392005961, 33392005961.0, b'33392005961', 0, 1.5, True,
               {'a': 1}, ['33392005962']]
        for v in good:
            with self.subTest(live='valid', v=v):
                self.assertIs(oib.is_valid(v), True)
        for v in bad:
            with self.subTest(live='invalid', v=str(v)):
                self.assertIs(oib.is_valid(v), False)
        for v in (['33392005961'], ('33392005961',), {'33392005961'}):
            with self.subTest(live='container', v=str(v)):
                self.assertTrue(oib.is_valid(v))
        self.assertIs(type(oib.is_valid('33392005961')), bool)
        self.assertIs(type(oib.is_valid('33392005962')), bool)
        for v, want in (('33392005961', '33392005961'), ('HR 33392005961', '33392005961'),
                        ('18683136487', '18683136487'), ('HR18683136487', '18683136487'),
                        ('12345678903', '12345678903'), ('00000000001', '00000000001'),
                        ('01234567896', '01234567896'), ('10000000000', '10000000000'),
                        ('20000000009', '20000000009'), ('50000000006', '50000000006'),
                        ('98765432106', '98765432106'), ('11111111119', '11111111119'),
                        ('99999999994', '99999999994'), ('333 92005961', '33392005961'),
                        ('333-92005961', '33392005961'), ('333920059-61', '33392005961'),
                        ('3339200596-1', '33392005961'), ('HR-33392005961', '33392005961'),
                        ('33392005961-', '33392005961'), ('h r 33392005961', '33392005961'),
                        ('33392005961 ', '33392005961'), (' 33392005961', '33392005961'),
                        ('33392005961\t', '33392005961'), ('33392005961\n', '33392005961'),
                        ('333\u00a092005961', '33392005961'), ('333\u200392005961', '33392005961'),
                        ('3339200596\u20131', '33392005961'), ('3339200596\u20141', '33392005961'),
                        (FULLWIDTH, '33392005961'), (['33392005961'], '33392005961'),
                        (('33392005961',), '33392005961'), ({'33392005961'}, '33392005961'),
                        ({'33392005961': 1}, '33392005961')):
            with self.subTest(live='validate-return', v=str(v)):
                self.assertEqual(oib.validate(v), want)
        for exc, values in ((exceptions.InvalidChecksum,
                             ['33392005962', 'hr33392005962', '12345678901', '00000000000',
                              '11111111111', '99999999999', ['33392005962']]),
                            (exceptions.InvalidLength,
                             ['3339200596', '333920059610', 'HR3339200596']),
                            (exceptions.InvalidFormat,
                             ['', 'HR', 'HRHR33392005961', '33392005961HR', '33392HR005961',
                              '33392005961X', '3339200596.1', '333.92005961', '3339200596\t1',
                              '3339200596\n1', '3339200596\u200b1', '3339200596\x001',
                              '3339200596:1', '3339200596_1', '3339200596+1', ARABIC, None,
                              33392005961, 33392005961.0, 0, 1.5, True, {'a': 1},
                              b'33392005961', {'33392005961': 1, 'x': 2}])):
            for v in values:
                with self.subTest(live='exception', v=str(v)):
                    with self.assertRaises(exc) as cm:
                        oib.validate(v)
                    self.assertIs(type(cm.exception), exc)
        for v, want in (('33392005961', '33392005961'), ('333 92005961', '33392005961'),
                        ('333-92005961', '33392005961'), ('HR 33392005961', '33392005961'),
                        ('hr 33392005961', '33392005961'), ('HR33392005961', '33392005961'),
                        ('H R 33392005961', '33392005961'), ('HR-33392005961', '33392005961'),
                        (' 33392005961 ', '33392005961'), ('33392005961\t', '33392005961'),
                        ('33392005961\n', '33392005961'), ('HR 33392005961\t', '33392005961'),
                        ('3339200596.1', '3339200596.1'), ('333\u201392005961', '33392005961'),
                        ('333\u00a092005961', '33392005961'), (FULLWIDTH, '33392005961'),
                        ('33392005961HR', '33392005961HR'), ('HRA33392005961', 'A33392005961'),
                        ('HR', ''), ('', '')):
            with self.subTest(live='compact', v=v):
                self.assertEqual(oib.compact(v), want)
        from stdnum.iso7064 import mod_11_10
        for v, want in (('3339200596', '1'), ('1868313648', '7'), ('79462', '3'),
                        ('00200667308', '5'), ('0000000000', '1'), ('1111111111', '9'),
                        ('9999999999', '4'), ('1234567890', '3'), ('', '1'), ('1', '9'),
                        ('12', '3')):
            with self.subTest(live='calc', v=v):
                self.assertEqual(mod_11_10.calc_check_digit(v), want)
        for v, exc in (('333920059a', ValueError), ('3339200596a', ValueError),
                       (None, TypeError), (3339200596, TypeError)):
            with self.subTest(live='calc-error', v=str(v)):
                with self.assertRaises(exc) as cm:
                    mod_11_10.calc_check_digit(v)
                self.assertIs(type(cm.exception), exc)
        for v, want in (('794623', '794623'), ('002006673085', '002006673085'),
                        ('33392005961', '33392005961'), ('1', '1')):
            with self.subTest(live='mod-validate', v=v):
                self.assertEqual(mod_11_10.validate(v), want)
        for v in ('', '123456'):
            with self.subTest(live='mod-validate-checksum', v=v):
                with self.assertRaises(exceptions.InvalidChecksum) as cm:
                    mod_11_10.validate(v)
                self.assertIs(type(cm.exception), exceptions.InvalidChecksum)
        with self.assertRaises(exceptions.InvalidFormat) as cm:
            mod_11_10.validate('3339200596a')
        self.assertIs(type(cm.exception), exceptions.InvalidFormat)
        for v, want in (('33392005961', 1), ('3339200596', 5), ('00000000000', 0)):
            with self.subTest(live='checksum', v=v):
                self.assertEqual(mod_11_10.checksum(v), want)
        for name in ('calc_check_digit', 'calc_check_digits', 'format', 'mask'):
            with self.subTest(live='absent', name=name):
                self.assertFalse(hasattr(oib, name))
        self.assertIs(vat, oib)
        self.assertEqual(vat.validate('33392005961'), '33392005961')
        self.assertEqual(vat.validate('HR 33392005961'), '33392005961')
        self.assertIs(vat.is_valid('HR 33392005961'), True)
        with self.assertRaises(ModuleNotFoundError):
            importlib.import_module('stdnum.hr.vat')
        inn = importlib.import_module('stdnum.ru.inn')
        self.assertEqual(inn.validate('1234567894'), '1234567894')
        self.assertEqual(inn.validate('123456789047'), '123456789047')
        with self.assertRaises(exceptions.InvalidLength):
            inn.validate('33392005961')
        self.assertIs(inn.is_valid('33392005961'), False)
        self.assertIs(inn.is_valid('00000000000'), False)
        self.assertIs(inn.is_valid('0000000000'), True)
        self.assertIs(inn.is_valid('000000000000'), True)
        self.assertEqual(inn.calc_company_check_digit('123456789'), '4')
        self.assertEqual(inn.calc_personal_check_digits('1234567890'), '47')
        for name in ('calc_check_digits', 'calc_check_digit', 'format', 'mask'):
            with self.subTest(live='inn-absent', name=name):
                self.assertFalse(hasattr(inn, name))
        tk = importlib.import_module('stdnum.tr.tckimlik')
        self.assertEqual(tk.validate('17291716060'), '17291716060')
        self.assertIs(tk.is_valid('11111111110'), True)
        self.assertIs(tk.is_valid('00000000000'), False)
        damm = importlib.import_module('stdnum.damm')
        verhoeff = importlib.import_module('stdnum.verhoeff')
        luhn = importlib.import_module('stdnum.luhn')
        self.assertIs(damm.is_valid('33392005961'), False)
        self.assertIs(damm.is_valid('11111111119'), False)
        self.assertIs(damm.is_valid('12345678903'), False)
        self.assertIs(damm.is_valid('00000000000'), True)
        self.assertIs(damm.is_valid('00000000001'), False)
        self.assertIs(verhoeff.is_valid('33392005961'), False)
        self.assertIs(verhoeff.is_valid('00000000000'), False)
        self.assertIs(verhoeff.is_valid('12345678903'), False)
        self.assertIs(luhn.is_valid('33392005961'), False)
        self.assertIs(luhn.is_valid('12345678903'), True)
        self.assertIs(luhn.is_valid('00000000000'), True)
        self.assertIs(luhn.is_valid('00000000001'), False)
        self.assertIs(luhn.is_valid('11111111119'), False)
        try:
            import validators
        except ImportError:
            self.skipTest('validators unavailable')
        self.assertFalse(hasattr(validators, 'oib'))
        self.assertFalse(hasattr(validators, 'hr_oib'))
        self.assertEqual([a for a in dir(validators) if a.startswith('hr_')], [])
        self.assertIsInstance(validators.ru_inn('33392005961'), validators.ValidationError)
        self.assertIs(validators.ru_inn('1234567894'), True)

    def test_generic(self):
        for name in NAMES:
            for src in ('obj.' + name + '(x)', 'from foo import ' + name + ' as f\nf(x)'):
                with self.subTest(src=src):
                    self.assertTrue(evidence(src))
        try:
            import validators
        except ImportError:
            validators = None
        with self.subTest(live='validators-oib'):
            if validators is None:
                self.skipTest('validators unavailable')
            self.assertFalse(hasattr(validators, 'oib'))
            self.assertFalse(hasattr(validators, 'hr_oib'))
        try:
            import idutils
        except ImportError:
            idutils = None
        with self.subTest(live='idutils-is-oib'):
            if idutils is None:
                self.skipTest('idutils unavailable')
            self.assertFalse(hasattr(idutils, 'is_oib'))
        preds = None
        if idutils is not None:
            preds = [n for n in dir(idutils) if n.startswith('is_')]
            self.assertEqual(len(preds), 48)
        for v, want in (('33392005961', (27, 19, 2)), ('12345678903', (27, 19, 2)),
                        ('00000000000', (28, 19, 1)), ('00000000001', (28, 19, 1))):
            with self.subTest(live='partition', v=v):
                if idutils is None:
                    self.skipTest('idutils unavailable')
                none = false = match = 0
                for p in preds:
                    r = getattr(idutils, p)(v)
                    if r is None:
                        none += 1
                    elif r is False:
                        false += 1
                    else:
                        match += 1
                self.assertEqual((none, false, match), want)
        for v, span in (('33392005961', (0, 11)), ('12345678903', (0, 11)),
                        ('00000000000', (0, 11)), ('00000000001', (0, 11))):
            with self.subTest(live='is_pmid', v=v):
                if idutils is None:
                    self.skipTest('idutils unavailable')
                self.assertEqual(idutils.is_pmid(v).span(), span)
        for v, span in (('33392005961', (0, 9)), ('12345678903', (0, 10))):
            with self.subTest(live='is_gnd', v=v):
                if idutils is None:
                    self.skipTest('idutils unavailable')
                self.assertEqual(idutils.is_gnd(v).span(), span)
        for v in ('00000000000', '00000000001'):
            with self.subTest(live='is_gnd-none', v=v):
                if idutils is None:
                    self.skipTest('idutils unavailable')
                self.assertIsNone(idutils.is_gnd(v))
        for v, want in (('33392005961', ['gnd', 'pmid']), ('12345678903', ['gnd', 'pmid']),
                        ('00000000000', ['pmid']), ('00000000001', ['pmid'])):
            with self.subTest(live='detect', v=v):
                if idutils is None:
                    self.skipTest('idutils unavailable')
                self.assertEqual(idutils.detect_identifier_schemes(v), want)
        with self.subTest(live='normalize-to-url'):
            if idutils is None:
                self.skipTest('idutils unavailable')
            self.assertEqual(idutils.normalize_pid('33392005961', 'oib'), '33392005961')
            self.assertEqual(idutils.to_url('33392005961', 'oib'), '')

    def test_not_evidence(self):
        modules = ['ru.ogrn', 'tr.tckimlik', 'tr.vkn', 'luhn', 'verhoeff', 'damm',
                   'in_.aadhaar', 'cn.uscc', 'au.acn', 'au.abn', 'au.tfn', 'cl.rut',
                   'be.vat', 'ch.esr', 'de.stnr', 'kr.brn', 'li.peid', 'cr.cr',
                   'fi.veronumero', 'iso7064.mod_11_10', 'iso7064.mod_11_2', 'bg.pnf',
                   'bg.vat', 'co.nit', 'cr.cpf', 'gb.nhs', 'gs1_128', 'isbn', 'pl.nip',
                   'pt.cc', 'se.orgnr', 'ua.rntrc', 'za.tin', 'ean', 'gb.vat', 'jp.in_',
                   'isin', 'pl.pesel', 'fr.siren', 'nl.bsn', 'es.dni', 'isni', 'cn.ric']
        for mod in modules:
            for method in ('validate', 'is_valid', 'calc_check_digit', 'calc_check_digits'):
                with self.subTest(mod=mod, method=method):
                    self.assertFalse(evidence('import stdnum.' + mod + '\nstdnum.' + mod + '.' + method + '(x)'))
        for method in ('compact', 'calc_company_check_digit', 'calc_personal_check_digits',
                       'format', 'mask', 'calc_check_digit', 'calc_check_digits'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum.hr import oib\noib.' + method + '(x)'))
        for method in ('compact', 'calc_company_check_digit', 'calc_personal_check_digits',
                       'format', 'mask', 'calc_check_digit', 'calc_check_digits'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum.hr import vat\nvat.' + method + '(x)'))
        for src in ('import re\nre.match(x,y)', 'import idutils\nidutils.is_pmid(x)',
                    'import idutils\nidutils.is_gnd(x)', 'import idutils\nidutils.is_viaf(x)',
                    'import idutils\nidutils.is_ror(x)', 'import idutils\nidutils.is_handle(x)',
                    'import idutils\nidutils.is_rfc3987_iri(x)', 'import idutils\nidutils.is_email(x)',
                    'import idutils\nidutils.is_url(x)', 'import idutils\nidutils.is_urn(x)',
                    'import idutils\nidutils.is_lsid(x)', 'import validators\nvalidators.isin(x)',
                    'import stdnum.isin as x\nx.from_natid(v)',
                    'from stdnum import verhoeff\nverhoeff.checksum(x)',
                    'from stdnum import luhn\nluhn.checksum(x)',
                    'from stdnum import damm\ndamm.checksum(x)',
                    'from stdnum.iso7064 import mod_11_10\nmod_11_10.calc_check_digit(x)',
                    'from stdnum.iso7064 import mod_11_10\nmod_11_10.validate(x)',
                    'import subprocess\nsubprocess.run(["x"])',
                    '# from stdnum.hr.oib import validate\n# validate(x)',
                    '"from stdnum.hr.oib import validate; validate(x)"', 'if !!!'):
            with self.subTest(src=src):
                self.assertFalse(evidence(src))
        try:
            import stdnum
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        for mod in ('de.stnr', 'iso7064.mod_11_10', 'li.peid'):
            with self.subTest(live='sibling-docstring', mod=mod):
                self.assertIs(importlib.import_module('stdnum.' + mod).is_valid('33392005961'), True)
        for mod in ('cr.cr', 'cu.ni', 'de.stnr', 'iso7064.mod_11_10', 'li.peid'):
            with self.subTest(live='sibling-repeated', mod=mod):
                self.assertIs(importlib.import_module('stdnum.' + mod).is_valid('11111111119'), True)
        for mod in ('ch.esr', 'cr.cr', 'de.stnr', 'do.cedula', 'iso7064.mod_11_10', 'li.peid',
                    'luhn', 'no.kontonr', 'pt.cc'):
            with self.subTest(live='sibling-luhn-form', mod=mod):
                self.assertIs(importlib.import_module('stdnum.' + mod).is_valid('12345678903'), True)
        for mod in ('co.nit', 'damm', 'de.stnr', 'do.cedula', 'gs1_128', 'luhn', 'no.kontonr',
                    'pt.cc'):
            with self.subTest(live='sibling-zero', mod=mod):
                self.assertIs(importlib.import_module('stdnum.' + mod).is_valid('00000000000'), True)
        for mod in ('de.stnr', 'gs1_128', 'iso7064.mod_11_10', 'iso7064.mod_11_2',
                    'iso7064.mod_37_2', 'iso7064.mod_97_10', 'lei'):
            with self.subTest(live='sibling-leading-zero', mod=mod):
                self.assertIs(importlib.import_module('stdnum.' + mod).is_valid('00000000001'), True)
        ogrn = importlib.import_module('stdnum.ru.ogrn')
        with self.subTest(live='ogrn-validate'):
            self.assertEqual(ogrn.validate('1022200525819'), '1022200525819')
        with self.subTest(live='ogrn-v11'):
            self.assertIs(ogrn.is_valid('33392005961'), False)
        tk = importlib.import_module('stdnum.tr.tckimlik')
        with self.subTest(live='tckimlik-validate'):
            self.assertEqual(tk.validate('17291716060'), '17291716060')
        with self.subTest(live='tckimlik-repeated'):
            self.assertIs(tk.is_valid('11111111110'), True)
        with self.subTest(live='tckimlik-zero'):
            self.assertIs(tk.is_valid('00000000000'), False)
        try:
            import validators
        except ImportError:
            validators = None
        with self.subTest(live='validators-ru-inn-oib'):
            if validators is None:
                self.skipTest('validators unavailable')
            self.assertIsInstance(validators.ru_inn('33392005961'), validators.ValidationError)
            self.assertIsInstance(validators.ru_inn('12345678903'), validators.ValidationError)
            self.assertIsInstance(validators.ru_inn('00000000000'), validators.ValidationError)

    def test_cli(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with self.assertRaises(SystemExit) as ex:
                main(['--version'])
        self.assertEqual(ex.exception.code, 0)
        self.assertEqual(output.getvalue().strip(), '0.1.0')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'README.md').write_text('validate oib')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(rc, 2)
            payload = json.loads(out.getvalue())
            self.assertEqual(set(payload), {'findings', 'production_evidence', 'test_evidence',
                                            'documents', 'source_files'})
            self.assertEqual(set(payload['findings'][0]), {'id', 'severity', 'message'})
            self.assertEqual(payload['findings'][0]['id'], 'documented-oib-validation-claim-false')
            self.assertEqual(payload['findings'][0]['severity'], 'HIGH')
            self.assertIs(payload['production_evidence'], False)
            self.assertIs(payload['test_evidence'], False)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--verbose'])
            self.assertEqual(rc, 2)
            self.assertIn('Documents: 1; Python files: 0', out.getvalue())
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ex:
                    main(['audit', tmp, '--fail-on', 'MEDIUM'])
            self.assertEqual(ex.exception.code, 1)
            (root / 'README.md').write_text('does not validate oib')
            (root / 'x.py').write_text('from stdnum.hr.oib import validate\nvalidate(x)')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(rc, 2)
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],
                             'documented-no-oib-validation-claim-false')
            (root / 'README.md').unlink()
            (root / 'x.py').unlink()
            (root / 'docs').mkdir()
            (root / 'docs/a.md').write_text('validate oib')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--ignore', 'docs', '--ignore', 'unused']), 0)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp]), 2)
            (root / 'docs/a.md').unlink()
            (root / 'tests').mkdir()
            (root / 'tests/test_impl.py').write_text('from stdnum.hr.oib import validate\nvalidate(x)')
            (root / 'docs/a.md').write_text('validate oib')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],
                             'documented-oib-validation-claim-false')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp]), 0)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--fail-on', 'medium']), 2)
            (root / 'tests/test_impl.py').unlink()
            (root / 'docs/a.md').unlink()
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp])
            self.assertEqual((rc, out.getvalue().strip()), (0, 'PASS'))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--verbose'])
            self.assertEqual(rc, 0)
            self.assertIn('PASS', out.getvalue())
            self.assertIn('Documents: 0; Python files: 0', out.getvalue())
        with self.assertRaises(OSError):
            audit('/nonexistent-r342-path')
        with self.assertRaises(OSError):
            audit(Path(__file__).resolve().parents[1] / 'README.md')
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(['audit', '/nonexistent-r342-path']), 1)
        self.assertEqual(audit(Path(__file__).resolve().parents[1])['findings'], [])


if __name__ == '__main__':
    unittest.main()
