#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a810d58

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/PackageDescription/PrettyPrint.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.PackageDescription.PrettyPrint: writes .cabal files.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Data.Maybe import fromMaybe  #7 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #8 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_4  #8 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #8 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import cabalSpecLatest  #8 (line in Coconut source)
from prelude.Distribution.FieldGrammar import FieldGrammar  #14 (line in Coconut source)
from prelude.Distribution.FieldGrammar import prettyFieldGrammar  #14 (line in Coconut source)
from prelude.Distribution.Fields.Pretty import AnyPrettyField  #15 (line in Coconut source)
from prelude.Distribution.Fields.Pretty import NoComment  #15 (line in Coconut source)
from prelude.Distribution.Fields.Pretty import PrettySection  #15 (line in Coconut source)
from prelude.Distribution.Fields.Pretty import showFields  #15 (line in Coconut source)
from prelude.Distribution.PackageDescription.Configuration import transformAllBuildInfos  #21 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import benchmarkFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import buildInfoFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import executableFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import flagFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import foreignLibFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import libraryFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import packageDescriptionFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import setupBInfoFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import sourceRepoFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import testSuiteFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import unvalidateBenchmark  #22 (line in Coconut source)
from prelude.Distribution.PackageDescription.FieldGrammar import unvalidateTestSuite  #22 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #36 (line in Coconut source)
from prelude.Distribution.Types.CondTree import CondBranch  #37 (line in Coconut source)
from prelude.Distribution.Types.CondTree import CondTree  #37 (line in Coconut source)
from prelude.Distribution.Types.Condition import CAnd  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import CNot  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import COr  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import Condition  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import Lit  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import Var  #38 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Arch_  #39 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import ConfVar  #39 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Impl  #39 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import OS_  #39 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import PackageFlag_  #39 (line in Coconut source)
from prelude.Distribution.Types.Dependency import Dependency  #40 (line in Coconut source)
from prelude.Distribution.Types.Dependency import mainLibSet  #40 (line in Coconut source)
from prelude.Distribution.Types.GenericPackageDescription import GenericPackageDescription  #41 (line in Coconut source)
from prelude.Distribution.Types.HookedBuildInfo import HookedBuildInfo  #44 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LMainLibName  #45 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LSubLibName  #45 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import libraryNameString  #45 (line in Coconut source)
from prelude.Distribution.Types.Mixin import Mixin  #50 (line in Coconut source)
from prelude.Distribution.Types.Mixin import mkMixin  #50 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import PackageDescription  #51 (line in Coconut source)
from prelude.Distribution.Types.PackageName import PackageName  #52 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #53 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import unqualComponentNameToPackageName  #53 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import hsep  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #57 (line in Coconut source)
from prelude.base.io import IO  #64 (line in Coconut source)
from prelude.base.io import writeFile  #64 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #65 (line in Coconut source)
from prelude.base.show import show  #66 (line in Coconut source)
from prelude.base.types import Unit  #67 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    _Fields = _coconut.TypeAliasType("_Fields", '_coconut.typing.Sequence[AnyPrettyField[Unit]]')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _Fields = _coconut_type_alias('_Fields', '_coconut.typing.Sequence[AnyPrettyField[Unit]]', _coconut.globals())  #69 (line in Coconut source)



@_coconut_tco  #72 (line in Coconut source)
def writeGenericPackageDescription(  #72 (line in Coconut source)
    path: str,  #73 (line in Coconut source)
    generic: GenericPackageDescription  #74 (line in Coconut source)
    ) -> IO[Unit]:  #75 (line in Coconut source)
    """
    writeGenericPackageDescription :: FilePath -> GenericPackageDescription -> IO ()
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, showGenericPackageDescription(generic))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGenericPackageDescription)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def showGenericPackageDescription(generic: GenericPackageDescription) -> str:  #82 (line in Coconut source)
    """
    showGenericPackageDescription :: GenericPackageDescription -> String
    -- as a .cabal file
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_shown)(  #87 (line in Coconut source)
        ppGenericPackageDescription(generic.packageDescription.specVersion, generic))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGenericPackageDescription)  #82 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _shown(fields: _Fields) -> str:  #92 (line in Coconut source)
    return _coconut_tail_call_of(showFields)(const(NoComment()), fields)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #92 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _section(name: str, args: _coconut.typing.Sequence[Doc], fields: _Fields) -> AnyPrettyField[Unit]:  #95 (line in Coconut source)
    return _coconut_tail_call_of(PrettySection)((), name, args, fields)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #95 (line in Coconut source)


def ppGenericPackageDescription(  #99 (line in Coconut source)
    version: CabalSpecVersion,  #100 (line in Coconut source)
    written: GenericPackageDescription  #101 (line in Coconut source)
    ) -> _Fields:  #102 (line in Coconut source)
    """
    ppGenericPackageDescription :: CabalSpecVersion -> GenericPackageDescription -> [PrettyField ()]
    """  #105 (line in Coconut source)
    generic = _as_packages(written.packageDescription.specVersion, written)  #106 (line in Coconut source)
    package = generic.packageDescription  #107 (line in Coconut source)
    return [  #108 (line in Coconut source)
        *prettyFieldGrammar(version, packageDescriptionFieldGrammar, package), *(  #109 (line in Coconut source)
            _section(  #111 (line in Coconut source)
                "source-repository",  #112 (line in Coconut source)
                [pretty(repo.repoKind),],  #113 (line in Coconut source)
                prettyFieldGrammar(version, sourceRepoFieldGrammar(repo.repoKind), repo))  #114 (line in Coconut source)
            for repo in package.sourceRepos), *(  #116 (line in Coconut source)
            _section(  #119 (line in Coconut source)
                "custom-setup", [],  #120 (line in Coconut source)
                prettyFieldGrammar(version, setupBInfoFieldGrammar(False), setup))  #122 (line in Coconut source)
            for setup in package.setupBuildInfo  #124 (line in Coconut source)
            if not setup.defaultSetupDepends), *(  #125 (line in Coconut source)
            _section(  #128 (line in Coconut source)
                "flag",  #129 (line in Coconut source)
                [text(flag.flagName.unFlagName),],  #130 (line in Coconut source)
                prettyFieldGrammar(version, flagFieldGrammar(flag.flagName), flag))  #131 (line in Coconut source)
            for flag in generic.genPackageFlags), *(  #133 (line in Coconut source)
            _section(  #136 (line in Coconut source)
                "library", [],  #137 (line in Coconut source)
                _tree(version, libraryFieldGrammar(LMainLibName()), tree))  #139 (line in Coconut source)
            for tree in generic.condLibrary),  #141 (line in Coconut source)
        *_components(  #143 (line in Coconut source)
            version,  #144 (line in Coconut source)
            "library",  #145 (line in Coconut source)
            lambda name: libraryFieldGrammar(LSubLibName(name)),  #146 (line in Coconut source)
            generic.condSubLibraries),  #147 (line in Coconut source)
        *_components(  #149 (line in Coconut source)
            version, "foreign-library", foreignLibFieldGrammar, generic.condForeignLibs),  #150 (line in Coconut source)
        *_components(  #152 (line in Coconut source)
            version, "executable", executableFieldGrammar, generic.condExecutables),  #153 (line in Coconut source)
        *_components(  #155 (line in Coconut source)
            version,  #156 (line in Coconut source)
            "test-suite",  #157 (line in Coconut source)
            const(testSuiteFieldGrammar), [  #158 (line in Coconut source)
                (name, tree.__fmap__(unvalidateTestSuite))  #160 (line in Coconut source)
                for name, tree in generic.condTestSuites]),  #161 (line in Coconut source)
        *_components(  #164 (line in Coconut source)
            version,  #165 (line in Coconut source)
            "benchmark",  #166 (line in Coconut source)
            const(benchmarkFieldGrammar), [  #167 (line in Coconut source)
                (name, tree.__fmap__(unvalidateBenchmark))  #169 (line in Coconut source)
                for name, tree in generic.condBenchmarks])]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppGenericPackageDescription)  #99 (line in Coconut source)


def _components(  #176 (line in Coconut source)
    version: CabalSpecVersion,  #177 (line in Coconut source)
    section: str,  #178 (line in Coconut source)
    grammar: _coconut.typing.Callable[[UnqualComponentName], FieldGrammar[T.Any]],  #179 (line in Coconut source)
    trees: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, T.Any]])]  #180 (line in Coconut source)
    ) -> _Fields:  #181 (line in Coconut source)
    return [  #182 (line in Coconut source)
        _section(section, [pretty(name),], _tree(version, grammar(name), tree))  #183 (line in Coconut source)
        for name, tree in trees]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_components)  #176 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #188 (line in Coconut source)

def _tree(  #188 (line in Coconut source)
    version: CabalSpecVersion,  #189 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_0],  #190 (line in Coconut source)
    tree: CondTree[ConfVar, _coconut_typevar_A_0]  #191 (line in Coconut source)
    ) -> _Fields:  #192 (line in Coconut source)
    return [  #193 (line in Coconut source)
        *prettyFieldGrammar(version, grammar, tree.condTreeData), *(  #194 (line in Coconut source)
            field  #196 (line in Coconut source)
            for branch in tree.condTreeComponents  #197 (line in Coconut source)
            for field in _branch(version, grammar, branch))]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree)  #188 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #203 (line in Coconut source)

def _branch(  #203 (line in Coconut source)
    version: CabalSpecVersion,  #204 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_1],  #205 (line in Coconut source)
    branch: CondBranch[ConfVar, _coconut_typevar_A_1]  #206 (line in Coconut source)
    ) -> _Fields:  #207 (line in Coconut source)
    return [  #208 (line in Coconut source)
        _section(  #209 (line in Coconut source)
            "if",  #210 (line in Coconut source)
            [_condition(branch.condBranchCondition),],  #211 (line in Coconut source)
            _tree(version, grammar, branch.condBranchIfTrue)), *(  #212 (line in Coconut source)
            _section("else", [], _tree(version, grammar, other))  #215 (line in Coconut source)
            for other in branch.condBranchIfFalse)]  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_branch)  #203 (line in Coconut source)


if TYPE_CHECKING:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    def _condition(condition: Condition[ConfVar]) -> Doc:  #221 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #221 (line in Coconut source)
            if _coconut.isinstance(condition, _coconut.unhandled_data_type(Var, 1)[0] or Var) or _coconut.isinstance(condition, _coconut.unhandled_data_type(Lit, 1)[0] or Lit) or _coconut.isinstance(condition, _coconut.unhandled_data_type(CNot, 1)[0] or CNot) or _coconut.isinstance(condition, _coconut.unhandled_data_type(COr, 2)[0] or COr) or _coconut.isinstance(condition, _coconut.unhandled_data_type(CAnd, 2)[0] or CAnd):  #221 (line in Coconut source)
                pass  #221 (line in Coconut source)
            else:  #221 (line in Coconut source)
                _coconut.match_must_be_total(condition)  #221 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Var, 'Var', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CNot, 'CNot', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, COr, 'COr', 2)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CAnd, 'CAnd', 2)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        if _coconut.isinstance(condition, Var):  #223 (line in Coconut source)
            variable = _coconut.data_fields_tuple(_coconut.fields_of(Var)(condition))[0]  #223 (line in Coconut source)
            return _variable(variable)  #223 (line in Coconut source)
        if _coconut.isinstance(condition, Lit):  #224 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(Lit)(condition))[0]  #224 (line in Coconut source)
            return text(show(value))  #224 (line in Coconut source)
        if _coconut.isinstance(condition, CNot):  #225 (line in Coconut source)
            _coconut_case_condition_0 = _coconut.data_fields_tuple(_coconut.fields_of(CNot)(condition))[0]  #225 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("!"), _condition(_coconut_case_condition_0))  #225 (line in Coconut source)
        if _coconut.isinstance(condition, COr):  #226 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(COr)(condition))[0]  #226 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(COr)(condition))[1]  #226 (line in Coconut source)
            return parens(hsep([_condition(_coconut_case_a_0), text("||"), _condition(_coconut_case_b_0)]))  #226 (line in Coconut source)
        if _coconut.isinstance(condition, CAnd):  #227 (line in Coconut source)
            _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(CAnd)(condition))[0]  #227 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(CAnd)(condition))[1]  #227 (line in Coconut source)
            return parens(hsep([_condition(_coconut_case_a_1), text("&&"), _condition(_coconut_case_b_1)]))  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    @_coconut_match_params('1 condition', {"condition": 'Condition[ConfVar]', "return": 'Doc'})  #221 (line in Coconut source)
    def _condition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_0:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Var if TYPE_CHECKING or _coconut_type(Var) is _coconut_type else _coconut_checkable(Var)):  #223 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Var, 'Var', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_variable = _coconut_match_temp_1[0]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_0 = True  #223 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #223 (line in Coconut source)
                        _coconut_match_check_0 = None  #223 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Var, 'Var', 1, ())  #223 (line in Coconut source)
            if _coconut_match_check_0:  #223 (line in Coconut source)
                variable = _coconut_match_set_name_variable  #223 (line in Coconut source)

                return _coconut_tail_call_of(_variable)(variable)  #223 (line in Coconut source)

        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit)):  #224 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #224 (line in Coconut source)
                        _coconut_match_check_0 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Lit, 'Lit', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                value = _coconut_match_set_name_value  #224 (line in Coconut source)

                return _coconut_tail_call_of(text)(show(value))  #224 (line in Coconut source)

        if not _coconut_match_check_0:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, CNot if TYPE_CHECKING or _coconut_type(CNot) is _coconut_type else _coconut_checkable(CNot)):  #225 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CNot, 'CNot', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_5[0]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_0 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #225 (line in Coconut source)
                        _coconut_match_check_0 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, CNot, 'CNot', 1, ())  #225 (line in Coconut source)
            if _coconut_match_check_0:  #225 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #225 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("!"), _condition(condition))  #225 (line in Coconut source)

        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, COr if TYPE_CHECKING or _coconut_type(COr) is _coconut_type else _coconut_checkable(COr)):  #226 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, COr, 'COr', 2)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_7[0]  #226 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_7[1]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_0 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #226 (line in Coconut source)
                        _coconut_match_check_0 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, COr, 'COr', 2, ())  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                a = _coconut_match_set_name_a  #226 (line in Coconut source)
                b = _coconut_match_set_name_b  #226 (line in Coconut source)

                return _coconut_tail_call_of(parens)(hsep([_condition(a), text("||"), _condition(b)]))  #226 (line in Coconut source)

        if not _coconut_match_check_0:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CAnd if TYPE_CHECKING or _coconut_type(CAnd) is _coconut_type else _coconut_checkable(CAnd)):  #227 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, CAnd, 'CAnd', 2)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_9[1]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_0 = True  #227 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #227 (line in Coconut source)
                        _coconut_match_check_0 = None  #227 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, CAnd, 'CAnd', 2, ())  #227 (line in Coconut source)
            if _coconut_match_check_0:  #227 (line in Coconut source)
                a = _coconut_match_set_name_a  #227 (line in Coconut source)
                b = _coconut_match_set_name_b  #227 (line in Coconut source)

                return _coconut_tail_call_of(parens)(hsep([_condition(a), text("&&"), _condition(b)]))  #227 (line in Coconut source)



        if not _coconut_match_check_0:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _condition', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #221 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def _variable(variable: ConfVar) -> Doc:  #230 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #230 (line in Coconut source)
            if _coconut.isinstance(variable, _coconut.unhandled_data_type(OS_, 1)[0] or OS_) or _coconut.isinstance(variable, _coconut.unhandled_data_type(Arch_, 1)[0] or Arch_) or _coconut.isinstance(variable, _coconut.unhandled_data_type(PackageFlag_, 1)[0] or PackageFlag_) or _coconut.isinstance(variable, _coconut.unhandled_data_type(Impl, 2)[0] or Impl):  #230 (line in Coconut source)
                pass  #230 (line in Coconut source)
            else:  #230 (line in Coconut source)
                _coconut.match_must_be_total(variable)  #230 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, OS_, 'OS_', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Arch_, 'Arch_', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, PackageFlag_, 'PackageFlag_', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Impl, 'Impl', 2)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        if _coconut.isinstance(variable, OS_):  #232 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(OS_)(variable))[0]  #232 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("os"), parens(pretty(_coconut_case_x_0)))  #232 (line in Coconut source)
        if _coconut.isinstance(variable, Arch_):  #233 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Arch_)(variable))[0]  #233 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("arch"), parens(pretty(_coconut_case_x_1)))  #233 (line in Coconut source)
        if _coconut.isinstance(variable, PackageFlag_):  #234 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(PackageFlag_)(variable))[0]  #234 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("flag"), parens(text(name.unFlagName)))  #234 (line in Coconut source)
        if _coconut.isinstance(variable, Impl):  #235 (line in Coconut source)
            compiler = _coconut.data_fields_tuple(_coconut.fields_of(Impl)(variable))[0]  #235 (line in Coconut source)
            versions = _coconut.data_fields_tuple(_coconut.fields_of(Impl)(variable))[1]  #235 (line in Coconut source)
            return ((_coconut_op_U3c_U3e)(text("impl"), parens((_coconut_op_U3c_U2b_U3e)(pretty(compiler), pretty(versions)))))  #236 (line in Coconut source)


        raise _coconut.NotImplementedError  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('1 variable', {"variable": 'ConfVar', "return": 'Doc'})  #230 (line in Coconut source)
    def _variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if not _coconut_match_check_1:  #232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OS_ if TYPE_CHECKING or _coconut_type(OS_) is _coconut_type else _coconut_checkable(OS_)):  #232 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, OS_, 'OS_', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_1 = True  #232 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #232 (line in Coconut source)
                        _coconut_match_check_1 = None  #232 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, OS_, 'OS_', 1, ())  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)
                x = _coconut_match_set_name_x  #232 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("os"), parens(pretty(x)))  #232 (line in Coconut source)

        if not _coconut_match_check_1:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Arch_ if TYPE_CHECKING or _coconut_type(Arch_) is _coconut_type else _coconut_checkable(Arch_)):  #233 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Arch_, 'Arch_', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_1 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #233 (line in Coconut source)
                        _coconut_match_check_1 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Arch_, 'Arch_', 1, ())  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("arch"), parens(pretty(x)))  #233 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, PackageFlag_ if TYPE_CHECKING or _coconut_type(PackageFlag_) is _coconut_type else _coconut_checkable(PackageFlag_)):  #234 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, PackageFlag_, 'PackageFlag_', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_1 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #234 (line in Coconut source)
                        _coconut_match_check_1 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, PackageFlag_, 'PackageFlag_', 1, ())  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                name = _coconut_match_set_name_name  #234 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("flag"), parens(text(name.unFlagName)))  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Impl if TYPE_CHECKING or _coconut_type(Impl) is _coconut_type else _coconut_checkable(Impl)):  #235 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Impl, 'Impl', 2)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_compiler = _coconut_match_temp_17[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_versions = _coconut_match_temp_17[1]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_1 = True  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #235 (line in Coconut source)
                        _coconut_match_check_1 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, Impl, 'Impl', 2, ())  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                compiler = _coconut_match_set_name_compiler  #235 (line in Coconut source)
                versions = _coconut_match_set_name_versions  #235 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("impl"), parens((_coconut_op_U3c_U2b_U3e)(pretty(compiler), pretty(versions))))  #236 (line in Coconut source)



        if not _coconut_match_check_1:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variable', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #230 (line in Coconut source)




@_coconut_tco  #240 (line in Coconut source)
def writePackageDescription(path: str, package: PackageDescription) -> IO[Unit]:  #240 (line in Coconut source)
    """
    writePackageDescription :: FilePath -> PackageDescription -> IO ()
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, showPackageDescription(package))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writePackageDescription)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def showPackageDescription(package: PackageDescription) -> str:  #247 (line in Coconut source)
    """
    showPackageDescription :: PackageDescription -> String
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(showGenericPackageDescription)(_generic(package))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPackageDescription)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _generic(package: PackageDescription) -> GenericPackageDescription:  #254 (line in Coconut source)
    return _coconut_tail_call_of(GenericPackageDescription)(  #255 (line in Coconut source)
        package,  #256 (line in Coconut source)
        condLibrary=package.library.__fmap__(CondTree),  #257 (line in Coconut source)
        condSubLibraries=[(  #258 (line in Coconut source)
                fromMaybe(UnqualComponentName(""), libraryNameString(library.libName)),  #260 (line in Coconut source)
                CondTree(library))  #261 (line in Coconut source)
            for library in package.subLibraries],  #263 (line in Coconut source)
        condForeignLibs=[(x.foreignLibName, CondTree(x)) for x in package.foreignLibs],  #265 (line in Coconut source)
        condExecutables=[(x.exeName, CondTree(x)) for x in package.executables],  #266 (line in Coconut source)
        condTestSuites=[(x.testName, CondTree(x)) for x in package.testSuites],  #267 (line in Coconut source)
        condBenchmarks=[(x.benchmarkName, CondTree(x)) for x in package.benchmarks])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generic)  #254 (line in Coconut source)


def _plain_dependencies(  #272 (line in Coconut source)
    version: CabalSpecVersion,  #273 (line in Coconut source)
    this: PackageName,  #274 (line in Coconut source)
    dependency: Dependency) -> _coconut.typing.Sequence[Dependency]:  #275 (line in Coconut source)
    return ([*(  #277 (line in Coconut source)
                [Dependency(this, dependency.depVerRange, mainLibSet),]  #280 (line in Coconut source)
                if LMainLibName() in dependency.depLibraries  #281 (line in Coconut source)
                else []), *(  #282 (line in Coconut source)
                Dependency(  #285 (line in Coconut source)
                    unqualComponentNameToPackageName(library.name),  #286 (line in Coconut source)
                    dependency.depVerRange,  #287 (line in Coconut source)
                    mainLibSet)  #288 (line in Coconut source)
                for library in sorted(dependency.depLibraries)  #290 (line in Coconut source)
                if (isinstance)(library, LSubLibName))]  #291 (line in Coconut source)
        if dependency.depPkgName == this and version < CabalSpecV3_0()  #294 (line in Coconut source)
        else [dependency,])  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_dependencies)  #272 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _plain_mixin(this: PackageName, mixin: Mixin) -> Mixin:  #299 (line in Coconut source)
    _coconut_where_library_0 = mixin.mixinLibraryName  #308 (line in Coconut source)


    if mixin.mixinPackageName == this and (isinstance)(_coconut_where_library_0, LSubLibName):  #305 (line in Coconut source)
        return _coconut_tail_call_of(mkMixin)(  #300 (line in Coconut source)
                unqualComponentNameToPackageName(_coconut_where_library_0.name),  #301 (line in Coconut source)
                LMainLibName(),  #302 (line in Coconut source)
                mixin.mixinIncludeRenaming)  #303 (line in Coconut source)
    return mixin  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_mixin)  #299 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _as_packages(  #311 (line in Coconut source)
    version: CabalSpecVersion,  #312 (line in Coconut source)
    generic: GenericPackageDescription  #313 (line in Coconut source)
    ) -> GenericPackageDescription:  #314 (line in Coconut source)
    """
    Before 3.4, the package's own libraries are written as packages.
    """  #317 (line in Coconut source)
    if version >= CabalSpecV3_4():  #318 (line in Coconut source)
        return generic  #319 (line in Coconut source)
    this = generic.packageDescription.package.pkgName  #320 (line in Coconut source)
    plain: T.Any = lambda dependencies: [  #321 (line in Coconut source)
        new for old in dependencies for new in _plain_dependencies(version, this, old)]  #322 (line in Coconut source)
    return _coconut_tail_call_of(transformAllBuildInfos)(  #324 (line in Coconut source)
        lambda info: info._replace(  #325 (line in Coconut source)
            targetBuildDepends=plain(info.targetBuildDepends),  #326 (line in Coconut source)
            mixins=[_plain_mixin(this, mixin) for mixin in info.mixins]),  #327 (line in Coconut source)
        lambda setup: setup._replace(setupDepends=plain(setup.setupDepends)),  #329 (line in Coconut source)
        generic)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_packages)  #311 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def writeHookedBuildInfo(path: str, hooked: HookedBuildInfo) -> IO[Unit]:  #334 (line in Coconut source)
    """
    writeHookedBuildInfo :: FilePath -> HookedBuildInfo -> IO ()
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, showHookedBuildInfo(hooked))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeHookedBuildInfo)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def showHookedBuildInfo(hooked: HookedBuildInfo) -> str:  #341 (line in Coconut source)
    """
    showHookedBuildInfo :: HookedBuildInfo -> String
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_shown)([*(  #345 (line in Coconut source)
            field  #347 (line in Coconut source)
            for info in hooked[0]  #348 (line in Coconut source)
            for field in prettyFieldGrammar(cabalSpecLatest, buildInfoFieldGrammar, info)), *(  #349 (line in Coconut source)
            _section(  #352 (line in Coconut source)
                "executable:",  #353 (line in Coconut source)
                [pretty(name),],  #354 (line in Coconut source)
                prettyFieldGrammar(cabalSpecLatest, buildInfoFieldGrammar, info))  #355 (line in Coconut source)
            for name, info in hooked[1])])  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHookedBuildInfo)  #341 (line in Coconut source)


__all__ = [  #362 (line in Coconut source)
    "ppGenericPackageDescription",  #363 (line in Coconut source)
    "showGenericPackageDescription",  #364 (line in Coconut source)
    "showHookedBuildInfo",  #365 (line in Coconut source)
    "showPackageDescription",  #366 (line in Coconut source)
    "writeGenericPackageDescription",  #367 (line in Coconut source)
    "writeHookedBuildInfo",  #368 (line in Coconut source)
    "writePackageDescription"]  #369 (line in Coconut source)
