#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd34f5679

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_cabal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Distribution (Cabal's package descriptions), many of which are its own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import itertools  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.Control.Lens import over  #12 (line in Coconut source)
from prelude.Control.Lens import toListOf  #12 (line in Coconut source)
from prelude.Control.Lens import view  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV2_2  #13 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #13 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import cabalSpecLatest  #13 (line in Coconut source)
from prelude.Distribution.Compiler import GHC  #18 (line in Coconut source)
from prelude.Distribution.Compiler import CompilerId  #18 (line in Coconut source)
from prelude.Distribution.Compiler import CompilerInfo  #18 (line in Coconut source)
from prelude.Distribution.Compiler import Eta  #18 (line in Coconut source)
from prelude.Distribution.FieldGrammar import CommaVCat  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import Token  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import alaList  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import booleanFieldDef  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import freeTextField  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import monoidalField  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import optionalField  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import parseFieldGrammar  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import prettyFieldGrammar  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import record  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import takeFields  #19 (line in Coconut source)
from prelude.Distribution.FieldGrammar import uniqueField  #19 (line in Coconut source)
from prelude.Distribution.Fields import CommentBefore  #33 (line in Coconut source)
from prelude.Distribution.Fields import Field  #33 (line in Coconut source)
from prelude.Distribution.Fields import NoComment  #33 (line in Coconut source)
from prelude.Distribution.Fields import Section  #33 (line in Coconut source)
from prelude.Distribution.Fields import fromParsecFields  #33 (line in Coconut source)
from prelude.Distribution.Fields import readFields  #33 (line in Coconut source)
from prelude.Distribution.Fields import runParseResult  #33 (line in Coconut source)
from prelude.Distribution.Fields import showFields  #33 (line in Coconut source)
from prelude.Distribution.Fields import showPError  #33 (line in Coconut source)
from prelude.Distribution.Fields import showPWarning  #33 (line in Coconut source)
from prelude.Distribution.Fields.ConfVar import parseConditionConfVarFromClause  #45 (line in Coconut source)
from prelude.Distribution.License import GPL  #46 (line in Coconut source)
from prelude.Distribution.License import License  #46 (line in Coconut source)
from prelude.Distribution.License import licenseFromSPDX  #46 (line in Coconut source)
from prelude.Distribution.License import licenseToSPDX  #46 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.PackageDescription")  # NOQA (all of it is tested)  #47 (line in Coconut source)
from prelude.Distribution.PackageDescription import *  # NOQA (all of it is tested)  #47 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #47 (line in Coconut source)
from prelude.Distribution.PackageDescription.Configuration import extractConditions  #48 (line in Coconut source)
from prelude.Distribution.PackageDescription.Configuration import finalizePD  #48 (line in Coconut source)
from prelude.Distribution.PackageDescription.Configuration import flattenPackageDescription  #48 (line in Coconut source)
from prelude.Distribution.PackageDescription.Configuration import parseCondition  #48 (line in Coconut source)
from prelude.Distribution.PackageDescription.Parsec import parseGenericPackageDescription  #54 (line in Coconut source)
from prelude.Distribution.PackageDescription.Parsec import parseGenericPackageDescriptionMaybe  #54 (line in Coconut source)
from prelude.Distribution.PackageDescription.Parsec import parseHookedBuildInfo  #54 (line in Coconut source)
from prelude.Distribution.PackageDescription.Parsec import scanSpecVersion  #54 (line in Coconut source)
from prelude.Distribution.PackageDescription.PrettyPrint import showGenericPackageDescription  #60 (line in Coconut source)
from prelude.Distribution.PackageDescription.PrettyPrint import showHookedBuildInfo  #60 (line in Coconut source)
from prelude.Distribution.PackageDescription.PrettyPrint import showPackageDescription  #60 (line in Coconut source)
from prelude.Distribution.PackageDescription.PrettyPrint import writeGenericPackageDescription  #60 (line in Coconut source)
from prelude.Distribution.Parsec import eitherParsec  #66 (line in Coconut source)
from prelude.Distribution.Parsec import explicitEitherParsec  #66 (line in Coconut source)
from prelude.Distribution.Parsec import simpleParsec  #66 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #67 (line in Coconut source)
from prelude.Distribution.SPDX import AnyLicense  #68 (line in Coconut source)
from prelude.Distribution.SPDX import LicenseId  #68 (line in Coconut source)
from prelude.Distribution.System import X86_64  #69 (line in Coconut source)
from prelude.Distribution.System import Linux  #69 (line in Coconut source)
from prelude.Distribution.System import OS  #69 (line in Coconut source)
from prelude.Distribution.System import Platform  #69 (line in Coconut source)
from prelude.Distribution.System import Windows  #69 (line in Coconut source)
from prelude.Distribution.Types.ComponentRequestedSpec import ComponentRequestedSpec  #70 (line in Coconut source)
from prelude.Distribution.Types.ComponentRequestedSpec import OneComponentRequestedSpec  #70 (line in Coconut source)
from prelude.Distribution.Types.DependencySatisfaction import Satisfied  #74 (line in Coconut source)
from prelude.Distribution.Types.DependencySatisfaction import Unsatisfied  #74 (line in Coconut source)
from prelude.Distribution.Types.MissingDependencyReason import MissingPackage  #75 (line in Coconut source)
from prelude.Distribution.Types.PackageVersionConstraint import PackageVersionConstraint  #76 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Version")  # NOQA (all of it is tested)  #77 (line in Coconut source)
from prelude.Distribution.Version import *  # NOQA (all of it is tested)  #77 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #77 (line in Coconut source)
import prelude.Distribution.Types.Lens as L  #78 (line in Coconut source)
from prelude.Language.Haskell.Extension import DisableExtension  #79 (line in Coconut source)
from prelude.Language.Haskell.Extension import EnableExtension  #79 (line in Coconut source)
from prelude.Language.Haskell.Extension import Extension  #79 (line in Coconut source)
from prelude.Language.Haskell.Extension import Language  #79 (line in Coconut source)
from prelude.Language.Haskell.Extension import UnknownExtension  #79 (line in Coconut source)
from prelude.tests.cabal_examples import ERRORS  #86 (line in Coconut source)
from prelude.tests.cabal_examples import PRINTED  #86 (line in Coconut source)
from prelude.tests.cabal_examples import WARNED  #86 (line in Coconut source)


def parsed(source: _coconut.typing.Union[str, bytes]) -> GenericPackageDescription:  #89 (line in Coconut source)
    """The package that the source describes."""  #90 (line in Coconut source)
    written = source if (isinstance)(source, bytes) else T.cast(str, source).encode()  #91 (line in Coconut source)
    found: T.Any = runParseResult(parseGenericPackageDescription(written))[1]  #92 (line in Coconut source)
    assert found, found  #93 (line in Coconut source)
    return found.x  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def version(s: str) -> Version:  #97 (line in Coconut source)
    return _coconut_tail_call_of(mkVersion)([int(part) for part in s.split(".")])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(version)  #97 (line in Coconut source)


def vrange(s: str) -> VersionRange:  #100 (line in Coconut source)
    found: T.Any = eitherParsec(VersionRange, s)  #101 (line in Coconut source)
    assert found, found  #102 (line in Coconut source)
    return found.x  #103 (line in Coconut source)


# Cabal's own examples:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrange)  #100 (line in Coconut source)


@pytest.mark.parametrize("name", ERRORS)  #109 (line in Coconut source)
def test_errors(name):  #110 (line in Coconut source)
    source, expected = ERRORS[name]  #111 (line in Coconut source)
    _, result = runParseResult(  #112 (line in Coconut source)
        parseGenericPackageDescription(source.lstrip("\n").encode()))  #113 (line in Coconut source)
    assert (isinstance)(result, Left)  #115 (line in Coconut source)
    shown = [showPError(name + ".cabal", e.perror) + "\n" for e in result.x[1]]  #116 (line in Coconut source)
    assert "".join(shown) == expected[1:]  #117 (line in Coconut source)



@pytest.mark.parametrize("name", PRINTED)  #120 (line in Coconut source)
def test_printed(name):  #121 (line in Coconut source)
    source, expected = PRINTED[name]  #122 (line in Coconut source)
    warnings, result = runParseResult(  #123 (line in Coconut source)
        parseGenericPackageDescription(source[1:].encode()))  #124 (line in Coconut source)
    assert (isinstance)(result, Right)  #126 (line in Coconut source)
    shown = [showPWarning(name + ".cabal", w.pwarning) + "\n" for w in warnings]  #127 (line in Coconut source)
    printed = showGenericPackageDescription(result.x)  #128 (line in Coconut source)
    assert "".join(shown) + printed == expected[1:]  #129 (line in Coconut source)
    assert parsed(printed) == result.x  #130 (line in Coconut source)



@pytest.mark.parametrize("name", WARNED)  #133 (line in Coconut source)
def test_warnings(name):  #134 (line in Coconut source)
    warnings, result = runParseResult(parseGenericPackageDescription(WARNED[name]))  #135 (line in Coconut source)
    assert (isinstance)(result, Right)  #136 (line in Coconut source)
    # (most of these files are for so old a format that they get this one too)
    types = [type(w.pwarning.pwarningType).__name__ for w in warnings]  #138 (line in Coconut source)
    assert [tp for tp in types if tp != "PWTVersionOperator"] == [name,]  #139 (line in Coconut source)


# Versions:



def test_versions():  #145 (line in Coconut source)
    assert show(version("1.2.3")) == "mkVersion [1,2,3]"  #146 (line in Coconut source)
    assert version("1.2") < version("1.2.0") < version("1.10")  #147 (line in Coconut source)
    assert prettyShow(version("1.2")) == "1.2"  #148 (line in Coconut source)
    assert versionNumbers(alterVersion(lambda xs: [*xs, 7], version("1"))) == [1, 7]  #149 (line in Coconut source)
    assert simpleParsec(Version, "01") == nothing  #150 (line in Coconut source)
    assert simpleParsec(Version, "1.2-tag") == Just(version("1.2"))  #151 (line in Coconut source)



@pytest.mark.parametrize(  #154 (line in Coconut source)
    "written, printed", [  #155 (line in Coconut source)
        (">=1.2 && <2 || ==3.*", ">=1.2 && <2 || >=3 && <4"),  #157 (line in Coconut source)
        ("^>=1.2.3", "^>=1.2.3"),  #158 (line in Coconut source)
        ("== { 1.2, 1.3 }", "==1.2 || ==1.3"),  #159 (line in Coconut source)
        ("^>= { 1.2, 1.3.1 }", "^>=1.2 || ^>=1.3.1"),  #160 (line in Coconut source)
        (">=1.2 && (<3 || >5.1)", ">=1.2 && (<3 || >5.1)")])  #161 (line in Coconut source)
def test_ranges_are_read_and_printed(written, printed):  #164 (line in Coconut source)
    found = vrange(written)  #165 (line in Coconut source)
    assert prettyShow(found) == printed  #166 (line in Coconut source)
    assert vrange(printed) == found  #167 (line in Coconut source)



@pytest.mark.parametrize("wrong", ["foo", ">=01", "==1.2 &&", ">= 1.2.*", "^>=1.*"])  #170 (line in Coconut source)
def test_not_a_range(wrong):  #171 (line in Coconut source)
    assert (isinstance)(eitherParsec(VersionRange, wrong), Left)  #172 (line in Coconut source)



_VERSIONS = [  #175 (line in Coconut source)
    mkVersion(numbers)  #176 (line in Coconut source)
    for size in (1, 2, 3)  #177 (line in Coconut source)
    for numbers in itertools.product(range(3), repeat=size)]  #178 (line in Coconut source)

_SIMPLE_RANGES = [  #181 (line in Coconut source)
    op(v)  #182 (line in Coconut source)
    for op in (  #183 (line in Coconut source)
        thisVersion,  #184 (line in Coconut source)
        laterVersion,  #185 (line in Coconut source)
        orLaterVersion,  #186 (line in Coconut source)
        earlierVersion,  #187 (line in Coconut source)
        majorBoundVersion)  #188 (line in Coconut source)
    for v in _VERSIONS[1:10:2]]  #190 (line in Coconut source)


def members(vr: VersionRange) -> _coconut.typing.Sequence[bool]:  #194 (line in Coconut source)
    return [withinRange(v, vr) for v in _VERSIONS]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(members)  #194 (line in Coconut source)


def test_ranges_against_their_members():  #197 (line in Coconut source)
    pairs = list(itertools.product(_SIMPLE_RANGES, repeat=2))  #198 (line in Coconut source)
    assert [members(unionVersionRanges(a, b)) for a, b in pairs] == [  #199 (line in Coconut source)
        [x or y for x, y in zip(members(a), members(b))] for a, b in pairs]  #200 (line in Coconut source)
    both = [intersectVersionRanges(a, b) for a, b in pairs]  #202 (line in Coconut source)
    assert [members(vr) for vr in both] == [  #203 (line in Coconut source)
        [x and y for x, y in zip(members(a), members(b))] for a, b in pairs]  #204 (line in Coconut source)
    # whatever's done to them, it's still the same versions
    assert [members(simplifyVersionRange(vr)) for vr in both] == list(map(members, both))  #207 (line in Coconut source)
    assert [members(normaliseVersionRange2(vr)) for vr in both] == list(  #208 (line in Coconut source)
        map(members, both))  #209 (line in Coconut source)
    assert all((invariantVersionIntervals(toVersionIntervals(vr)) for vr in both))  #211 (line in Coconut source)
    assert all(  #212 (line in Coconut source)
        (not any(members(vr)) or not isNoVersion(vr) for vr in both))  #213 (line in Coconut source)



def test_changing_ranges():  #217 (line in Coconut source)
    assert (  #218 (line in Coconut source)
        prettyShow(simplifyVersionRange(vrange(">=1 && >=2 && <4 && <5"))) == ">=2 && <4")  #219 (line in Coconut source)
    assert prettyShow(removeUpperBound(vrange(">=1 && <2"))) == ">=1"  #221 (line in Coconut source)
    assert prettyShow(removeLowerBound(vrange(">=1 && <2"))) == "<2"  #222 (line in Coconut source)
    assert prettyShow(transformCaret(vrange("^>=1.2.3"))) == ">=1.2.3 && <1.3"  #223 (line in Coconut source)
    assert isAnyVersion(vrange(">=0"))  #224 (line in Coconut source)
    assert isSpecificVersion(vrange("==1.1")) == Just(version("1.1"))  #225 (line in Coconut source)
    assert hasUpperBound(vrange("<3 || ==4"))  #226 (line in Coconut source)
    assert not hasUpperBound(vrange("<3 || >=4"))  #227 (line in Coconut source)


# Licenses, and other things that have names:



@pytest.mark.parametrize(  #233 (line in Coconut source)
    "expression", [  #234 (line in Coconut source)
        "MIT",  #236 (line in Coconut source)
        "(BSD-3-Clause OR Apache-2.0)",  #237 (line in Coconut source)
        "GPL-2.0-or-later WITH Bison-exception-2.2",  #238 (line in Coconut source)
        "(MIT OR ISC) AND LicenseRef-Mine",  #239 (line in Coconut source)
        "NONE"])  #240 (line in Coconut source)
def test_spdx(expression):  #243 (line in Coconut source)
    found: T.Any = eitherParsec(AnyLicense, expression)  #244 (line in Coconut source)
    assert prettyShow(found.x) == expression  #245 (line in Coconut source)



def test_licenses():  #248 (line in Coconut source)
    gpl = GPL(Just(version("3")))  #249 (line in Coconut source)
    assert simpleParsec(License, "GPL-3") == Just(gpl)  #250 (line in Coconut source)
    assert prettyShow(licenseToSPDX(gpl)) == "GPL-3.0-only"  #251 (line in Coconut source)
    assert licenseFromSPDX(licenseToSPDX(gpl)) == gpl  #252 (line in Coconut source)
    assert (isinstance)(LicenseId("MIT"), LicenseId)  #253 (line in Coconut source)



def test_names():  #256 (line in Coconut source)
    assert simpleParsec(PackageName, "foo-bar2") == Just(PackageName("foo-bar2"))  #257 (line in Coconut source)
    assert simpleParsec(PackageName, "foo-2") == nothing  #258 (line in Coconut source)
    assert simpleParsec(PackageIdentifier, "foo-bar-1.2") == Just(  #259 (line in Coconut source)
        PackageIdentifier(PackageName("foo-bar"), version("1.2")))  #260 (line in Coconut source)
    assert simpleParsec(OS, "mingw32") == Just(Windows())  #262 (line in Coconut source)
    assert simpleParsec(Language, "Haskell2010") == Just(Language("Haskell2010"))  #263 (line in Coconut source)
    assert [  #264 (line in Coconut source)
        simpleParsec(Extension, s) for s in ("GADTs", "NoGADTs", "NoSuchThing")  #265 (line in Coconut source)
        ] == [  #266 (line in Coconut source)
        Just(EnableExtension("GADTs")),  #267 (line in Coconut source)
        Just(DisableExtension("GADTs")),  #268 (line in Coconut source)
        Just(UnknownExtension("NoSuchThing"))]  #269 (line in Coconut source)



def test_dependencies():  #273 (line in Coconut source)
    found: T.Any = simpleParsec(Dependency, "foo:{bar, foo} >=1")  #274 (line in Coconut source)
    assert found.x == Dependency(  #275 (line in Coconut source)
        PackageName("foo"),  #276 (line in Coconut source)
        orLaterVersion(version("1")),  #277 (line in Coconut source)
        frozenset([LMainLibName(), LSubLibName(UnqualComponentName("bar"))]))  #278 (line in Coconut source)
    assert prettyShow(found.x) == "foo:{foo,bar} >=1"  #280 (line in Coconut source)


# Files with any fields:



def test_fields():  #286 (line in Coconut source)
    source = b"-- note\nname: x\n\nlibrary foo\n  main: a,\n        b\n  if os(linux)\n    c: d\n"  #287 (line in Coconut source)
    fields: T.Any = T.cast(T.Any, readFields(source)).x  #288 (line in Coconut source)
    assert [type(field) for field in fields] == [Field, Section]  #289 (line in Coconut source)
    assert fields[0].name.name == "name", TYPE_CHECKING or _coconut_assert_msg('fields[0].name.name == "name"', 'fields[0].name.name', fields[0].name.name)  #290 (line in Coconut source)
    assert [line.line for line in fields[1].fields[0].lines] == ["a,", "b"]  #291 (line in Coconut source)
    printed = showFields(const(NoComment()), fromParsecFields(fields))  #292 (line in Coconut source)
    assert printed == (  #293 (line in Coconut source)
        "name: x\n\nlibrary foo\n    main:\n        a,\n        b\n\n"  #294 (line in Coconut source)
        + "    if os ( linux )\n        c: d\n")  #295 (line in Coconut source)
    commented = showFields(  #297 (line in Coconut source)
        const(CommentBefore(["-- here",])), fromParsecFields(fields[:1]))  #298 (line in Coconut source)
    assert commented == "-- here\nname: x\n", TYPE_CHECKING or _coconut_assert_msg('commented == "-- here\\nname: x\\n"', 'commented', commented)  #300 (line in Coconut source)



@pytest.mark.parametrize(  #303 (line in Coconut source)
    "source", [b"a { b: c}\n", b"a\n{\n  b: c\n}\n", b"a\n  b:\n    c\n"])  #304 (line in Coconut source)
def test_layout_and_braces(source):  #306 (line in Coconut source)
    fields: T.Any = T.cast(T.Any, readFields(source)).x  #307 (line in Coconut source)
    assert showFields(const(NoComment()), fromParsecFields(fields)) == "a\n    b: c\n"  #308 (line in Coconut source)



class Server(_coconut.NamedTuple("Server", [("host", 'str'), ("ports", '_coconut.typing.Sequence[str]'), ("verbose", 'bool'), ("owner", 'T.Any'), ("about", 'T.Any')])):  #311 (line in Coconut source)
    __slots__ = ()  #311 (line in Coconut source)
    _coconut_is_data = True  #311 (line in Coconut source)
    __match_args__ = ('host', 'ports', 'verbose', 'owner', 'about')  #311 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #311 (line in Coconut source)
    def __eq__(self, other):  #311 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #311 (line in Coconut source)
    def __hash__(self):  #311 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        host: str  #311 (line in Coconut source)
        ports: _coconut.typing.Sequence[str]  #311 (line in Coconut source)
        verbose: bool  #311 (line in Coconut source)
        owner: T.Any  #311 (line in Coconut source)
        about: T.Any  #311 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #311 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #311 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #311 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #311 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #311 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, ports, verbose, owner, about,) = _coconut.data_field_getters(5)  #311 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #311 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'ports', 'verbose', 'owner', 'about'))  #311 (line in Coconut source)


_server = record(  #320 (line in Coconut source)
    Server,  #321 (line in Coconut source)
    host=uniqueField("host", Token),  #322 (line in Coconut source)
    ports=monoidalField("ports", alaList(CommaVCat, Token)),  #323 (line in Coconut source)
    verbose=booleanFieldDef("verbose", False),  #324 (line in Coconut source)
    owner=optionalField("owner", PackageName),  #325 (line in Coconut source)
    about=freeTextField("about"))  #326 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def server(source: bytes) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #330 (line in Coconut source)
    fields, _ = takeFields(T.cast(T.Any, readFields(source)).x)  #331 (line in Coconut source)
    return _coconut_tail_call_of(runParseResult)(parseFieldGrammar(cabalSpecLatest, fields, _server))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(server)  #330 (line in Coconut source)


def test_a_grammar():  #335 (line in Coconut source)
    warnings, result = server(  #336 (line in Coconut source)
        b"host: example.org\nports: 80, 443\nports: 8080\nverbose: True\n"  #337 (line in Coconut source)
        + b"about:\n  one\n  .\n  two\nsize: 3\n")  #338 (line in Coconut source)
    expected = Server(  #340 (line in Coconut source)
        "example.org", ["80", "443", "8080"], True, nothing, Just("one\n.\ntwo"))  #341 (line in Coconut source)
    assert result == Right(expected)  #343 (line in Coconut source)
    assert [w.pwarning.pwarningMessage for w in warnings] == ['Unknown field: "size"',]  #344 (line in Coconut source)
    printed = showFields(  #345 (line in Coconut source)
        const(NoComment()), prettyFieldGrammar(cabalSpecLatest, _server, expected))  #346 (line in Coconut source)
    assert printed == (  #348 (line in Coconut source)
        "host:    example.org\nports:\n    80,\n    443,\n    8080\n\n"  #349 (line in Coconut source)
        + "verbose: True\nabout:\n    one\n    .\n    two\n")  #350 (line in Coconut source)
    assert server(printed.encode())[1] == Right(expected)  #352 (line in Coconut source)



def test_a_grammars_errors():  #355 (line in Coconut source)
    _, result = server(b"ports: 80\nverbose: maybe\n")  #356 (line in Coconut source)
    assert [e.perror.perrorMessage for e in result.x[1]] == ['"host" field missing',]  #357 (line in Coconut source)
    _, wrong = server(b"host: x\nverbose: maybe\n")  #358 (line in Coconut source)
    assert "Not a boolean: maybe" in wrong.x[1][0].perror.perrorMessage, TYPE_CHECKING or _coconut_assert_msg('"Not a boolean: maybe" in wrong.x[1][0].perror.perrorMessage', 'wrong.x[1][0].perror.perrorMessage', wrong.x[1][0].perror.perrorMessage)  #359 (line in Coconut source)


# Packages:



_DEMO = """\
cabal-version: 3.0
name:          demo
version:       1.2
build-type:    Simple

flag fast
    default: False

flag old
    description: For old compilers.

common warnings
    ghc-options: -Wall

    if flag(old)
        cpp-options: -DOLD

library
    import:           warnings
    exposed-modules:  Demo, Demo.Extra
    default-language: Haskell2010
    build-depends:    base >=4 && <5, containers ^>=0.6

    if os(windows)
        build-depends: Win32
    elif os(linux) && impl(ghc >=9)
        build-depends: unix
    else
        other-modules: Other

    if flag(fast)
        build-depends: vector

executable demo
    main-is:       Main.hs
    build-depends: demo, base

    if os(windows)
        buildable: False

test-suite spec
    type:          exitcode-stdio-1.0
    main-is:       Spec.hs
    build-depends: hspec, base
"""  #410 (line in Coconut source)

_GHC9 = CompilerInfo(CompilerId(GHC(), version("9.4.7")))  #412 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def names(dependencies: _coconut.typing.Sequence[Dependency]) -> _coconut.typing.Sequence[str]:  #415 (line in Coconut source)
    return _coconut_tail_call_of(sorted)((d.depPkgName.unPackageName for d in dependencies))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(names)  #415 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def finalized(  #419 (line in Coconut source)
    missing: _coconut.typing.Sequence[str]=(),  #420 (line in Coconut source)
    flags: FlagAssignment=mkFlagAssignment([]),  #421 (line in Coconut source)
    requested: T.Any=ComponentRequestedSpec(False, False),  #422 (line in Coconut source)
    system: T.Any=Linux(),  #423 (line in Coconut source)
    compiler: CompilerInfo=_GHC9,  #424 (line in Coconut source)
    constraints: _coconut.typing.Sequence[PackageVersionConstraint]=()  #425 (line in Coconut source)
    ) -> T.Any:  #426 (line in Coconut source)
    return _coconut_tail_call_of(finalizePD)(  #427 (line in Coconut source)
        flags,  #428 (line in Coconut source)
        requested,  #429 (line in Coconut source)
        lambda d: (  #430 (line in Coconut source)
            Unsatisfied(MissingPackage())  #431 (line in Coconut source)
            if d.depPkgName.unPackageName in missing  #432 (line in Coconut source)
            else Satisfied()),  #433 (line in Coconut source)
        Platform(X86_64(), system),  #435 (line in Coconut source)
        compiler,  #436 (line in Coconut source)
        constraints,  #437 (line in Coconut source)
        parsed(_DEMO))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalized)  #419 (line in Coconut source)


def test_a_package():  #442 (line in Coconut source)
    demo = parsed(_DEMO)  #443 (line in Coconut source)
    assert demo.packageDescription.package.pkgName == PackageName("demo")  #444 (line in Coconut source)
    assert prettyShow(demo.packageDescription.package) == "demo-1.2"  #445 (line in Coconut source)
    assert [f.flagName.unFlagName for f in demo.genPackageFlags] == ["fast", "old"]  #446 (line in Coconut source)
    assert [f.flagDefault for f in demo.genPackageFlags] == [False, True]  #447 (line in Coconut source)
    library: T.Any = demo.condLibrary.x  # type: ignore  #448 (line in Coconut source)
    assert library.condTreeData.libBuildInfo.options.ghc == ["-Wall",]  #449 (line in Coconut source)
    assert len(library.condTreeComponents) == 3  #450 (line in Coconut source)
    assert parsed(showGenericPackageDescription(demo)) == demo  #451 (line in Coconut source)
    assert parseGenericPackageDescriptionMaybe(b"name: 7") == nothing  #452 (line in Coconut source)



def test_finalized():  #455 (line in Coconut source)
    package, flags = finalized().x  #456 (line in Coconut source)
    library = package.library.x  #457 (line in Coconut source)
    assert names(library.libBuildInfo.targetBuildDepends) == [  #458 (line in Coconut source)
        "base",  #459 (line in Coconut source)
        "containers",  #460 (line in Coconut source)
        "unix"]  #461 (line in Coconut source)
    assert library.libBuildInfo.cppOptions == ["-DOLD",]  #463 (line in Coconut source)
    assert unFlagAssignment(flags) == [  #464 (line in Coconut source)
        (FlagName("fast"), False),  #465 (line in Coconut source)
        (FlagName("old"), True)]  #466 (line in Coconut source)
    assert "if " not in showPackageDescription(package)  #468 (line in Coconut source)



def test_finalized_elsewhere():  #471 (line in Coconut source)
    package, _ = finalized(system=Windows()).x  #472 (line in Coconut source)
    assert names(package.library.x.libBuildInfo.targetBuildDepends) == (sorted)(["base", "containers", "Win32"])  #473 (line in Coconut source)
    assert not package.executables[0].buildInfo.buildable  #478 (line in Coconut source)
    other, _ = finalized(  #479 (line in Coconut source)
        compiler=CompilerInfo(CompilerId(Eta(), version("0.8")))  #480 (line in Coconut source)
        ).x  #481 (line in Coconut source)
    assert prettyShow(other.library.x.libBuildInfo.otherModules[0]) == "Other"  #482 (line in Coconut source)
    # a compiler that can do what another one can
    like, _ = finalized(  #484 (line in Coconut source)
        compiler=CompilerInfo(  #485 (line in Coconut source)
            CompilerId(Eta(), version("0.8")), [CompilerId(GHC(), version("9")),])  #486 (line in Coconut source)
        ).x  #488 (line in Coconut source)
    assert "unix" in names(like.library.x.libBuildInfo.targetBuildDepends)  #489 (line in Coconut source)



def test_missing_dependencies():  #492 (line in Coconut source)
    found = finalized(missing=["containers", "hspec"])  #493 (line in Coconut source)
    assert (isinstance)(found, Left)  #494 (line in Coconut source)
    assert names([m.dependency for m in found.x]) == ["containers",]  #495 (line in Coconut source)
    with_tests = finalized(  #496 (line in Coconut source)
        missing=["hspec",], requested=ComponentRequestedSpec(True, False))  #497 (line in Coconut source)
    assert names([m.dependency for m in with_tests.x]) == ["hspec",]  #499 (line in Coconut source)
    assert (isinstance)(finalized(missing=["hspec",]), Right)  #500 (line in Coconut source)
    only = OneComponentRequestedSpec(CLibName(LMainLibName()))  #501 (line in Coconut source)
    assert (isinstance)(finalized(missing=["hspec",], requested=only), Right)  #502 (line in Coconut source)



def test_chosen_flags():  #505 (line in Coconut source)
    fast = mkFlagAssignment([(FlagName("fast"), True),])  #506 (line in Coconut source)
    package, flags = finalized(flags=fast).x  #507 (line in Coconut source)
    assert "vector" in names(package.library.x.libBuildInfo.targetBuildDepends)  #508 (line in Coconut source)
    assert lookupFlagAssignment(FlagName("fast"), flags) == Just(True)  #509 (line in Coconut source)
    assert (isinstance)(finalized(missing=["vector",], flags=fast), Left)  #510 (line in Coconut source)



def test_flags_that_are_tried():  #513 (line in Coconut source)
    source = b"""cabal-version: 3.0
name: x
version: 1
flag new
  default: True
library
  if flag(new)
    build-depends: new
  else
    build-depends: old
"""  #524 (line in Coconut source)
    found: T.Any = (  #525 (line in Coconut source)
        finalizePD(  #526 (line in Coconut source)
            mkFlagAssignment([]),  #527 (line in Coconut source)
            ComponentRequestedSpec(False, False),  #528 (line in Coconut source)
            lambda d: (  #529 (line in Coconut source)
                Satisfied()  #530 (line in Coconut source)
                if d.depPkgName.unPackageName == "old"  #531 (line in Coconut source)
                else Unsatisfied(MissingPackage())),  #532 (line in Coconut source)
            Platform(X86_64(), Linux()),  #534 (line in Coconut source)
            _GHC9, [],  #535 (line in Coconut source)
            parsed(source)))  #537 (line in Coconut source)
    package, flags = found.x  #540 (line in Coconut source)
    assert names(package.library.x.libBuildInfo.targetBuildDepends) == ["old",]  #541 (line in Coconut source)
    assert lookupFlagAssignment(FlagName("new"), flags) == Just(False)  #542 (line in Coconut source)



def test_constraints():  #545 (line in Coconut source)
    narrow = PackageVersionConstraint(PackageName("containers"), vrange("<0.6.5"))  #546 (line in Coconut source)
    package, _ = finalized(constraints=[narrow,]).x  #547 (line in Coconut source)
    containers: T.Any = [  #548 (line in Coconut source)
        d  #549 (line in Coconut source)
        for d in package.library.x.libBuildInfo.targetBuildDepends  #550 (line in Coconut source)
        if d.depPkgName.unPackageName == "containers"  #551 (line in Coconut source)
        ][0]  #552 (line in Coconut source)
    assert withinRange(version("0.6.4"), containers.depVerRange)  #553 (line in Coconut source)
    assert not withinRange(version("0.6.7"), containers.depVerRange)  #554 (line in Coconut source)



def test_flattened():  #557 (line in Coconut source)
    package = flattenPackageDescription(parsed(_DEMO))  #558 (line in Coconut source)
    assert names(package.library.x.libBuildInfo.targetBuildDepends) == sorted(["base", "containers", "Win32", "unix", "vector"])  # type: ignore  #559 (line in Coconut source)



def test_conditions():  #564 (line in Coconut source)
    found: T.Any = parseConditionConfVarFromClause(  #565 (line in Coconut source)
        b"if flag(a) && !os(linux) || impl(ghc >= 9)")  #566 (line in Coconut source)
    assert show(found.x) == (  #568 (line in Coconut source)
        'COr (CAnd (Var (PackageFlag_ (FlagName "a"))) (CNot (Var (OS_ Linux)))) '  #569 (line in Coconut source)
        + "(Var (Impl GHC (OrLaterVersion (mkVersion [9]))))")  #570 (line in Coconut source)
    assert (  #572 (line in Coconut source)
        explicitEitherParsec(  #573 (line in Coconut source)
            parseCondition, "flag(a) && !os(linux) || impl(ghc >= 9)")  #574 (line in Coconut source)
        == found)  #576 (line in Coconut source)
    buildable = extractConditions(((lambda _coconut_obj: _coconut_obj.buildable) if TYPE_CHECKING else _coconut.operator.attrgetter("buildable")), parsed(_DEMO))  #578 (line in Coconut source)
    assert len(buildable) == 3  #579 (line in Coconut source)



def test_lenses():  #582 (line in Coconut source)
    demo = parsed(_DEMO)  #583 (line in Coconut source)
    infos = toListOf(L.traverseBuildInfos, demo)  #584 (line in Coconut source)
    assert sum(("-Wall" in info.options.ghc for info in infos)) == 1  #585 (line in Coconut source)
    renamed = over(  #586 (line in Coconut source)
        _coconut_forward_compose(L.pkgName, L.package, L.packageDescription), const(PackageName("other")), demo)  #587 (line in Coconut source)
    assert view(_coconut_forward_compose(L.pkgVersion, L.package, L.packageDescription), renamed) == version(  #589 (line in Coconut source)
        "1.2")  #590 (line in Coconut source)
    assert renamed.packageDescription.package.pkgName == PackageName("other")  #592 (line in Coconut source)
    strict = over(_coconut_forward_compose(L.ccOptions, L.traverseBuildInfos), lambda xs: [*xs, "-O2"], demo)  #593 (line in Coconut source)
    assert all(  #594 (line in Coconut source)
        (info.ccOptions == ["-O2",] for info in toListOf(L.traverseBuildInfos, strict)))  #595 (line in Coconut source)



def test_old_files_without_sections():  #599 (line in Coconut source)
    old = parsed(  #600 (line in Coconut source)
        b"name: old\nversion: 1\nbuild-depends: base\nexposed-modules: A\n\n"  #601 (line in Coconut source)
        + b"executable: run\nmain-is: Run.hs\n\nexecutable: other\nmain-is: Other.hs\n")  #602 (line in Coconut source)
    library: T.Any = old.condLibrary.x  # type: ignore  #604 (line in Coconut source)
    assert names(library.condTreeData.libBuildInfo.targetBuildDepends) == ["base",]  #605 (line in Coconut source)
    assert [prettyShow(name) for name, _ in old.condExecutables] == ["run", "other"]  #606 (line in Coconut source)
    assert [  #607 (line in Coconut source)
        names(tree.condTreeData.buildInfo.targetBuildDepends)  #608 (line in Coconut source)
        for _, tree in old.condExecutables  #609 (line in Coconut source)
        ] == [["base",], ["base",]]  #610 (line in Coconut source)



def test_internal_libraries():  #613 (line in Coconut source)
    source = b"""cabal-version: 2.0
name: x
version: 1
build-type: Simple
library part
  exposed-modules: Part
library
  build-depends: part, base
"""  #622 (line in Coconut source)
    found = parsed(source)  #623 (line in Coconut source)
    library: T.Any = found.condLibrary.x  # type: ignore  #624 (line in Coconut source)
    own = library.condTreeData.libBuildInfo.targetBuildDepends[0]  #625 (line in Coconut source)
    assert own.depPkgName == PackageName("x")  #626 (line in Coconut source)
    assert own.depLibraries == {LSubLibName(UnqualComponentName("part"))}  #627 (line in Coconut source)
    assert "        part,\n" in showGenericPackageDescription(found)  #628 (line in Coconut source)



def test_scanned_version():  #631 (line in Coconut source)
    assert scanSpecVersion(b"Cabal-Version : 3.0\nname: x") == Just(version("3.0"))  #632 (line in Coconut source)
    assert scanSpecVersion(b"name: x\ncabal-version: 3.0") == nothing  #633 (line in Coconut source)
    assert CabalSpecV2_2() < CabalSpecV3_0()  #634 (line in Coconut source)



def test_hooked_build_info():  #637 (line in Coconut source)
    source = b"extra-libraries: m\nexecutable: foo\nld-options: -lx\n  -ly\n"  #638 (line in Coconut source)
    found: T.Any = runParseResult(parseHookedBuildInfo(source))[1]  #639 (line in Coconut source)
    library, executables = found.x  #640 (line in Coconut source)
    assert library.x.extraLibs == ["m",]  #641 (line in Coconut source)
    assert [(prettyShow(name), info.ldOptions) for name, info in executables] == [  #642 (line in Coconut source)
        ("foo", ["-lx", "-ly"]),]  #643 (line in Coconut source)
    assert showHookedBuildInfo(found.x) == (  #645 (line in Coconut source)
        "extra-libraries: m\n\nexecutable: foo\n    ld-options: -lx -ly\n")  #646 (line in Coconut source)



def test_written(tmp_path):  #650 (line in Coconut source)
    path = tmp_path / "demo.cabal"  #651 (line in Coconut source)
    demo = parsed(_DEMO)  #652 (line in Coconut source)
    unIO(writeGenericPackageDescription(str(path), demo))  #653 (line in Coconut source)
    assert parsed(path.read_bytes()) == demo  #654 (line in Coconut source)



def test_shown():  #657 (line in Coconut source)
    assert show(parsed(_DEMO).packageDescription.package) == (  #658 (line in Coconut source)
        'PackageIdentifier {pkgName = PackageName "demo", pkgVersion = mkVersion [1,2]}')  #659 (line in Coconut source)
