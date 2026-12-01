import pytest
from greek_inflexion_eee import GreekInflexion, load_adj_default


@pytest.fixture(scope="module")
def gi():
    return load_adj_default()


def test_2_1_2_uncontracted_masculine(gi):
    """ἀγαθός — 2-1-2 uncontracted — masc singular and plural forms."""
    assert "ἀγαθός" in gi.generate("ἀγαθός", "NSM")
    assert "ἀγαθόν" in gi.generate("ἀγαθός", "ASM")
    assert "ἀγαθοῦ" in gi.generate("ἀγαθός", "GSM")
    assert "ἀγαθῷ" in gi.generate("ἀγαθός", "DSM")
    assert "ἀγαθοί" in gi.generate("ἀγαθός", "NPM")
    assert "ἀγαθῶν" in gi.generate("ἀγαθός", "GPM")


def test_2_1_2_uncontracted_feminine(gi):
    """ἀγαθός — feminine forms follow 1st-declension η pattern."""
    assert "ἀγαθή" in gi.generate("ἀγαθός", "NSF")
    assert "ἀγαθῆς" in gi.generate("ἀγαθός", "GSF")
    assert "ἀγαθαί" in gi.generate("ἀγαθός", "NPF")


def test_2_1_2_uncontracted_neuter(gi):
    """ἀγαθός — neuter forms match 2nd-declension -ον pattern."""
    assert "ἀγαθόν" in gi.generate("ἀγαθός", "NSN")
    assert "ἀγαθά" in gi.generate("ἀγαθός", "NPN")


def test_2_1_2_contracted(gi):
    """χρυσοῦς — contracted forms."""
    assert "χρυσοῦς" in gi.generate("χρυσοῦς", "NSM")
    assert "χρυσῆ" in gi.generate("χρυσοῦς", "NSF")
    assert "χρυσοῦν" in gi.generate("χρυσοῦς", "NSN")


def test_2_1_2_dikaios_fem_accent_recession(gi):
    """δίκαιος -- feminine oblique singular and gen plural shift the accent
    to the penult (δικαία, δικαίας, δικαίαν, δικαίων), not the antepenult
    (δίκαια, δίκαιας, δίκαιαν) or a wrongly baked-in circumflex (δικαιῶν) --
    both wrong forms came from the same-mechanism blind spot for a bare,
    undiacritized alpha's true (here, long) vowel length; fixed via
    forms: overrides, confirmed against Perseids Morpheus."""
    assert "δικαία" in gi.generate("δίκαιος", "NSF")
    assert "δίκαια" not in gi.generate("δίκαιος", "NSF")
    assert "δικαίας" in gi.generate("δίκαιος", "GSF")
    assert "δικαίαν" in gi.generate("δίκαιος", "ASF")
    assert "δικαίας" in gi.generate("δίκαιος", "APF")
    assert "δικαίων" in gi.generate("δίκαιος", "GPF")
    assert "δικαιῶν" not in gi.generate("δίκαιος", "GPF")


def test_2_2_two_termination(gi):
    """ἄδικος — masc and fem nominative singular are identical."""
    nsm = gi.generate("ἄδικος", "NSM")
    nsf = gi.generate("ἄδικος", "NSF")
    assert "ἄδικος" in nsm
    assert "ἄδικος" in nsf
    assert "ἄδικον" in gi.generate("ἄδικος", "NSN")


def test_3_1_3_participial_nt_stem(gi):
    """λύων — 3-1-3 participial (ντ-stem) — nom/gen singular all genders."""
    assert "λύων" in gi.generate("λύων", "NSM")
    assert "λύουσα" in gi.generate("λύων", "NSF")
    assert "λύον" in gi.generate("λύων", "NSN")
    assert "λύοντος" in gi.generate("λύων", "GSM")
    assert "λυούσης" in gi.generate("λύων", "GSF")
    assert "λύοντος" in gi.generate("λύων", "GSN")


def test_3_1_3_upsilon_stem(gi):
    """ταχύς — 3-1-3 upsilon-stem — masc/fem nominative singular."""
    assert "ταχύς" in gi.generate("ταχύς", "NSM")
    assert "ταχεῖα" in gi.generate("ταχύς", "NSF")
    assert "ταχύ" in gi.generate("ταχύς", "NSN")


def test_3_1_3_upsilon_stem_masc_dative_and_plural(gi):
    """ταχύς -- masculine dative singular and plural are the -ε- stem forms, not ταχύες, ταχύων (and so not the adverb ταχύως)."""
    expected = {"DSM": "ταχεῖ", "NPM": "ταχεῖς", "GPM": "ταχέων", "DPM": "ταχέσι(ν)", "APM": "ταχεῖς"}
    for key, form in expected.items():
        assert set(gi.generate("ταχύς", key)) == {form}, key


def test_3_3_sigma_stem(gi):
    """ἀληθής — 3-3 sigma-stem — neuter nominative singular is ες-form."""
    assert "ἀληθής" in gi.generate("ἀληθής", "NSM")
    assert "ἀληθής" in gi.generate("ἀληθής", "NSF")
    assert "ἀληθές" in gi.generate("ἀληθής", "NSN")
    assert "ἀληθοῦς" in gi.generate("ἀληθής", "GSN")
    assert "ἀληθεῖ" in gi.generate("ἀληθής", "DSN")


def test_3_3_sigma_stem_masc_oblique(gi):
    """ἀληθής — masc/fem share every oblique-case form in this declension
    (ancient-greek-backend-eee#4: masc oblique cells were previously absent
    from the paradigm entirely, only stored under the fem keys)."""
    assert "ἀληθοῦς" in gi.generate("ἀληθής", "GSM")
    assert "ἀληθεῖ" in gi.generate("ἀληθής", "DSM")
    assert "ἀληθῆ" in gi.generate("ἀληθής", "ASM")
    assert "ἀληθεῖς" in gi.generate("ἀληθής", "NPM")
    assert "ἀληθῶν" in gi.generate("ἀληθής", "GPM")
    assert "ἀληθέσι(ν)" in gi.generate("ἀληθής", "DPM")
    assert "ἀληθεῖς" in gi.generate("ἀληθής", "APM")


def test_3_3_comparative(gi):
    """μείζων — 3-3 comparative — masc/fem share nom sg, neut is distinct."""
    assert "μείζων" in gi.generate("μείζων", "NSM")
    assert "μείζων" in gi.generate("μείζων", "NSF")
    assert "μεῖζον" in gi.generate("μείζων", "NSN")
    assert "μείζονος" in gi.generate("μείζων", "GSM")


def test_3_3_comparative_fem_oblique(gi):
    """ancient-greek-backend-eee#11: DSF/ASF were missing from μείζων's
    entry entirely (masc equivalents already present) -- comparatives
    genuinely share every case between masc/fem, so these should be
    identical to the masc forms, not merely reachable via a fallback."""
    assert "μείζονι" in gi.generate("μείζων", "DSF")
    assert "μείζονα" in gi.generate("μείζων", "ASF")


def test_2_1_2_pronominal_neuter(gi):
    """αὐτός — pronominal-declension neuter singular has no final -ν
    (αὐτό, not αὐτόν), unlike a regular 2-1-2 adjective (ἀγαθόν)."""
    assert "αὐτό" in gi.generate("αὐτός", "NSN")
    assert "αὐτό" in gi.generate("αὐτός", "ASN")
    assert "αὐτόν" not in gi.generate("αὐτός", "NSN")
    assert "αὐτόν" not in gi.generate("αὐτός", "ASN")


def test_unknown_adjective_lemma(gi):
    """Unknown lemma returns empty dict."""
    result = gi.generate("ἄγνωστος_not_in_lexicon", "NSM")
    assert result == {}
