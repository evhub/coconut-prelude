#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x174249c7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/PackageDescription/Parsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.PackageDescription.Parsec: reads .cabal files.

    result = parseGenericPackageDescription(source)
    warnings, description = runParseResult(result)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from enum import Enum  #9 (line in Coconut source)

from prelude.Control.Lens import over  #11 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_0  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_2  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_24  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV2_2  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_4  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_8  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import cabalSpecFromVersionDigits  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import cabalSpecLatest  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import cabalSpecToVersionDigits  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import specHasCommonStanzas  #12 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import specHasElif  #12 (line in Coconut source)
from prelude.Distribution.FieldGrammar import CommaFSep  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import FieldGrammar  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import MkSection  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import SpecVersion  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import Token  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import alaList  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import fieldGrammarKnownFieldList  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import parseFieldGrammar  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import partitionFields  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import runFieldParser  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import runFieldParser_  #27 (line in Coconut source)
from prelude.Distribution.FieldGrammar import takeFields  #27 (line in Coconut source)
from prelude.Distribution.Fields.ConfVar import parseConditionConfVar  #41 (line in Coconut source)
from prelude.Distribution.Fields.Field import AnyField  #42 (line in Coconut source)
from prelude.Distribution.Fields.Field import Field  #42 (line in Coconut source)
from prelude.Distribution.Fields.Field import FieldLine  #42 (line in Coconut source)
from prelude.Distribution.Fields.Field import Name  #42 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgName  #42 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgOther  #42 (line in Coconut source)
from prelude.Distribution.Fields.Field import Section  #42 (line in Coconut source)
from prelude.Distribution.Fields.Field import SectionArg  #42 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import LexWarning  #52 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import toPWarnings  #52 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import ParseResult  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import _traverse  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import parseFailure  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import parseFatalFailure  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import parseWarning  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import parseWarnings  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import recoverWith  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import runParseResult  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import setCabalSpecVersion  #53 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import withoutWarnings  #53 (line in Coconut source)
from prelude.Distribution.Fields.Parser import readFields_  #65 (line in Coconut source)
from prelude.Distribution.PackageDescription.Configuration import freeVars  #66 (line in Coconut source)
from prelude.Distribution.PackageDescription.Configuration import transformAllBuildInfos  #66 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import BenchmarkStanza  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import TestSuiteStanza  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import benchmarkFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import buildInfoFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import executableFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import flagFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import foreignLibFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import libraryFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import packageDescriptionFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import setupBInfoFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import sourceRepoFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import testSuiteFieldGrammar  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import validateBenchmark  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import validateTestSuite  #70 (line in Coconut source)
from prelude.Distribution.PackageDescription.Quirks import patchQuirks  #86 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #87 (line in Coconut source)
from prelude.Distribution.Parsec import simpleParsec  #87 (line in Coconut source)
from prelude.Distribution.Parsec.Position import Position  #88 (line in Coconut source)
from prelude.Distribution.Parsec.Position import incPos  #88 (line in Coconut source)
from prelude.Distribution.Parsec.Position import zeroPos  #88 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTInvalidSubsection  #89 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTNewSyntax  #89 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTOldSyntax  #89 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTQuirkyCabalFile  #89 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTTrailingFields  #89 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTUTF  #89 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTUnknownField  #89 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTUnknownSection  #89 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #99 (line in Coconut source)
from prelude.Distribution.Types.Benchmark import emptyBenchmark  #100 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkType import knownBenchmarkTypes  #101 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #102 (line in Coconut source)
from prelude.Distribution.Types.BuildType import Custom  #103 (line in Coconut source)
from prelude.Distribution.Types.BuildType import Hooks  #103 (line in Coconut source)
from prelude.Distribution.Types.CondTree import CondBranch  #104 (line in Coconut source)
from prelude.Distribution.Types.CondTree import CondTree  #104 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import ConfVar  #105 (line in Coconut source)
from prelude.Distribution.Types.Dependency import Dependency  #106 (line in Coconut source)
from prelude.Distribution.Types.Executable import Executable  #107 (line in Coconut source)
from prelude.Distribution.Types.Flag import FlagName  #108 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import ForeignLib  #109 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import ForeignLibTypeUnknown  #110 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import knownForeignLibTypes  #110 (line in Coconut source)
from prelude.Distribution.Types.GenericPackageDescription import GenericPackageDescription  #114 (line in Coconut source)
from prelude.Distribution.Types.HookedBuildInfo import HookedBuildInfo  #117 (line in Coconut source)
from prelude.Distribution.Types.Lens import buildInfo  #118 (line in Coconut source)
from prelude.Distribution.Types.Library import Library  #119 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LMainLibName  #120 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LSubLibName  #120 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LibraryName  #120 (line in Coconut source)
from prelude.Distribution.Types.LibraryVisibility import LibraryVisibilityPrivate  #121 (line in Coconut source)
from prelude.Distribution.Types.LibraryVisibility import LibraryVisibilityPublic  #121 (line in Coconut source)
from prelude.Distribution.Types.Mixin import Mixin  #125 (line in Coconut source)
from prelude.Distribution.Types.Mixin import mkMixin  #125 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import PackageDescription  #126 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import buildType  #126 (line in Coconut source)
from prelude.Distribution.Types.SourceRepo import RepoHead  #127 (line in Coconut source)
from prelude.Distribution.Types.SourceRepo import RepoKind  #127 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import emptyTestSuite  #128 (line in Coconut source)
from prelude.Distribution.Types.TestType import knownTestTypes  #129 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #130 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import packageNameToUnqualComponentName  #130 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #134 (line in Coconut source)
from prelude.Distribution.Types.Version import mkVersion  #134 (line in Coconut source)
from prelude.Distribution.Types.Version import versionNumbers  #134 (line in Coconut source)
from prelude.Text.Parsec import errorPos  #135 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  #135 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  #135 (line in Coconut source)
from prelude.base.classes import mappend  #136 (line in Coconut source)
from prelude.base.do_notation import do  #137 (line in Coconut source)
from prelude.base.foldable import traverse  #138 (line in Coconut source)
from prelude.base.show import show  #139 (line in Coconut source)
from prelude.base.types import Just  #140 (line in Coconut source)
from prelude.base.types import Left  #140 (line in Coconut source)
from prelude.base.types import Maybe  #140 (line in Coconut source)
from prelude.base.types import Nothing  #140 (line in Coconut source)
from prelude.base.types import Right  #140 (line in Coconut source)
from prelude.base.types import either  #140 (line in Coconut source)
from prelude.base.types import maybe  #140 (line in Coconut source)
from prelude.base.types import nothing  #140 (line in Coconut source)

if TYPE_CHECKING:  #142 (line in Coconut source)
    _Fields = _coconut.TypeAliasType("_Fields", '_coconut.typing.Sequence[AnyField[Position]]')  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    _Fields = _coconut_type_alias('_Fields', '_coconut.typing.Sequence[AnyField[Position]]', _coconut.globals())  #142 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #143 (line in Coconut source)
if TYPE_CHECKING:  #143 (line in Coconut source)
    _Tree = _coconut.TypeAliasType("_Tree", 'CondTree[ConfVar, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    _Tree = _coconut_type_alias('_Tree', 'CondTree[ConfVar, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #143 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def _done(x: _coconut_typevar_A_1) -> ParseResult[_coconut_typevar_A_1]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(ParseResult)(Just(x))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #146 (line in Coconut source)


_VERSIONS = (  #149 (line in Coconut source)
    "Current cabal-version values are listed at "  #150 (line in Coconut source)
    + "https://cabal.readthedocs.io/en/stable/file-format-changelog.html.")  #151 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def _as_spec(version: Maybe[Version]) -> ParseResult[Maybe[CabalSpecVersion]]:  #155 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #155 (line in Coconut source)
            if _coconut.isinstance(version, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(version, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #155 (line in Coconut source)
                pass  #155 (line in Coconut source)
            else:  #155 (line in Coconut source)
                _coconut.match_must_be_total(version)  #155 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #157 (line in Coconut source)
        if _coconut.is_instance(version, _coconut_case_instance_0):  #157 (line in Coconut source)
            return _done(nothing)  #157 (line in Coconut source)
        if _coconut.isinstance(version, Just):  #158 (line in Coconut source)
            _coconut_case_version_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(version))[0]  #158 (line in Coconut source)
            return maybe(  #158 (line in Coconut source)
                parseFatalFailure(  #159 (line in Coconut source)
                    zeroPos,  #160 (line in Coconut source)
                    "Unsupported cabal format version in cabal-version field: "  #161 (line in Coconut source)
                    + f"{prettyShow(_coconut_case_version_0)}.\n{_VERSIONS}"),  #162 (line in Coconut source)
                lambda known: _done(Just(known)),  #164 (line in Coconut source)
                cabalSpecFromVersionDigits(versionNumbers(_coconut_case_version_0)))  #165 (line in Coconut source)


        raise _coconut.NotImplementedError  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('1 version', {"version": 'Maybe[Version]', "return": 'ParseResult[Maybe[CabalSpecVersion]]'})  #155 (line in Coconut source)
    def _as_spec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not _coconut_match_check_0:  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #157 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_0 = True  #157 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #157 (line in Coconut source)
                        _coconut_match_check_0 = None  #157 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)

                return _coconut_tail_call_of(_done)(nothing)  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #158 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_3[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #158 (line in Coconut source)
                        _coconut_match_check_0 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                version = _coconut_match_set_name_version  #158 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #158 (line in Coconut source)
                    parseFatalFailure(  #159 (line in Coconut source)
                        zeroPos,  #160 (line in Coconut source)
                        "Unsupported cabal format version in cabal-version field: "  #161 (line in Coconut source)
                        + f"{prettyShow(version)}.\n{_VERSIONS}"),  #162 (line in Coconut source)
                    lambda known: _done(Just(known)),  #164 (line in Coconut source)
                    cabalSpecFromVersionDigits(versionNumbers(version)))  #165 (line in Coconut source)



        if not _coconut_match_check_0:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_spec', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #155 (line in Coconut source)




def _invalid_utf8(source: bytes) -> _coconut.typing.Optional[int]:  #169 (line in Coconut source)
    """
    Where there's something that isn't in UTF-8.
    """  #172 (line in Coconut source)
    try:  #173 (line in Coconut source)
        source.decode("utf-8")  #174 (line in Coconut source)
    except UnicodeDecodeError as err:  #175 (line in Coconut source)
        return err.start  #176 (line in Coconut source)
    return None  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invalid_utf8)  #169 (line in Coconut source)


@do  #180 (line in Coconut source)
@_coconut_lazy_annotated  #181 (line in Coconut source)
async def parseGenericPackageDescription(  #181 (line in Coconut source)
    source: bytes  #182 (line in Coconut source)
    ) -> ParseResult[GenericPackageDescription]:  #183 (line in Coconut source)
    """
    parseGenericPackageDescription :: ByteString -> ParseResult src GenericPackageDescription
    """  #186 (line in Coconut source)
    patched, contents = patchQuirks(source)  #187 (line in Coconut source)
    scanned = scanSpecVersion(contents)  #188 (line in Coconut source)
    await setCabalSpecVersion(scanned)  #189 (line in Coconut source)
    version = await _as_spec(scanned)  #190 (line in Coconut source)
    fields, warnings = await _fields_of(contents)  #191 (line in Coconut source)
    await (  #192 (line in Coconut source)
        parseWarning(zeroPos, PWTQuirkyCabalFile(), "Legacy cabal file")  #193 (line in Coconut source)
        if patched  #194 (line in Coconut source)
        else _done(()))  #195 (line in Coconut source)
    return _parse_description(version, warnings, _invalid_utf8(contents), fields)  #197 (line in Coconut source)



@_coconut_tco  #200 (line in Coconut source)
def _fields_of(source: bytes) -> ParseResult[(_coconut.typing.Tuple[_Fields, _coconut.typing.Sequence[LexWarning]])]:  #200 (line in Coconut source)
    _coconut_case_match_to_0 = readFields_(source)  #201 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
    if TYPE_CHECKING:  #202 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #202 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #202 (line in Coconut source)
        found = _coconut.unmatched  #202 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #202 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #202 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_4[0]  #202 (line in Coconut source)
            _coconut_case_match_check_0 = True  #202 (line in Coconut source)
    if _coconut_case_match_check_0:  #202 (line in Coconut source)
        found = _coconut_match_set_name_found  #202 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #202 (line in Coconut source)
        return _coconut_tail_call_of(_done)(found)  #203 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #204 (line in Coconut source)
        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #204 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #204 (line in Coconut source)
            err = _coconut.unmatched  #204 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #204 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #204 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_5[0]  #204 (line in Coconut source)
                _coconut_case_match_check_0 = True  #204 (line in Coconut source)
        if _coconut_case_match_check_0:  #204 (line in Coconut source)
            err = _coconut_match_set_name_err  #204 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #204 (line in Coconut source)
            pos = errorPos(err)  #205 (line in Coconut source)
            return _coconut_tail_call_of(parseFatalFailure)(  #206 (line in Coconut source)
                Position(sourceLine(pos), sourceColumn(pos)), show(err))  #207 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #201 (line in Coconut source)
                _coconut.match_already_handled()  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #201 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #200 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def parseGenericPackageDescriptionMaybe(  #211 (line in Coconut source)
    source: bytes  #212 (line in Coconut source)
    ) -> Maybe[GenericPackageDescription]:  #213 (line in Coconut source)
    """
    parseGenericPackageDescriptionMaybe :: ByteString -> Maybe GenericPackageDescription
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #217 (line in Coconut source)
        const(nothing), Just, runParseResult(parseGenericPackageDescription(source))[1])  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseGenericPackageDescriptionMaybe)  #211 (line in Coconut source)


class Syntax(Enum):  #222 (line in Coconut source)
    """
    Whether a file has sections, as those since 1.2 should.
    """  #225 (line in Coconut source)

    OLD = 0  #227 (line in Coconut source)
    NEW = 1  #228 (line in Coconut source)


@do  #231 (line in Coconut source)
@_coconut_lazy_annotated  #232 (line in Coconut source)
async def _version_in_field(  #232 (line in Coconut source)
    found: _coconut.typing.Sequence[T.Any]  #233 (line in Coconut source)
    ) -> ParseResult[CabalSpecVersion]:  #234 (line in Coconut source)
    """
    The version of the format, if it isn't in the first line.
    """  #237 (line in Coconut source)
    if not found:  #238 (line in Coconut source)
        return _done(CabalSpecV1_0())  #239 (line in Coconut source)
    field = found[-1]  #240 (line in Coconut source)
    version = await withoutWarnings(  #241 (line in Coconut source)
        runFieldParser(field.ann, SpecVersion.parser, CabalSpecV1_24(), field.lines))  #242 (line in Coconut source)
    await (  #244 (line in Coconut source)
        parseFailure(  #245 (line in Coconut source)
            field.ann,  #246 (line in Coconut source)
            "cabal-version should be at the beginning of the file starting "  #247 (line in Coconut source)
            + f"with spec version 2.2.\n{_VERSIONS}")  #248 (line in Coconut source)
        if version >= CabalSpecV2_2()  #250 (line in Coconut source)
        else _done(()))  #251 (line in Coconut source)
    return _done(version)  #253 (line in Coconut source)



@do  #256 (line in Coconut source)
@_coconut_lazy_annotated  #257 (line in Coconut source)
async def _parse_description(  #257 (line in Coconut source)
    scanned: Maybe[CabalSpecVersion],  #258 (line in Coconut source)
    warnings: _coconut.typing.Sequence[LexWarning],  #259 (line in Coconut source)
    invalid: _coconut.typing.Optional[int],  #260 (line in Coconut source)
    all_fields: _Fields  #261 (line in Coconut source)
    ) -> ParseResult[GenericPackageDescription]:  #262 (line in Coconut source)
    await parseWarnings(toPWarnings(warnings))  #263 (line in Coconut source)
    await (  #264 (line in Coconut source)
        parseWarning(  #265 (line in Coconut source)
            zeroPos, PWTUTF(), f"UTF8 encoding problem at byte offset {invalid}")  #266 (line in Coconut source)
        if invalid is not None  #268 (line in Coconut source)
        else _done(()))  #269 (line in Coconut source)
    syntax, in_sections = sectionizeFields(all_fields)  #271 (line in Coconut source)
    fields, sections = takeFields(in_sections)  #272 (line in Coconut source)
    version: CabalSpecVersion = await maybe(  #273 (line in Coconut source)
        _version_in_field(fields.get("cabal-version", ())), _done, scanned)  #274 (line in Coconut source)
    await setCabalSpecVersion(Just(mkVersion(cabalSpecToVersionDigits(version))))  #276 (line in Coconut source)
    package: PackageDescription = await (  #277 (line in Coconut source)
        parseFieldGrammar(version, fields, packageDescriptionFieldGrammar))  #278 (line in Coconut source)
    shown = lambda x: prettyShow(SpecVersion.printer(version, x))  #280 (line in Coconut source)
    await (  #281 (line in Coconut source)
        _done(())  #282 (line in Coconut source)
        if package.specVersion == version  #283 (line in Coconut source)
        else parseFailure(  #284 (line in Coconut source)
            zeroPos,  #285 (line in Coconut source)
            "Scanned and parsed cabal-versions don't match "  #286 (line in Coconut source)
            + f"{shown(version)} /= {shown(package.specVersion)}"))  #287 (line in Coconut source)
    await _check_syntax(syntax, package.specVersion, shown(package.specVersion))  #290 (line in Coconut source)
    found = await _all_sections(version, package, sections)  #291 (line in Coconut source)
    generic = _with_internal_libraries(version, found)  #292 (line in Coconut source)
    await _check_flags(generic)  #293 (line in Coconut source)
    await _check_setup(generic.packageDescription)  #294 (line in Coconut source)
    return _done(generic)  #295 (line in Coconut source)



@_coconut_tco  #298 (line in Coconut source)
def _check_syntax(  #298 (line in Coconut source)
    syntax: Syntax,  #299 (line in Coconut source)
    version: CabalSpecVersion,  #300 (line in Coconut source)
    shown: str  #301 (line in Coconut source)
    ) -> ParseResult[T.Any]:  #302 (line in Coconut source)
    if syntax == Syntax.NEW and version < CabalSpecV1_2():  #310 (line in Coconut source)
        return _coconut_tail_call_of(parseWarning)(  #304 (line in Coconut source)
                zeroPos,  #305 (line in Coconut source)
                PWTNewSyntax(),  #306 (line in Coconut source)
                "A package using section syntax must specify at least\n"  #307 (line in Coconut source)
                + "'cabal-version: >= 1.2'.")  #308 (line in Coconut source)
    if syntax == Syntax.OLD and version >= CabalSpecV1_2():  #317 (line in Coconut source)
        return _coconut_tail_call_of(parseWarning)(  #311 (line in Coconut source)
                zeroPos,  #312 (line in Coconut source)
                PWTOldSyntax(),  #313 (line in Coconut source)
                f"A package using 'cabal-version: {shown}' must use section syntax. "  #314 (line in Coconut source)
                + "See the Cabal user guide for details.")  #315 (line in Coconut source)
    return _coconut_tail_call_of(_done)(())  #318 (line in Coconut source)


# Sections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_syntax)  #298 (line in Coconut source)


class _Sections(_coconut.NamedTuple("_Sections", [("generic", 'GenericPackageDescription'), ("commons", 'T.Mapping[str, _Tree[BuildInfo]]')])):  #325 (line in Coconut source)
    """
    What was in the sections so far, and the common stanzas by their names.
    """  #331 (line in Coconut source)


    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('generic', 'commons')  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        generic: GenericPackageDescription  #325 (line in Coconut source)
        commons: T.Mapping[str, _Tree[BuildInfo]]  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (generic, commons,) = _coconut.data_field_getters(2)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('generic', 'commons'))  #325 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def _all_sections(  #334 (line in Coconut source)
    version: CabalSpecVersion,  #335 (line in Coconut source)
    package: PackageDescription,  #336 (line in Coconut source)
    sections: _Fields  #337 (line in Coconut source)
    ) -> ParseResult[GenericPackageDescription]:  #338 (line in Coconut source)
    return _coconut_tail_call_of(reduce(  #339 (line in Coconut source)
        lambda state, section: state.__bind__(_coconut_complex_partial(_section, {0: version, 2: section}, 3, ())),  #340 (line in Coconut source)
        sections,  #341 (line in Coconut source)
        _done(_Sections(GenericPackageDescription(package), {}))  #342 (line in Coconut source)
        ).__fmap__)(((lambda _coconut_obj: _coconut_obj.generic) if TYPE_CHECKING else _coconut.operator.attrgetter("generic")))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_sections)  #334 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _appended(state: _Sections, field: str, x: T.Any) -> _Sections:  #346 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(  #347 (line in Coconut source)
        generic=state.generic._replace(**{field: [*getattr(state.generic, field), x]}))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_appended)  #346 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _with_package(  #352 (line in Coconut source)
    state: _Sections,  #353 (line in Coconut source)
    change: _coconut.typing.Callable[[PackageDescription], PackageDescription]  #354 (line in Coconut source)
    ) -> _Sections:  #355 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(  #356 (line in Coconut source)
        generic=state.generic._replace(  #357 (line in Coconut source)
            packageDescription=change(state.generic.packageDescription)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_package)  #352 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def _warn_unless(  #363 (line in Coconut source)
    fine: bool,  #364 (line in Coconut source)
    pos: Position,  #365 (line in Coconut source)
    message: str,  #366 (line in Coconut source)
    x:  #367 (line in Coconut source)
    _coconut_typevar_A_2) -> ParseResult[_coconut_typevar_A_2]:  #368 (line in Coconut source)
    if fine:  #369 (line in Coconut source)
        return _coconut_tail_call_of(_done)(x)  #369 (line in Coconut source)
    return _coconut_tail_call_of(parseFailure(pos, message).__fmap__)(const(x))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warn_unless)  #363 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _section(version: CabalSpecVersion, state: _Sections, section: AnyField[Position]) -> ParseResult[_Sections]:  #372 (line in Coconut source)
        """
    What a section adds to the state.
    """  #372 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #372 (line in Coconut source)
            if _coconut.isinstance(section, _coconut.unhandled_data_type(Field, 2)[0] or Field) and _coconut.isinstance(section, _coconut.unhandled_data_type(Section, 3)[0] or Section):  #372 (line in Coconut source)
                pass  #372 (line in Coconut source)
            elif _coconut.isinstance(section, _coconut.unhandled_data_type(Field, 2)[0] or Field):  #372 (line in Coconut source)
                _coconut.match_unhandled(section)  #372 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(section))[0]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Name, 2)[0] or Name):  #372 (line in Coconut source)
                    pass  #372 (line in Coconut source)
                else:  #372 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #372 (line in Coconut source)
            elif _coconut.isinstance(section, _coconut.unhandled_data_type(Section, 3)[0] or Section):  #372 (line in Coconut source)
                _coconut.match_unhandled(section)  #372 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Section)(section))[0]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Name, 2)[0] or Name):  #372 (line in Coconut source)
                    pass  #372 (line in Coconut source)
                else:  #372 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #372 (line in Coconut source)
            else:  #372 (line in Coconut source)
                _coconut.match_must_be_total(section)  #372 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Section, 'Section', 3)  # type: _coconut_matched_fields  #389 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #389 (line in Coconut source)
        if _coconut.isinstance(section, Field) and _coconut.bool():  #383 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(section))[0]  #383 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Name)  #383 (line in Coconut source)
            _coconut_case_pos_0 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_0))[0]  #383 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_0))[1]  #383 (line in Coconut source)
            return parseWarning(  #383 (line in Coconut source)
                _coconut_case_pos_0,  #384 (line in Coconut source)
                PWTTrailingFields(),  #385 (line in Coconut source)
                f"Ignoring trailing fields after sections: {show(_coconut_case_name_0)}"  #386 (line in Coconut source)
                ).__fmap__(const(state))  #387 (line in Coconut source)

        if _coconut.isinstance(section, Section) and _coconut.bool():  #389 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Section)(section))[0]  #389 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Name)  #389 (line in Coconut source)
            _coconut_case_pos_1 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_1))[0]  #389 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_1))[1]  #389 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Section)(section))[1]  #389 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Section)(section))[2]  #389 (line in Coconut source)
            kind = _COMPONENTS.get(_coconut_case_name_1)  #390 (line in Coconut source)
            if kind is not None and (_coconut_case_name_1 != "library" or args):  #391 (line in Coconut source)
                return _component(version, state, kind, _coconut_case_pos_1, args, fields)  #392 (line in Coconut source)
            if _coconut_case_name_1 in _SECTIONS and not (_coconut_case_name_1 == "custom-setup" and args):  #393 (line in Coconut source)
                return _SECTIONS[_coconut_case_name_1](version, state, _coconut_case_pos_1, args, fields)  #394 (line in Coconut source)
            return parseWarning(  #395 (line in Coconut source)
                _coconut_case_pos_1, PWTUnknownSection(), f"Ignoring section: {show(_coconut_case_name_1)}"  #396 (line in Coconut source)
                ).__fmap__(const(state))  #397 (line in Coconut source)


        raise _coconut.NotImplementedError  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('3 version, state, section', {"version": 'CabalSpecVersion', "state": '_Sections', "section": 'AnyField[Position]', "return": 'ParseResult[_Sections]'})  #372 (line in Coconut source)
    def _section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
        """
    What a section adds to the state.
    """  #372 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_sentinel  #372 (line in Coconut source)
        if not _coconut_match_check_1:  #383 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #383 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #383 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #383 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Field, 'Field', 2)  # type: _coconut_matched_fields  #383 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #383 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #383 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name)):  #383 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_9, Name, 'Name', 2)  # type: _coconut_matched_fields  #383 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #383 (line in Coconut source)
                                _coconut_match_set_name_pos = _coconut_match_temp_6[0]  #383 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_6[1]  #383 (line in Coconut source)
                                if not _coconut_match_kwargs:  #383 (line in Coconut source)
                                    _coconut_match_check_1 = True  #383 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #383 (line in Coconut source)
                                _coconut_match_check_1 = None  #383 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_9, Name, 'Name', 2, ())  #383 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #383 (line in Coconut source)
                        _coconut_match_check_1 = None  #383 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Field, 'Field', 2, ())  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)
                state = _coconut_match_set_name_state  #383 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #383 (line in Coconut source)
                name = _coconut_match_set_name_name  #383 (line in Coconut source)

                return _coconut_tail_call_of(parseWarning(  #383 (line in Coconut source)
                    pos,  #384 (line in Coconut source)
                    PWTTrailingFields(),  #385 (line in Coconut source)
                    f"Ignoring trailing fields after sections: {show(name)}"  #386 (line in Coconut source)
                    ).__fmap__)(const(state))  #387 (line in Coconut source)


        if not _coconut_match_check_1:  #389 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("version" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #389 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Section if TYPE_CHECKING or _coconut_type(Section) is _coconut_type else _coconut_checkable(Section)):  #389 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Section, 'Section', 3)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #389 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #389 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_11[1]  #389 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_11[2]  #389 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_6 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name))):  #389 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Name, 'Name', 2) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #389 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #389 (line in Coconut source)
                                _coconut_match_set_name_pos = _coconut_match_temp_13[0]  #389 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_13[1]  #389 (line in Coconut source)
                                if not _coconut_match_kwargs:  #389 (line in Coconut source)
                                    _coconut_match_check_1 = True  #389 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #389 (line in Coconut source)
                                _coconut_match_check_1 = None  #389 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_12, Name, 'Name', 2, ())  #389 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #389 (line in Coconut source)
                        _coconut_match_check_1 = None  #389 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Section, 'Section', 3, ())  #389 (line in Coconut source)
            if _coconut_match_check_1:  #389 (line in Coconut source)
                version = _coconut_match_set_name_version  #389 (line in Coconut source)
                state = _coconut_match_set_name_state  #389 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #389 (line in Coconut source)
                name = _coconut_match_set_name_name  #389 (line in Coconut source)
                args = _coconut_match_set_name_args  #389 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #389 (line in Coconut source)

                kind = _COMPONENTS.get(name)  #390 (line in Coconut source)
                if kind is not None and (name != "library" or args):  #391 (line in Coconut source)
                    return _coconut_tail_call_of(_component)(version, state, kind, pos, args, fields)  #392 (line in Coconut source)
                if name in _SECTIONS and not (name == "custom-setup" and args):  #393 (line in Coconut source)
                    return _coconut_tail_call_of(_SECTIONS[name])(version, state, pos, args, fields)  #394 (line in Coconut source)
                return _coconut_tail_call_of(parseWarning(  #395 (line in Coconut source)
                    pos, PWTUnknownSection(), f"Ignoring section: {show(name)}"  #396 (line in Coconut source)
                    ).__fmap__)(const(state))  #397 (line in Coconut source)



        if not _coconut_match_check_1:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _section', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #372 (line in Coconut source)




@do  #400 (line in Coconut source)
@_coconut_lazy_annotated  #401 (line in Coconut source)
async def _common(  #401 (line in Coconut source)
    version: CabalSpecVersion,  #402 (line in Coconut source)
    state: _Sections,  #403 (line in Coconut source)
    pos: Position,  #404 (line in Coconut source)
    args: _coconut.typing.Sequence[SectionArg[Position]],  #405 (line in Coconut source)
    fields: _Fields  #406 (line in Coconut source)
    ) -> ParseResult[_Sections]:  #407 (line in Coconut source)
    if not specHasCommonStanzas(version):  #408 (line in Coconut source)
        return parseWarning(  #409 (line in Coconut source)
            pos,  #410 (line in Coconut source)
            PWTUnknownSection(),  #411 (line in Coconut source)
            "Ignoring section: common. You should set cabal-version: 2.2 or larger "  #412 (line in Coconut source)
            + "to use common stanzas."  #413 (line in Coconut source)
            ).__fmap__(const(state))  #414 (line in Coconut source)
    name = await _name_of(pos, args)  #415 (line in Coconut source)
    tree = await _tree_with_commons(  #416 (line in Coconut source)
        version, buildInfoFieldGrammar, ident, state.commons, fields)  #417 (line in Coconut source)
    return _warn_unless(  #419 (line in Coconut source)
        name not in state.commons,  #420 (line in Coconut source)
        pos,  #421 (line in Coconut source)
        f"Duplicate common stanza: {name}",  #422 (line in Coconut source)
        state._replace(commons={name: tree, **state.commons}))  #423 (line in Coconut source)



@do  #427 (line in Coconut source)
@_coconut_lazy_annotated  #428 (line in Coconut source)
async def _main_library(  #428 (line in Coconut source)
    version: CabalSpecVersion,  #429 (line in Coconut source)
    state: _Sections,  #430 (line in Coconut source)
    pos: Position,  #431 (line in Coconut source)
    _args: _coconut.typing.Sequence[SectionArg[Position]],  #432 (line in Coconut source)
    fields: _Fields  #433 (line in Coconut source)
    ) -> ParseResult[_Sections]:  #434 (line in Coconut source)
    await _warn_unless(  #435 (line in Coconut source)
        not state.generic.condLibrary,  #436 (line in Coconut source)
        pos,  #437 (line in Coconut source)
        "Multiple main libraries; have you forgotten to specify a name for an "  #438 (line in Coconut source)
        + "internal library?", ())  #439 (line in Coconut source)
    library = await _tree_with_commons(  #442 (line in Coconut source)
        version,  #443 (line in Coconut source)
        libraryFieldGrammar(LMainLibName()),  #444 (line in Coconut source)
        _coconut_partial(_library_from, LMainLibName()),  #445 (line in Coconut source)
        state.commons,  #446 (line in Coconut source)
        fields)  #447 (line in Coconut source)
    return _done(  #449 (line in Coconut source)
        state._replace(generic=state.generic._replace(condLibrary=Just(library))))  #450 (line in Coconut source)



@do  #454 (line in Coconut source)
@_coconut_lazy_annotated  #455 (line in Coconut source)
async def _flag(  #455 (line in Coconut source)
    version: CabalSpecVersion,  #456 (line in Coconut source)
    state: _Sections,  #457 (line in Coconut source)
    pos: Position,  #458 (line in Coconut source)
    args: _coconut.typing.Sequence[SectionArg[Position]],  #459 (line in Coconut source)
    fields: _Fields  #460 (line in Coconut source)
    ) -> ParseResult[_Sections]:  #461 (line in Coconut source)
    written = await _name_of(pos, args)  #462 (line in Coconut source)
    name = await recoverWith(  #463 (line in Coconut source)
        runFieldParser_([pos,], parsec(FlagName), version, written), FlagName(""))  #464 (line in Coconut source)
    flag = await _only_fields(version, fields, flagFieldGrammar(name))  #466 (line in Coconut source)
    return _done(_appended(state, "genPackageFlags", flag))  #467 (line in Coconut source)



@_coconut_tco  #470 (line in Coconut source)
def _custom_setup(  #470 (line in Coconut source)
    version: CabalSpecVersion,  #471 (line in Coconut source)
    state: _Sections,  #472 (line in Coconut source)
    _pos: Position,  #473 (line in Coconut source)
    _args: _coconut.typing.Sequence[SectionArg[Position]],  #474 (line in Coconut source)
    fields: _Fields  #475 (line in Coconut source)
    ) -> ParseResult[_Sections]:  #476 (line in Coconut source)
    return _coconut_tail_call_of(_only_fields(version, fields, setupBInfoFieldGrammar(False)).__fmap__)(  #477 (line in Coconut source)
        lambda setup: _with_package(state, _coconut.operator.methodcaller("_replace", setupBuildInfo=Just(setup))))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_custom_setup)  #470 (line in Coconut source)


if TYPE_CHECKING:  #482 (line in Coconut source)
    @_coconut_tco  #482 (line in Coconut source)
    def _repo_kind(version: CabalSpecVersion, pos: Position, args: _coconut.typing.Sequence[SectionArg[Position]]) -> ParseResult[RepoKind]:  #482 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, SecArgName, 'SecArgName', 2)  # type: _coconut_matched_fields  #488 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #488 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #488 (line in Coconut source)
            _coconut_case_item_2 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #488 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, SecArgName)  #488 (line in Coconut source)
            _coconut_case_pos_2 = _coconut.data_fields_tuple(_coconut.fields_of(SecArgName)(_coconut_case_item_2))[0]  #488 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(SecArgName)(_coconut_case_item_2))[1]  #488 (line in Coconut source)
            return recoverWith(  #488 (line in Coconut source)
                runFieldParser_([_coconut_case_pos_2,], parsec(RepoKind), version, name),  #489 (line in Coconut source)
                T.cast(RepoKind, RepoHead()))  #490 (line in Coconut source)
        return parseFailure(  #492 (line in Coconut source)
            pos,  #493 (line in Coconut source)
            f"Invalid source-repository kind {show(args)}"  #494 (line in Coconut source)
            if args  #495 (line in Coconut source)
            else "'source-repository' requires exactly one argument"  #496 (line in Coconut source)
            ).__fmap__(const(T.cast(RepoKind, RepoHead())))  #497 (line in Coconut source)


else:  #482 (line in Coconut source)
    @_coconut_tco  #482 (line in Coconut source)
    @_coconut_match_params('0 version, pos, args', {"version": 'CabalSpecVersion', "pos": 'Position', "args": '_coconut.typing.Sequence[SectionArg[Position]]', "return": 'ParseResult[RepoKind]'})  #482 (line in Coconut source)
    def _repo_kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #482 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #482 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
        if not _coconut_match_check_2:  #488 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("version" not in _coconut_match_kwargs):  #488 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #488 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #488 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #488 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14[0]  #488 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, SecArgName if TYPE_CHECKING or _coconut_type(SecArgName) is _coconut_type else _coconut_checkable(SecArgName)):  #488 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SecArgName, 'SecArgName', 2)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #488 (line in Coconut source)
                            _coconut_match_set_name_pos = _coconut_match_temp_16[0]  #488 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_16[1]  #488 (line in Coconut source)
                            if not _coconut_match_kwargs:  #488 (line in Coconut source)
                                _coconut_match_check_2 = True  #488 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #488 (line in Coconut source)
                            _coconut_match_check_2 = None  #488 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_15, SecArgName, 'SecArgName', 2, ())  #488 (line in Coconut source)
            if _coconut_match_check_2:  #488 (line in Coconut source)
                version = _coconut_match_set_name_version  #488 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #488 (line in Coconut source)
                name = _coconut_match_set_name_name  #488 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #488 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(version, _, [SecArgName(pos, name)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #488 (line in Coconut source)

                return _coconut_tail_call_of(recoverWith)(  #488 (line in Coconut source)
                    runFieldParser_([pos,], parsec(RepoKind), version, name),  #489 (line in Coconut source)
                    T.cast(RepoKind, RepoHead()))  #490 (line in Coconut source)

        if not _coconut_match_check_2:  #492 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #492 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #492 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_17  #492 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #492 (line in Coconut source)
                if not _coconut_match_kwargs:  #492 (line in Coconut source)
                    _coconut_match_check_2 = True  #492 (line in Coconut source)
            if _coconut_match_check_2:  #492 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #492 (line in Coconut source)
                args = _coconut_match_set_name_args  #492 (line in Coconut source)

                return _coconut_tail_call_of(parseFailure(  #492 (line in Coconut source)
                    pos,  #493 (line in Coconut source)
                    f"Invalid source-repository kind {show(args)}"  #494 (line in Coconut source)
                    if args  #495 (line in Coconut source)
                    else "'source-repository' requires exactly one argument"  #496 (line in Coconut source)
                    ).__fmap__)(const(T.cast(RepoKind, RepoHead())))  #497 (line in Coconut source)



        if not _coconut_match_check_2:  #482 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _repo_kind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #482 (line in Coconut source)




@do  #500 (line in Coconut source)
@_coconut_lazy_annotated  #501 (line in Coconut source)
async def _source_repository(  #501 (line in Coconut source)
    version: CabalSpecVersion,  #502 (line in Coconut source)
    state: _Sections,  #503 (line in Coconut source)
    pos: Position,  #504 (line in Coconut source)
    args: _coconut.typing.Sequence[SectionArg[Position]],  #505 (line in Coconut source)
    fields: _Fields  #506 (line in Coconut source)
    ) -> ParseResult[_Sections]:  #507 (line in Coconut source)
    kind = await _repo_kind(version, pos, args)  #508 (line in Coconut source)
    repo = await _only_fields(version, fields, sourceRepoFieldGrammar(kind))  #509 (line in Coconut source)
    return _done(  #510 (line in Coconut source)
        _with_package(  #511 (line in Coconut source)
            state,  #512 (line in Coconut source)
            lambda package: package._replace(sourceRepos=[*package.sourceRepos, repo])))  #513 (line in Coconut source)



_SECTIONS: T.Dict[str, T.Any] = {  #518 (line in Coconut source)
    "common": _common,  #519 (line in Coconut source)
    "library": _main_library,  #520 (line in Coconut source)
    "flag": _flag,  #521 (line in Coconut source)
    "custom-setup": _custom_setup,  #522 (line in Coconut source)
    "source-repository": _source_repository}  #523 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #518 (line in Coconut source)


# Components:


class _Kind(_coconut.NamedTuple("_Kind", [("field", 'str'), ("grammar", '_coconut.typing.Callable[[UnqualComponentName], FieldGrammar[T.Any]]'), ("from_info", '_coconut.typing.Callable[[UnqualComponentName, BuildInfo], T.Any]'), ("validate", '_coconut.typing.Callable[[CabalSpecVersion, Position, T.Any], ParseResult[T.Any]]'), ("empty", 'T.Any'), ("has_type", '_coconut.typing.Callable[[T.Any], bool]'), ("untyped", '_coconut.typing.Callable[[CabalSpecVersion, str], str]')])):  #530 (line in Coconut source)
    """
    How a kind of component is read, and how to tell that it's complete.
    """  #543 (line in Coconut source)


    __slots__ = ()  #530 (line in Coconut source)
    _coconut_is_data = True  #530 (line in Coconut source)
    __match_args__ = ('field', 'grammar', 'from_info', 'validate', 'empty', 'has_type', 'untyped')  #530 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #530 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #530 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #530 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #530 (line in Coconut source)
    def __eq__(self, other):  #530 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #530 (line in Coconut source)
    def __hash__(self):  #530 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #530 (line in Coconut source)
    if not TYPE_CHECKING:  #530 (line in Coconut source)
        field: str  #530 (line in Coconut source)
        grammar: _coconut.typing.Callable[[UnqualComponentName], FieldGrammar[T.Any]]  #530 (line in Coconut source)
        from_info: _coconut.typing.Callable[[UnqualComponentName, BuildInfo], T.Any]  #530 (line in Coconut source)
        validate: _coconut.typing.Callable[[CabalSpecVersion, Position, T.Any], ParseResult[T.Any]]  #530 (line in Coconut source)
        empty: T.Any  #530 (line in Coconut source)
        has_type: _coconut.typing.Callable[[T.Any], bool]  #530 (line in Coconut source)
        untyped: _coconut.typing.Callable[[CabalSpecVersion, str], str]  #530 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #530 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #530 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #530 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #530 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #530 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field, grammar, from_info, validate, empty, has_type, untyped,) = _coconut.data_field_getters(7)  #530 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #530 (line in Coconut source)
    def __new__(cls,  #530 (line in Coconut source)
        field: str,  #531 (line in Coconut source)
        grammar: _coconut.typing.Callable[[UnqualComponentName], FieldGrammar[T.Any]],  #532 (line in Coconut source)
        from_info: _coconut.typing.Callable[[UnqualComponentName, BuildInfo], T.Any],  #533 (line in Coconut source)
        validate: _coconut.typing.Callable[[CabalSpecVersion, Position, T.Any], ParseResult[T.Any]]=  #534 (line in Coconut source)
            (lambda _version, _pos, x: _done(x)),  #535 (line in Coconut source)
        empty: T.Any=None,  #537 (line in Coconut source)
        has_type: _coconut.typing.Callable[[T.Any], bool]=const(True),  #538 (line in Coconut source)
        untyped: _coconut.typing.Callable[[CabalSpecVersion, str], str]=lambda _version, _name: ""):  #539 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (field, grammar, from_info, validate, empty, has_type, untyped))  #530 (line in Coconut source)
    if not TYPE_CHECKING:  #530 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3]}  #530 (line in Coconut source)
        _field_defaults = {"validate": __new__.__defaults__[0], "empty": __new__.__defaults__[1], "has_type": __new__.__defaults__[2], "untyped": __new__.__defaults__[3]}  #530 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field', 'grammar', 'from_info', 'validate', 'empty', 'has_type', 'untyped'))  #530 (line in Coconut source)

@_coconut_tco  #546 (line in Coconut source)
def _library_from(name: LibraryName, info: BuildInfo) -> Library:  #546 (line in Coconut source)
    return _coconut_tail_call_of(Library)(  #547 (line in Coconut source)
        name,  #548 (line in Coconut source)
        libVisibility=LibraryVisibilityPublic()  #549 (line in Coconut source)
        if name == LMainLibName()  #550 (line in Coconut source)
        else LibraryVisibilityPrivate(),  #551 (line in Coconut source)
        libBuildInfo=info)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_library_from)  #546 (line in Coconut source)


def _shown_types(types: _coconut.typing.Iterable[object]) -> str:  #556 (line in Coconut source)
    return ", ".join(map(prettyShow, types))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_types)  #556 (line in Coconut source)


def _untyped(  #559 (line in Coconut source)
    what: str,  #560 (line in Coconut source)
    kind: str,  #561 (line in Coconut source)
    types: _coconut.typing.Sequence[object],  #562 (line in Coconut source)
    version: CabalSpecVersion,  #563 (line in Coconut source)
    name: str  #564 (line in Coconut source)
    ) -> str:  #565 (line in Coconut source)
    return (  #566 (line in Coconut source)
        f'{what} {show(name)} is missing required field "main-is" or the field '  #567 (line in Coconut source)
        + "is not present in all conditional branches."  #568 (line in Coconut source)
        if version >= CabalSpecV3_8()  #569 (line in Coconut source)
        else (  #570 (line in Coconut source)
            f'{what} {show(name)} is missing required field "type" or the field '  #571 (line in Coconut source)
            + "is not present in all conditional branches. The "  #572 (line in Coconut source)
            + f"available {kind} types are: {_shown_types(types)}"))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_untyped)  #559 (line in Coconut source)


_COMPONENTS: T.Dict[str, _Kind] = {  #578 (line in Coconut source)
    "library": _Kind(  #579 (line in Coconut source)
        "condSubLibraries",  #580 (line in Coconut source)
        lambda name: libraryFieldGrammar(LSubLibName(name)),  #581 (line in Coconut source)
        lambda name, info: _library_from(LSubLibName(name), info)),  #582 (line in Coconut source)
    "foreign-library": _Kind(  #584 (line in Coconut source)
        "condForeignLibs",  #585 (line in Coconut source)
        foreignLibFieldGrammar,  #586 (line in Coconut source)
        lambda name, info: ForeignLib(name, foreignLibBuildInfo=info),  #587 (line in Coconut source)
        empty=ForeignLib(),  #588 (line in Coconut source)
        has_type=lambda x: x.foreignLibType != ForeignLibTypeUnknown(),  #589 (line in Coconut source)
        untyped=lambda _version, name: (  #590 (line in Coconut source)
            f'Foreign library {show(name)} is missing required field "type" or the field '  #591 (line in Coconut source)
            + "is not present in all conditional branches. The "  #592 (line in Coconut source)
            + f"available test types are: {_shown_types(knownForeignLibTypes)}")),  #593 (line in Coconut source)
    "executable": _Kind(  #596 (line in Coconut source)
        "condExecutables",  #597 (line in Coconut source)
        executableFieldGrammar,  #598 (line in Coconut source)
        lambda name, info: Executable(name, buildInfo=info)),  #599 (line in Coconut source)
    "test-suite": _Kind(  #601 (line in Coconut source)
        "condTestSuites",  #602 (line in Coconut source)
        const(testSuiteFieldGrammar),  #603 (line in Coconut source)
        lambda _name, info: TestSuiteStanza(testStanzaBuildInfo=info),  #604 (line in Coconut source)
        validateTestSuite,  #605 (line in Coconut source)
        emptyTestSuite,  #606 (line in Coconut source)
        lambda x: x.testInterface != emptyTestSuite.testInterface,  #607 (line in Coconut source)
        _coconut_partial(_untyped, "Test suite", "test", knownTestTypes)),  #608 (line in Coconut source)
    "benchmark": _Kind(  #610 (line in Coconut source)
        "condBenchmarks",  #611 (line in Coconut source)
        const(benchmarkFieldGrammar),  #612 (line in Coconut source)
        lambda _name, info: BenchmarkStanza(benchmarkStanzaBuildInfo=info),  #613 (line in Coconut source)
        validateBenchmark,  #614 (line in Coconut source)
        emptyBenchmark,  #615 (line in Coconut source)
        lambda x: x.benchmarkInterface != emptyBenchmark.benchmarkInterface,  #616 (line in Coconut source)
        _coconut_partial(_untyped, "Benchmark", "benchmark", knownBenchmarkTypes))}  #617 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #578 (line in Coconut source)


@do  #622 (line in Coconut source)
@_coconut_lazy_annotated  #623 (line in Coconut source)
async def _component(  #623 (line in Coconut source)
    version: CabalSpecVersion,  #624 (line in Coconut source)
    state: _Sections,  #625 (line in Coconut source)
    kind: _Kind,  #626 (line in Coconut source)
    pos: Position,  #627 (line in Coconut source)
    args: _coconut.typing.Sequence[SectionArg[Position]],  #628 (line in Coconut source)
    fields: _Fields  #629 (line in Coconut source)
    ) -> ParseResult[_Sections]:  #630 (line in Coconut source)
    written = await _name_of(pos, args)  #631 (line in Coconut source)
    name = UnqualComponentName(written)  #632 (line in Coconut source)
    stanza = await _tree_with_commons(  #633 (line in Coconut source)
        version, kind.grammar(name), _coconut_partial(kind.from_info, name), state.commons, fields)  #634 (line in Coconut source)
    tree: _Tree[T.Any] = await traverse(_coconut_partial(kind.validate, version, pos), stanza)  #636 (line in Coconut source)
    return _warn_unless(  #637 (line in Coconut source)
        kind.empty is None or _on_all_branches(kind.has_type, kind.empty, tree),  #638 (line in Coconut source)
        pos,  #639 (line in Coconut source)
        kind.untyped(version, prettyShow(name)),  #640 (line in Coconut source)
        _appended(state, kind.field, (name, tree)))  #641 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #645 (line in Coconut source)

def _on_all_branches(pred: _coconut.typing.Callable[[_coconut_typevar_A_3], bool], above: _coconut_typevar_A_3, tree: _Tree[_coconut_typevar_A_3]) -> bool:  #645 (line in Coconut source)
    _coconut_where_here_0 = mappend(above, tree.condTreeData)  #653 (line in Coconut source)


    return pred(_coconut_where_here_0) or any(  #646 (line in Coconut source)
        (_on_all_branches(pred, _coconut_where_here_0, branch.condBranchIfTrue)  #647 (line in Coconut source)
        and any(  #648 (line in Coconut source)
            (_on_all_branches(pred, _coconut_where_here_0, other) for other in branch.condBranchIfFalse))  #649 (line in Coconut source)
        for branch in tree.condTreeComponents))  #651 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_all_branches)  #645 (line in Coconut source)


if TYPE_CHECKING:  #656 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    def _name_of(pos: Position, args: _coconut.typing.Sequence[SectionArg[Position]]) -> ParseResult[str]:  #656 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #658 (line in Coconut source)
        _coconut_case_item_3 = args  #658 (line in Coconut source)
        if _coconut.bool():  #658 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #658 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #658 (line in Coconut source)
            arg = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #658 (line in Coconut source)
            if not (isinstance)(arg, SecArgOther):  #658 (line in Coconut source)
                return _done(arg.arg)  #658 (line in Coconut source)
        return parseFailure(  #659 (line in Coconut source)
            pos, f"Invalid name {show(args)}" if args else "name required"  #660 (line in Coconut source)
            ).__fmap__(const(""))  #661 (line in Coconut source)


else:  #656 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    @_coconut_match_params('0 pos, args', {"pos": 'Position', "args": '_coconut.typing.Sequence[SectionArg[Position]]', "return": 'ParseResult[str]'})  #656 (line in Coconut source)
    def _name_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #656 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #656 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #656 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #656 (line in Coconut source)
        if not _coconut_match_check_3:  #658 (line in Coconut source)
            if _coconut_match_args_len == 2:  #658 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #658 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 1):  #658 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_19[0]  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_3 = True  #658 (line in Coconut source)
            if _coconut_match_check_3:  #658 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #658 (line in Coconut source)
                if not (isinstance)(arg, SecArgOther):  #658 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #658 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [arg] if not arg `isinstance` SecArgOther)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #658 (line in Coconut source)

                    return _coconut_tail_call_of(_done)(arg.arg)  #658 (line in Coconut source)
                else:  #658 (line in Coconut source)
                    _coconut_match_check_3 = False  #658 (line in Coconut source)

        if not _coconut_match_check_3:  #659 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #659 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #659 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_20  #659 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_21  #659 (line in Coconut source)
                if not _coconut_match_kwargs:  #659 (line in Coconut source)
                    _coconut_match_check_3 = True  #659 (line in Coconut source)
            if _coconut_match_check_3:  #659 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #659 (line in Coconut source)
                args = _coconut_match_set_name_args  #659 (line in Coconut source)

                return _coconut_tail_call_of(parseFailure(  #659 (line in Coconut source)
                    pos, f"Invalid name {show(args)}" if args else "name required"  #660 (line in Coconut source)
                    ).__fmap__)(const(""))  #661 (line in Coconut source)



        if _coconut_match_check_3 is False:  #656 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_of', _coconut_match_args, _coconut_match_kwargs)  #656 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #665 (line in Coconut source)

@do  #664 (line in Coconut source)
@_coconut_lazy_annotated  #665 (line in Coconut source)
async def _only_fields(  #665 (line in Coconut source)
    version: CabalSpecVersion,  #666 (line in Coconut source)
    all_fields: _Fields,  #667 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_4]  #668 (line in Coconut source)
    ) -> ParseResult[_coconut_typevar_A_4]:  #669 (line in Coconut source)
    """
    A section that has only fields.
    """  #672 (line in Coconut source)
    fields, sections = partitionFields(all_fields)  #673 (line in Coconut source)
    await _traverse(  #674 (line in Coconut source)
        _invalid_subsection, [section for run in sections for section in run])  #675 (line in Coconut source)
    return parseFieldGrammar(version, fields, grammar)  #677 (line in Coconut source)



@_coconut_tco  #680 (line in Coconut source)
def _invalid_subsection(section: MkSection[Position]) -> ParseResult[T.Any]:  #680 (line in Coconut source)
    return _coconut_tail_call_of(parseFailure)(section.name.ann, f"invalid subsection {show(section.name.name)}")  #681 (line in Coconut source)


# Components' fields, with conditions and imports:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invalid_subsection)  #680 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #687 (line in Coconut source)
if TYPE_CHECKING:  #687 (line in Coconut source)
    class _coconut_data_fields__Reader(_coconut.typing.Tuple['CabalSpecVersion', 'FieldGrammar[_coconut_typevar_A_5]', '_coconut.typing.Callable[[BuildInfo], _coconut_typevar_A_5]', 'T.Mapping[str, _Tree[BuildInfo]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #687 (line in Coconut source)
        __match_args__ = ('version', 'grammar', 'from_info', 'commons')  #687 (line in Coconut source)
        def __new__(cls,  #687 (line in Coconut source)
            version: 'CabalSpecVersion',  #688 (line in Coconut source)
            grammar: 'FieldGrammar[_coconut_typevar_A_5]',  #689 (line in Coconut source)
            from_info: '_coconut.typing.Callable[[BuildInfo], _coconut_typevar_A_5]',  #690 (line in Coconut source)
            commons: 'T.Mapping[str, _Tree[BuildInfo]]'):  #691 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #687 (line in Coconut source)
        @_coconut.property  #687 (line in Coconut source)
        def version(self) -> 'CabalSpecVersion':  #687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #687 (line in Coconut source)
        @_coconut.property  #687 (line in Coconut source)
        def grammar(self) -> 'FieldGrammar[_coconut_typevar_A_5]':  #687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #687 (line in Coconut source)
        @_coconut.property  #687 (line in Coconut source)
        def from_info(self) -> '_coconut.typing.Callable[[BuildInfo], _coconut_typevar_A_5]':  #687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #687 (line in Coconut source)
        @_coconut.property  #687 (line in Coconut source)
        def commons(self) -> 'T.Mapping[str, _Tree[BuildInfo]]':  #687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #687 (line in Coconut source)
else:  #687 (line in Coconut source)
    class _coconut_data_fields__Reader(_coconut.NamedTuple("_Reader", [("version", 'CabalSpecVersion'), ("grammar", 'FieldGrammar[_coconut_typevar_A_5]'), ("from_info", '_coconut.typing.Callable[[BuildInfo], _coconut_typevar_A_5]'), ("commons", 'T.Mapping[str, _Tree[BuildInfo]]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #687 (line in Coconut source)
        __slots__ = ()  #687 (line in Coconut source)
class _Reader(_coconut_data_fields__Reader[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #687 (line in Coconut source)
    """
    How to read a tree of conditions.
    """  #695 (line in Coconut source)


    __slots__ = ()  #687 (line in Coconut source)
    _coconut_is_data = True  #687 (line in Coconut source)
    __match_args__ = ('version', 'grammar', 'from_info', 'commons')  #687 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #687 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #687 (line in Coconut source)
    def __eq__(self, other):  #687 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #687 (line in Coconut source)
    def __hash__(self):  #687 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #687 (line in Coconut source)
    if not TYPE_CHECKING:  #687 (line in Coconut source)
        version: CabalSpecVersion  #687 (line in Coconut source)
        grammar: FieldGrammar[_coconut_typevar_A_5]  #687 (line in Coconut source)
        from_info: _coconut.typing.Callable[[BuildInfo], _coconut_typevar_A_5]  #687 (line in Coconut source)
        commons: T.Mapping[str, _Tree[BuildInfo]]  #687 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #687 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #687 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #687 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #687 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #687 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #687 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, grammar, from_info, commons,) = _coconut.data_field_getters(4)  #687 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #687 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'grammar', 'from_info', 'commons'))  #687 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #699 (line in Coconut source)

@do  #698 (line in Coconut source)
@_coconut_lazy_annotated  #699 (line in Coconut source)
async def _tree_with_commons(  #699 (line in Coconut source)
    version: CabalSpecVersion,  #700 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_6],  #701 (line in Coconut source)
    from_info: _coconut.typing.Callable[[BuildInfo], _coconut_typevar_A_6],  #702 (line in Coconut source)
    commons: T.Mapping[str, _Tree[BuildInfo]],  #703 (line in Coconut source)
    all_fields: _Fields  #704 (line in Coconut source)
    ) -> ParseResult[_Tree[_coconut_typevar_A_6]]:  #705 (line in Coconut source)
    reader = _Reader(version, grammar, from_info, commons)  #706 (line in Coconut source)
    fields, imported = await _imports(reader, [], all_fields)  #707 (line in Coconut source)
    tree = await _tree(reader, fields)  #708 (line in Coconut source)
    return _done(reduce(_coconut_partial(_merge_common, from_info), reversed(imported), tree))  #709 (line in Coconut source)



_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #713 (line in Coconut source)

@do  #712 (line in Coconut source)
@_coconut_lazy_annotated  #713 (line in Coconut source)
async def _tree(reader: _Reader[_coconut_typevar_A_7], all_fields: _Fields) -> ParseResult[_Tree[_coconut_typevar_A_7]]:  #713 (line in Coconut source)
    own, imported = await (  #714 (line in Coconut source)
        _imports(reader, [], all_fields)  #715 (line in Coconut source)
        if reader.version >= CabalSpecV3_0()  #716 (line in Coconut source)
        else _without_imports(reader.version, all_fields).__fmap__(lambda xs: (xs, [])))  #717 (line in Coconut source)
    fields, sections = partitionFields(own)  #719 (line in Coconut source)
    x = await parseFieldGrammar(reader.version, fields, reader.grammar)  #720 (line in Coconut source)
    branches = await _traverse(_coconut_partial(_ifs, reader), sections)  #721 (line in Coconut source)
    return _done(  #722 (line in Coconut source)
        reduce(  #723 (line in Coconut source)
            _coconut_partial(_merge_common, reader.from_info),  #724 (line in Coconut source)
            reversed(imported),  #725 (line in Coconut source)
            CondTree(x, [branch for run in branches for branch in run])))  #726 (line in Coconut source)



@_coconut_tco  #731 (line in Coconut source)
def _without_imports(  #731 (line in Coconut source)
    version: CabalSpecVersion,  #732 (line in Coconut source)
    fields: _Fields  #733 (line in Coconut source)
    ) -> ParseResult[_Fields]:  #734 (line in Coconut source)
    return _coconut_tail_call_of(_traverse(_coconut_partial(_warn_import, version), fields).__fmap__)(  #735 (line in Coconut source)
        lambda kept: [field for found in kept for field in found])  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_imports)  #731 (line in Coconut source)


if TYPE_CHECKING:  #740 (line in Coconut source)
    @_coconut_tco  #740 (line in Coconut source)
    def _warn_import(version: CabalSpecVersion, field: AnyField[Position]) -> ParseResult[_Fields]:  #740 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #742 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #742 (line in Coconut source)
        if _coconut.isinstance(field, Field) and _coconut.bool():  #742 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #742 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Name)  #742 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_4))[1]  #742 (line in Coconut source)
            assert _coconut_case_item_5 == "import"  #742 (line in Coconut source)
            pos = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_4))[0]  #742 (line in Coconut source)
            return parseWarning(  #742 (line in Coconut source)
                pos,  #743 (line in Coconut source)
                PWTUnknownField(),  #744 (line in Coconut source)
                "Unknown field: import. "  #745 (line in Coconut source)
                + (  #746 (line in Coconut source)
                    "Common stanza imports should be at the top of the enclosing section"  #747 (line in Coconut source)
                    if specHasCommonStanzas(version)  #748 (line in Coconut source)
                    else "You should set cabal-version: 2.2 or larger to use common stanzas")  #749 (line in Coconut source)
                ).__fmap__(const([]))  #751 (line in Coconut source)
        return _done([field,])  #752 (line in Coconut source)


else:  #740 (line in Coconut source)
    @_coconut_tco  #740 (line in Coconut source)
    @_coconut_match_params('0 version, field', {"version": 'CabalSpecVersion', "field": 'AnyField[Position]', "return": 'ParseResult[_Fields]'})  #740 (line in Coconut source)
    def _warn_import(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #740 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #740 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #740 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #740 (line in Coconut source)
        if not _coconut_match_check_4:  #742 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("version" not in _coconut_match_kwargs):  #742 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #742 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #742 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #742 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Field, 'Field', 2)  # type: _coconut_matched_fields  #742 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #742 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[0]  #742 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_24, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name)):  #742 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Name, 'Name', 2)  # type: _coconut_matched_fields  #742 (line in Coconut source)
                            if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_25[1] == "import"):  #742 (line in Coconut source)
                                _coconut_match_set_name_pos = _coconut_match_temp_25[0]  #742 (line in Coconut source)
                                if not _coconut_match_kwargs:  #742 (line in Coconut source)
                                    _coconut_match_check_4 = True  #742 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #742 (line in Coconut source)
                                _coconut_match_check_4 = None  #742 (line in Coconut source)
                                _coconut_match_left_out_3 = (_coconut_match_temp_24, Name, 'Name', 2, ())  #742 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #742 (line in Coconut source)
                        _coconut_match_check_4 = None  #742 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_22, Field, 'Field', 2, ())  #742 (line in Coconut source)
            if _coconut_match_check_4:  #742 (line in Coconut source)
                version = _coconut_match_set_name_version  #742 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #742 (line in Coconut source)

                return _coconut_tail_call_of(parseWarning(  #742 (line in Coconut source)
                    pos,  #743 (line in Coconut source)
                    PWTUnknownField(),  #744 (line in Coconut source)
                    "Unknown field: import. "  #745 (line in Coconut source)
                    + (  #746 (line in Coconut source)
                        "Common stanza imports should be at the top of the enclosing section"  #747 (line in Coconut source)
                        if specHasCommonStanzas(version)  #748 (line in Coconut source)
                        else "You should set cabal-version: 2.2 or larger to use common stanzas")  #749 (line in Coconut source)
                    ).__fmap__)(const([]))  #751 (line in Coconut source)

        if not _coconut_match_check_4:  #752 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #752 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #752 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_26  #752 (line in Coconut source)
                if not _coconut_match_kwargs:  #752 (line in Coconut source)
                    _coconut_match_check_4 = True  #752 (line in Coconut source)
            if _coconut_match_check_4:  #752 (line in Coconut source)
                field = _coconut_match_set_name_field  #752 (line in Coconut source)

                return _coconut_tail_call_of(_done)([field,])  #752 (line in Coconut source)



        if not _coconut_match_check_4:  #740 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _warn_import', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #740 (line in Coconut source)




@_coconut_tco  #755 (line in Coconut source)
def _imported_names(version: CabalSpecVersion, field: T.Any) -> ParseResult[_coconut.typing.Sequence[str]]:  #755 (line in Coconut source)
    return _coconut_tail_call_of(runFieldParser)(  #756 (line in Coconut source)
        field.name.ann, alaList(CommaFSep, Token).parser, version, field.lines)  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imported_names)  #755 (line in Coconut source)


def _starts_with_import(fields: _Fields) -> bool:  #761 (line in Coconut source)
    return bool(fields) and (isinstance)(fields[0], Field) and fields[0].name.name == "import"  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts_with_import)  #761 (line in Coconut source)


if TYPE_CHECKING:  #765 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #765 (line in Coconut source)
    @_coconut_tco  #765 (line in Coconut source)
    def _imports(reader: _Reader[_coconut_typevar_A_8], found: _coconut.typing.Sequence[_Tree[BuildInfo]], fields: _Fields) -> ParseResult[(_coconut.typing.Tuple[_Fields, _coconut.typing.Sequence[_Tree[BuildInfo]]])]:  #765 (line in Coconut source)
        """
    The fields after the imports, and the common stanzas that were imported.
    """  #765 (line in Coconut source)


        if _starts_with_import(fields):  #776 (line in Coconut source)
            return (_imported_names(reader.version, fields[0]).__bind__(  #777 (line in Coconut source)
                    lambda names: _traverse(  #778 (line in Coconut source)
                        _coconut_partial(_common_named, reader.commons, fields[0].name.ann), names)  #779 (line in Coconut source)
                ).__bind__(  #781 (line in Coconut source)
                    lambda more: _imports(  #782 (line in Coconut source)
                        reader, [*found, *(x for xs in more for x in xs)], fields[1:]))  #783 (line in Coconut source)
                if specHasCommonStanzas(reader.version)  #786 (line in Coconut source)
                else _warn_import(reader.version, fields[0]).__bind__(  #787 (line in Coconut source)
                    lambda _: _imports(reader, found, fields[1:])))  #788 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_sentinel  #791 (line in Coconut source)
        return (  #791 (line in Coconut source)
            _without_imports(reader.version, _coconut_case_fields_9).__fmap__(lambda kept: (kept, found)))  #792 (line in Coconut source)


else:  #765 (line in Coconut source)
    @_coconut_tco  #765 (line in Coconut source)
    @_coconut_match_params('0 reader, found, fields', {"found": '_coconut.typing.Sequence[_Tree[BuildInfo]]', "fields": '_Fields', "return": 'ParseResult[(_coconut.typing.Tuple[_Fields, _coconut.typing.Sequence[_Tree[BuildInfo]]])]'})  #765 (line in Coconut source)
    def _imports(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #765 (line in Coconut source)
        """
    The fields after the imports, and the common stanzas that were imported.
    """  #765 (line in Coconut source)


        _coconut_match_check_5 = False  # type: _coconut.bool  #765 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #765 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #765 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #765 (line in Coconut source)
        if not _coconut_match_check_5:  #776 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #776 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("reader" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fields" in _coconut_match_kwargs)):  #776 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reader")  #776 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #776 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fields")  #776 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_temp_27  #776 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_28  #776 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_29  #776 (line in Coconut source)
                if not _coconut_match_kwargs:  #776 (line in Coconut source)
                    _coconut_match_check_5 = True  #776 (line in Coconut source)
            if _coconut_match_check_5:  #776 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #776 (line in Coconut source)
                found = _coconut_match_set_name_found  #776 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #776 (line in Coconut source)
                if _starts_with_import(fields):  #776 (line in Coconut source)

                    if specHasCommonStanzas(reader.version):  #786 (line in Coconut source)
                        return _coconut_tail_call_of(_imported_names(reader.version, fields[0]).__bind__(  #777 (line in Coconut source)
                                lambda names: _traverse(  #778 (line in Coconut source)
                                    _coconut_partial(_common_named, reader.commons, fields[0].name.ann), names)  #779 (line in Coconut source)
                            ).__bind__)(  #781 (line in Coconut source)
                                lambda more: _imports(  #782 (line in Coconut source)
                                    reader, [*found, *(x for xs in more for x in xs)], fields[1:]))  #783 (line in Coconut source)
                    return _coconut_tail_call_of(_warn_import(reader.version, fields[0]).__bind__)(  #787 (line in Coconut source)
                            lambda _: _imports(reader, found, fields[1:]))  #788 (line in Coconut source)
                else:  #776 (line in Coconut source)
                    _coconut_match_check_5 = False  #776 (line in Coconut source)

        if not _coconut_match_check_5:  #791 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #791 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("reader" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fields" in _coconut_match_kwargs)):  #791 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reader")  #791 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #791 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fields")  #791 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_temp_30  #791 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_31  #791 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_32  #791 (line in Coconut source)
                if not _coconut_match_kwargs:  #791 (line in Coconut source)
                    _coconut_match_check_5 = True  #791 (line in Coconut source)
            if _coconut_match_check_5:  #791 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #791 (line in Coconut source)
                found = _coconut_match_set_name_found  #791 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #791 (line in Coconut source)

                return _coconut_tail_call_of(_without_imports(reader.version, fields).__fmap__)(lambda kept: (kept, found))  #792 (line in Coconut source)



        if _coconut_match_check_5 is False:  #765 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _imports[A]', _coconut_match_args, _coconut_match_kwargs)  #765 (line in Coconut source)




@_coconut_tco  #796 (line in Coconut source)
def _common_named(  #796 (line in Coconut source)
    commons: T.Mapping[str, _Tree[BuildInfo]],  #797 (line in Coconut source)
    pos: Position,  #798 (line in Coconut source)
    name: str  #799 (line in Coconut source)
    ) -> ParseResult[_coconut.typing.Sequence[_Tree[BuildInfo]]]:  #800 (line in Coconut source)
    if name in commons:  #803 (line in Coconut source)
        return _coconut_tail_call_of(_done)([commons[name],])  #802 (line in Coconut source)
    return _coconut_tail_call_of(parseFailure(  #804 (line in Coconut source)
            pos, f"Undefined common stanza imported: {name}"  #805 (line in Coconut source)
        ).__fmap__)(const([]))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common_named)  #796 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #810 (line in Coconut source)

@_coconut_tco  #815 (line in Coconut source)
def _merge_common(  #810 (line in Coconut source)
    from_info: _coconut.typing.Callable[[BuildInfo], _coconut_typevar_A_9],  #811 (line in Coconut source)
    tree: _Tree[_coconut_typevar_A_9],  #812 (line in Coconut source)
    common: _Tree[BuildInfo]  #813 (line in Coconut source)
    ) -> _Tree[_coconut_typevar_A_9]:  #814 (line in Coconut source)
    return _coconut_tail_call_of(CondTree)(  #815 (line in Coconut source)
        over(buildInfo, _coconut_partial(mappend, common.condTreeData), tree.condTreeData), [  #816 (line in Coconut source)
            *(branch.__fmap__(from_info) for branch in common.condTreeComponents),  #818 (line in Coconut source)
            *tree.condTreeComponents])  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_common)  #810 (line in Coconut source)


if TYPE_CHECKING:  #824 (line in Coconut source)
    @_coconut_tco  #824 (line in Coconut source)
    def _condition_of(size: int, section: MkSection[Position]) -> ParseResult[T.Any]:  #824 (line in Coconut source)
        """
    The condition of an if or elif section, whose name has this many letters.
    """  #824 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #824 (line in Coconut source)
            if _coconut.isinstance(section, _coconut.unhandled_data_type(MkSection, 3)[0] or MkSection):  #824 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(MkSection)(section))[0]  #824 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Name, 2)[0] or Name):  #824 (line in Coconut source)
                    pass  #824 (line in Coconut source)
                else:  #824 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #824 (line in Coconut source)
            else:  #824 (line in Coconut source)
                _coconut.match_must_be_total(section)  #824 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, MkSection, 'MkSection', 3)  # type: _coconut_matched_fields  #831 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #831 (line in Coconut source)
        if _coconut.isinstance(section, MkSection) and _coconut.bool():  #831 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(MkSection)(section))[0]  #831 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Name)  #831 (line in Coconut source)
            pos = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_6))[0]  #831 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(MkSection)(section))[1]  #831 (line in Coconut source)
            return (parseConditionConfVar(args[0].ann if args else incPos(size, pos), args))  #832 (line in Coconut source)


        raise _coconut.NotImplementedError  #824 (line in Coconut source)
else:  #824 (line in Coconut source)
    @_coconut_tco  #824 (line in Coconut source)
    @_coconut_match_params('2 size, section', {"size": 'int', "section": 'MkSection[Position]', "return": 'ParseResult[T.Any]'})  #824 (line in Coconut source)
    def _condition_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #824 (line in Coconut source)
        """
    The condition of an if or elif section, whose name has this many letters.
    """  #824 (line in Coconut source)


        _coconut_match_check_6 = False  # type: _coconut.bool  #824 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #824 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #824 (line in Coconut source)
        if not _coconut_match_check_6:  #831 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("size" not in _coconut_match_kwargs):  #831 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[0]  #831 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #831 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, MkSection if TYPE_CHECKING or _coconut_type(MkSection) is _coconut_type else _coconut_checkable(MkSection)):  #831 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, MkSection, 'MkSection', 3)  # type: _coconut_matched_fields  #831 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #831 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #831 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_34[1]  #831 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name)):  #831 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Name, 'Name', 2)  # type: _coconut_matched_fields  #831 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #831 (line in Coconut source)
                                _coconut_match_set_name_pos = _coconut_match_temp_36[0]  #831 (line in Coconut source)
                                if not _coconut_match_kwargs:  #831 (line in Coconut source)
                                    _coconut_match_check_6 = True  #831 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #831 (line in Coconut source)
                                _coconut_match_check_6 = None  #831 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_35, Name, 'Name', 2, ())  #831 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #831 (line in Coconut source)
                        _coconut_match_check_6 = None  #831 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_33, MkSection, 'MkSection', 3, ())  #831 (line in Coconut source)
            if _coconut_match_check_6:  #831 (line in Coconut source)
                size = _coconut_match_set_name_size  #831 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #831 (line in Coconut source)
                args = _coconut_match_set_name_args  #831 (line in Coconut source)

                return _coconut_tail_call_of(parseConditionConfVar)(args[0].ann if args else incPos(size, pos), args)  #832 (line in Coconut source)



        if not _coconut_match_check_6:  #824 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _condition_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_4)  #824 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #837 (line in Coconut source)

@do  #836 (line in Coconut source)
@_coconut_lazy_annotated  #837 (line in Coconut source)
async def _ifs(  #837 (line in Coconut source)
    reader: _Reader[_coconut_typevar_A_10],  #838 (line in Coconut source)
    sections: _coconut.typing.Sequence[MkSection[Position]]  #839 (line in Coconut source)
    ) -> ParseResult[_coconut.typing.Sequence[CondBranch[ConfVar, _coconut_typevar_A_10]]]:  #840 (line in Coconut source)
    if not sections:  #841 (line in Coconut source)
        return _done([])  #842 (line in Coconut source)
    first, *rest = sections  #843 (line in Coconut source)
    if first.name.name != "if":  #844 (line in Coconut source)
        await parseWarning(  #845 (line in Coconut source)
            first.name.ann,  #846 (line in Coconut source)
            PWTInvalidSubsection(),  #847 (line in Coconut source)
            f"invalid subsection {show(first.name.name)}")  #848 (line in Coconut source)
        return _ifs(reader, rest)  #850 (line in Coconut source)
    condition = await _condition_of(2, first)  #851 (line in Coconut source)
    tree = await _tree(reader, first.fields)  #852 (line in Coconut source)
    other, more = await _else_ifs(reader, rest)  #853 (line in Coconut source)
    return _done([CondBranch(condition, tree, other), *more])  #854 (line in Coconut source)



_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #858 (line in Coconut source)

@do  #857 (line in Coconut source)
@_coconut_lazy_annotated  #858 (line in Coconut source)
async def _else_ifs(  #858 (line in Coconut source)
    reader: _Reader[_coconut_typevar_A_11],  #859 (line in Coconut source)
    sections: _coconut.typing.Sequence[MkSection[Position]]  #860 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Maybe[_Tree[_coconut_typevar_A_11]], _coconut.typing.Sequence[CondBranch[ConfVar, _coconut_typevar_A_11]]])]:  #861 (line in Coconut source)
    """
    What applies otherwise, if there's anything, and the branches after it.
    """  #864 (line in Coconut source)
    name = sections[0].name.name if sections else ""  #865 (line in Coconut source)
    if name == "elif" and specHasElif(reader.version):  #866 (line in Coconut source)
        return _else_if(reader, sections[0], sections[1:])  #867 (line in Coconut source)
    if name == "else":  #868 (line in Coconut source)
        return _else(reader, sections[0], sections[1:])  #869 (line in Coconut source)
    await (  #870 (line in Coconut source)
        parseWarning(  #871 (line in Coconut source)
            sections[0].name.ann,  #872 (line in Coconut source)
            PWTInvalidSubsection(),  #873 (line in Coconut source)
            'invalid subsection "elif". You should set cabal-version: 2.2 or larger '  #874 (line in Coconut source)
            + "to use elif-conditionals.")  #875 (line in Coconut source)
        if name == "elif"  #877 (line in Coconut source)
        else _done(()))  #878 (line in Coconut source)
    return _ifs(reader, sections[1:] if name == "elif" else sections).__fmap__(  #880 (line in Coconut source)
        lambda more: (T.cast(T.Any, nothing), more))  #881 (line in Coconut source)



_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #886 (line in Coconut source)

@do  #885 (line in Coconut source)
@_coconut_lazy_annotated  #886 (line in Coconut source)
async def _else(  #886 (line in Coconut source)
    reader: _Reader[_coconut_typevar_A_12],  #887 (line in Coconut source)
    section: MkSection[Position],  #888 (line in Coconut source)
    rest: _coconut.typing.Sequence[MkSection[Position]]  #889 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Maybe[_Tree[_coconut_typevar_A_12]], _coconut.typing.Sequence[CondBranch[ConfVar, _coconut_typevar_A_12]]])]:  #890 (line in Coconut source)
    await _warn_unless(  #891 (line in Coconut source)
        not section.args,  #892 (line in Coconut source)
        section.name.ann,  #893 (line in Coconut source)
        f"`else` section has section arguments {show(section.args)}", ())  #894 (line in Coconut source)
    tree = await _tree(reader, section.fields)  #897 (line in Coconut source)
    return _ifs(reader, rest).__fmap__(lambda more: (Just(tree), more))  #898 (line in Coconut source)



_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #902 (line in Coconut source)

@do  #901 (line in Coconut source)
@_coconut_lazy_annotated  #902 (line in Coconut source)
async def _else_if(  #902 (line in Coconut source)
    reader: _Reader[_coconut_typevar_A_13],  #903 (line in Coconut source)
    section: MkSection[Position],  #904 (line in Coconut source)
    rest: _coconut.typing.Sequence[MkSection[Position]]  #905 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Maybe[_Tree[_coconut_typevar_A_13]], _coconut.typing.Sequence[CondBranch[ConfVar, _coconut_typevar_A_13]]])]:  #906 (line in Coconut source)
    condition = await _condition_of(4, section)  #907 (line in Coconut source)
    tree = await _tree(reader, section.fields)  #908 (line in Coconut source)
    other, more = await _else_ifs(reader, rest)  #909 (line in Coconut source)
    empty = await parseFieldGrammar(reader.version, {}, reader.grammar)  #910 (line in Coconut source)
    return _done((Just(CondTree(empty, [CondBranch(condition, tree, other),])), more))  #911 (line in Coconut source)


# Checks, and changes to what old versions mean:



@_coconut_tco  #917 (line in Coconut source)
def _check_flags(generic: GenericPackageDescription) -> ParseResult[T.Any]:  #917 (line in Coconut source)
    _coconut_where_defined_0 = frozenset((flag.flagName for flag in generic.genPackageFlags))  #925 (line in Coconut source)
    _coconut_where_undefined_0 = sorted(  #926 (line in Coconut source)
        frozenset(  #927 (line in Coconut source)
            (name  #928 (line in Coconut source)
            for tree in [  #929 (line in Coconut source)
                *generic.condLibrary, *(  #930 (line in Coconut source)
                    tree  #932 (line in Coconut source)
                    for kind in _COMPONENTS.values()  #933 (line in Coconut source)
                    for _, tree in getattr(generic, kind.field))]  #934 (line in Coconut source)
            for name in freeVars(tree))) - _coconut_where_defined_0)  #937 (line in Coconut source)


    return _coconut_tail_call_of(_warn_unless)(  #918 (line in Coconut source)
        not _coconut_where_undefined_0,  #919 (line in Coconut source)
        zeroPos,  #920 (line in Coconut source)
        "These flags are used without having been defined: "  #921 (line in Coconut source)
        + ", ".join([name.unFlagName for name in _coconut_where_undefined_0]), ())  #922 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_flags)  #917 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def _check_setup(package: PackageDescription) -> ParseResult[T.Any]:  #943 (line in Coconut source)
    if package.setupBuildInfo:  #945 (line in Coconut source)
        return _coconut_tail_call_of(_done)(())  #945 (line in Coconut source)
    if buildType(package) == Custom() and package.specVersion >= CabalSpecV1_24():  #950 (line in Coconut source)
        return _coconut_tail_call_of(parseFailure)(  #946 (line in Coconut source)
                zeroPos,  #947 (line in Coconut source)
                "Since cabal-version: 1.24 specifying custom-setup section is mandatory")  #948 (line in Coconut source)
    if buildType(package) == Hooks():  #954 (line in Coconut source)
        return _coconut_tail_call_of(parseFailure)(  #951 (line in Coconut source)
                zeroPos, "Packages with build-type: Hooks require a custom-setup stanza")  #952 (line in Coconut source)
    return _coconut_tail_call_of(_done)(())  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_setup)  #943 (line in Coconut source)


@_coconut_tco  #959 (line in Coconut source)
def _with_internal_libraries(  #959 (line in Coconut source)
    version: CabalSpecVersion,  #960 (line in Coconut source)
    generic: GenericPackageDescription  #961 (line in Coconut source)
    ) -> GenericPackageDescription:  #962 (line in Coconut source)
    """
    Before 3.4, a library of the package itself goes before any package that has
    its name.
    """  #966 (line in Coconut source)
    if version >= CabalSpecV3_4():  #967 (line in Coconut source)
        return generic  #968 (line in Coconut source)
    this = generic.packageDescription.package.pkgName  #969 (line in Coconut source)
    internal = frozenset((name for name, _ in generic.condSubLibraries))  #970 (line in Coconut source)

    def dependencies(dependency: Dependency) -> _coconut.typing.Sequence[Dependency]:  #972 (line in Coconut source)
        name = packageNameToUnqualComponentName(dependency.depPkgName)  #973 (line in Coconut source)
        if name not in internal or LMainLibName() not in dependency.depLibraries:  #974 (line in Coconut source)
            return [dependency,]  #975 (line in Coconut source)
        others = dependency.depLibraries - {LMainLibName()}  #976 (line in Coconut source)
        return [  #977 (line in Coconut source)
            Dependency(this, dependency.depVerRange, frozenset([LSubLibName(name),])),  #978 (line in Coconut source)
            *([dependency._replace(depLibraries=others),] if others else [])]  #979 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(dependencies, None, lambda: {"Dependency": lambda: Dependency, "_coconut": lambda: _coconut})  #972 (line in Coconut source)


    @_coconut_tco  #982 (line in Coconut source)
    def mixin(x: Mixin) -> Mixin:  #982 (line in Coconut source)
        _coconut_where_name_0 = packageNameToUnqualComponentName(x.mixinPackageName)  #987 (line in Coconut source)

        if x.mixinLibraryName == LMainLibName() and _coconut_where_name_0 in internal:  #984 (line in Coconut source)
            return _coconut_tail_call_of(mkMixin)(this, LSubLibName(_coconut_where_name_0), x.mixinIncludeRenaming)  #983 (line in Coconut source)
        return x  #984 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixin, None, lambda: {"Mixin": lambda: Mixin})  #982 (line in Coconut source)


    return _coconut_tail_call_of(transformAllBuildInfos)(  #989 (line in Coconut source)
        lambda info: info._replace(  #990 (line in Coconut source)
            targetBuildDepends=[  #991 (line in Coconut source)
                new for old in info.targetBuildDepends for new in dependencies(old)],  #992 (line in Coconut source)
            mixins=list(map(mixin, info.mixins))),  #994 (line in Coconut source)
        lambda setup: setup._replace(  #996 (line in Coconut source)
            setupDepends=[new for old in setup.setupDepends for new in dependencies(old)]),  #997 (line in Coconut source)
        generic)  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_internal_libraries)  #959 (line in Coconut source)


_LIBRARY_FIELDS = frozenset(  #1003 (line in Coconut source)
    fieldGrammarKnownFieldList(libraryFieldGrammar(LMainLibName())))  #1004 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1008 (line in Coconut source)

def _split(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_14], _coconut.typing.Sequence[_coconut_typevar_A_14]]):  #1008 (line in Coconut source)
    return ([x for x in xs if pred(x)], [x for x in xs if not pred(x)])  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #1008 (line in Coconut source)


def _at_executables(fields: _Fields) -> (_coconut.typing.Tuple[_Fields, _coconut.typing.Sequence[_Fields]]):  #1012 (line in Coconut source)
    """
    The fields before the first one that's called executable, and those from
    each of them to the next.
    """  #1016 (line in Coconut source)
    _coconut_where_places_0 = [i for i, field in enumerate(fields) if field.name.name == "executable"]  #1021 (line in Coconut source)


    return (  #1017 (line in Coconut source)
        fields[:_coconut_where_places_0[0]] if _coconut_where_places_0 else fields,  #1018 (line in Coconut source)
        [fields[start:end] for start, end in zip(_coconut_where_places_0, [*_coconut_where_places_0[1:], len(fields)])])  #1019 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_executables)  #1012 (line in Coconut source)


def sectionizeFields(fields: _Fields) -> (_coconut.typing.Tuple[Syntax, _Fields]):  #1024 (line in Coconut source)
    """
    sectionizeFields :: [Field ann] -> (Syntax, [Field ann])
    -- puts the fields of an old file without sections into sections
    """  #1028 (line in Coconut source)
    if any(((isinstance)(field, Section) for field in fields)):  #1029 (line in Coconut source)
        return (Syntax.NEW, fields)  #1030 (line in Coconut source)
    header, executables = _at_executables(fields)  #1031 (line in Coconut source)
    library, package = _split(lambda field: field.name.name in _LIBRARY_FIELDS, header)  #1032 (line in Coconut source)
    shared, own = _split(lambda field: field.name.name == "build-depends", library)  #1033 (line in Coconut source)
    def _coconut_match_comp_0(_coconut_match_comp_item_0):  #1049 (line in Coconut source)
        _coconut_match_check_7 = False  #1049 (line in Coconut source)
        if TYPE_CHECKING:  #1049 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_comp_item_0,)))  #1049 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #1049 (line in Coconut source)
            _coconut_match_set_name_lines = _coconut.unmatched  #1049 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #1049 (line in Coconut source)
            name = _coconut.unmatched  #1049 (line in Coconut source)
            lines = _coconut.unmatched  #1049 (line in Coconut source)
            rest = _coconut.unmatched  #1049 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_match_comp_item_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_comp_item_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_comp_item_0, "ndim", 1) != 0)):  #1049 (line in Coconut source)
            _coconut_match_temp_37 = _coconut.list(_coconut_match_comp_item_0) if TYPE_CHECKING or _coconut_type(_coconut_match_comp_item_0) is not _coconut.list else _coconut_match_comp_item_0  #1049 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_37) >= 1:  #1049 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_temp_37[0]  #1049 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #1049 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Field, 'Field', 2)  # type: _coconut_matched_fields  #1049 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_37[1:]  #1049 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #1049 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_39[0]  #1049 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_39[1]  #1049 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_40  #1049 (line in Coconut source)
                        _coconut_match_check_7 = True  #1049 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #1049 (line in Coconut source)
                        _coconut_match_check_7 = None  #1049 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_38, Field, 'Field', 2, ())  #1049 (line in Coconut source)
        if _coconut_match_check_7:  #1049 (line in Coconut source)
            name = _coconut_match_set_name_name  #1049 (line in Coconut source)
            lines = _coconut_match_set_name_lines  #1049 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #1049 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_comp_item_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_comp_item_0, _coconut.list)) and (not _coconut.isinstance(_coconut_match_comp_item_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_comp_item_0, _coconut.str_like_types))):  #1049 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'for (Field(name, lines), *rest) in executables\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1049 (line in Coconut source)

        if not _coconut_match_check_7:  #1049 (line in Coconut source)
            raise _coconut_MatchError('for (Field(name, lines), *rest) in executables', _coconut_match_comp_item_0, (), not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_5)  #1049 (line in Coconut source)

        return (name, lines, rest)  #1049 (line in Coconut source)


    return (  #1034 (line in Coconut source)
        Syntax.OLD, [*package, *(  #1035 (line in Coconut source)
                [Section(Name(own[0].name.ann, "library"), [], [*shared, *own]),]  #1039 (line in Coconut source)
                if own  #1040 (line in Coconut source)
                else []), *(  #1041 (line in Coconut source)
                Section(  #1044 (line in Coconut source)
                    Name(name.ann, "executable"),  #1045 (line in Coconut source)
                    [SecArgName(name.ann, _joined(lines).strip(" ")),],  #1046 (line in Coconut source)
                    [*shared, *rest]) for  #1047 (line in Coconut source)
                _coconut_match_comp_item_0 in executables for (name, lines, rest) in (_coconut_match_comp_0(_coconut_match_comp_item_0),))])  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectionizeFields)  #1024 (line in Coconut source)


def _joined(lines: _coconut.typing.Sequence[FieldLine[T.Any]]) -> str:  #1055 (line in Coconut source)
    return "\n".join([line.line for line in lines])  #1055 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #1055 (line in Coconut source)


@_coconut_tco  #1058 (line in Coconut source)
def scanSpecVersion(source: bytes) -> Maybe[Version]:  #1058 (line in Coconut source)
    """
    scanSpecVersion :: ByteString -> Maybe Version
    -- the version of the format, if it's in the first line
    """  #1062 (line in Coconut source)
    _coconut_where_line_0 = source.split(b"\n", 1)[0].replace(b" ", b"")  #1073 (line in Coconut source)
    _coconut_where_parts_0 = _coconut_where_line_0.lower().decode("latin-1").split(":")  #1074 (line in Coconut source)


    # Files that configure scripts make:


    if len(_coconut_where_parts_0) == 2 and _coconut_where_parts_0[0] == "cabal-version":  #1070 (line in Coconut source)
        return _coconut_tail_call_of(simpleParsec(Version, _coconut_where_parts_0[1]).__bind__)(  #1064 (line in Coconut source)
                lambda version: Just(version) if len(versionNumbers(version)) in (  #1065 (line in Coconut source)
                    2,  #1066 (line in Coconut source)
                    3) else nothing)  #1067 (line in Coconut source)
    return nothing  #1070 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanSpecVersion)  #1058 (line in Coconut source)


@do  #1080 (line in Coconut source)
@_coconut_lazy_annotated  #1081 (line in Coconut source)
async def parseHookedBuildInfo(source: bytes) -> ParseResult[HookedBuildInfo]:  #1081 (line in Coconut source)
    """
    parseHookedBuildInfo :: ByteString -> ParseResult src HookedBuildInfo
    -- a .buildinfo file
    """  #1085 (line in Coconut source)
    fields, warnings = await _fields_of(source)  #1086 (line in Coconut source)
    await parseWarnings(toPWarnings(warnings))  #1087 (line in Coconut source)
    header, executables = _at_executables(fields)  #1088 (line in Coconut source)
    library = await _only_fields(cabalSpecLatest, header, buildInfoFieldGrammar)  #1089 (line in Coconut source)
    found = await _traverse(_hooked_executable, executables)  #1090 (line in Coconut source)
    return _done((Just(library) if header else nothing, found))  #1091 (line in Coconut source)



@do  #1094 (line in Coconut source)
@_coconut_lazy_annotated  #1095 (line in Coconut source)
async def _hooked_executable(  #1095 (line in Coconut source)
    fields: _Fields  #1096 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[UnqualComponentName, BuildInfo])]:  #1097 (line in Coconut source)
    name = await runFieldParser(  #1098 (line in Coconut source)
        zeroPos,  #1099 (line in Coconut source)
        parsec(UnqualComponentName),  #1100 (line in Coconut source)
        cabalSpecLatest,  #1101 (line in Coconut source)
        T.cast(T.Any, fields[0]).lines)  #1102 (line in Coconut source)
    info = await _only_fields(cabalSpecLatest, fields[1:], buildInfoFieldGrammar)  #1104 (line in Coconut source)
    return _done((name, info))  #1105 (line in Coconut source)



__all__ = [  #1108 (line in Coconut source)
    "parseGenericPackageDescription",  #1109 (line in Coconut source)
    "parseGenericPackageDescriptionMaybe",  #1110 (line in Coconut source)
    "parseHookedBuildInfo",  #1111 (line in Coconut source)
    "scanSpecVersion",  #1112 (line in Coconut source)
    "sectionizeFields",  #1113 (line in Coconut source)
    "Syntax"]  #1114 (line in Coconut source)
