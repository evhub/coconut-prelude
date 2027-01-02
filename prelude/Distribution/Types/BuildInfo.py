#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6553b531

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/BuildInfo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.BuildInfo: how to build a component, which every kind of
component has.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Distribution.Compiler import GHC  #8 (line in Coconut source)
from prelude.Distribution.Compiler import GHCJS  #8 (line in Coconut source)
from prelude.Distribution.Compiler import CompilerFlavor  #8 (line in Coconut source)
from prelude.Distribution.Compiler import PerCompilerFlavor  #8 (line in Coconut source)
from prelude.Distribution.ModuleName import ModuleName  #9 (line in Coconut source)
from prelude.Distribution.Types.Dependency import Dependency  #10 (line in Coconut source)
from prelude.Distribution.Types.ExeDependency import ExeDependency  #11 (line in Coconut source)
from prelude.Distribution.Types.LegacyExeDependency import LegacyExeDependency  #12 (line in Coconut source)
from prelude.Distribution.Types.Mixin import Mixin  #13 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigDependency import PkgconfigDependency  #14 (line in Coconut source)
from prelude.Distribution.Utils.Path import RelativePath  #15 (line in Coconut source)
from prelude.Distribution.Utils.Path import SymbolicPath  #15 (line in Coconut source)
from prelude.Language.Haskell.Extension import EnableExtension  #16 (line in Coconut source)
from prelude.Language.Haskell.Extension import Extension  #16 (line in Coconut source)
from prelude.Language.Haskell.Extension import Language  #16 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.deriving import Read  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)

_NONE: T.Any = []  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
_NO_OPTIONS: PerCompilerFlavor[_coconut.typing.Sequence[str]] = PerCompilerFlavor(_NONE, _NONE)  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)


@deriving(Ord, Read)  #25 (line in Coconut source)
class BuildInfo(_coconut.NamedTuple("BuildInfo", [("buildable", 'bool'), ("buildTools", '_coconut.typing.Sequence[LegacyExeDependency]'), ("buildToolDepends", '_coconut.typing.Sequence[ExeDependency]'), ("cppOptions", '_coconut.typing.Sequence[str]'), ("asmOptions", '_coconut.typing.Sequence[str]'), ("cmmOptions", '_coconut.typing.Sequence[str]'), ("ccOptions", '_coconut.typing.Sequence[str]'), ("cxxOptions", '_coconut.typing.Sequence[str]'), ("jsppOptions", '_coconut.typing.Sequence[str]'), ("ldOptions", '_coconut.typing.Sequence[str]'), ("hsc2hsOptions", '_coconut.typing.Sequence[str]'), ("pkgconfigDepends", '_coconut.typing.Sequence[PkgconfigDependency]'), ("frameworks", '_coconut.typing.Sequence[RelativePath]'), ("extraFrameworkDirs", '_coconut.typing.Sequence[SymbolicPath]'), ("asmSources", '_coconut.typing.Sequence[SymbolicPath]'), ("cmmSources", '_coconut.typing.Sequence[SymbolicPath]'), ("cSources", '_coconut.typing.Sequence[SymbolicPath]'), ("cxxSources", '_coconut.typing.Sequence[SymbolicPath]'), ("jsSources", '_coconut.typing.Sequence[SymbolicPath]'), ("hsSourceDirs", '_coconut.typing.Sequence[SymbolicPath]'), ("otherModules", '_coconut.typing.Sequence[ModuleName]'), ("virtualModules", '_coconut.typing.Sequence[ModuleName]'), ("autogenModules", '_coconut.typing.Sequence[ModuleName]'), ("defaultLanguage", 'Maybe[Language]'), ("otherLanguages", '_coconut.typing.Sequence[Language]'), ("defaultExtensions", '_coconut.typing.Sequence[Extension]'), ("otherExtensions", '_coconut.typing.Sequence[Extension]'), ("oldExtensions", '_coconut.typing.Sequence[Extension]'), ("extraLibs", '_coconut.typing.Sequence[str]'), ("extraLibsStatic", '_coconut.typing.Sequence[str]'), ("extraGHCiLibs", '_coconut.typing.Sequence[str]'), ("extraBundledLibs", '_coconut.typing.Sequence[str]'), ("extraLibFlavours", '_coconut.typing.Sequence[str]'), ("extraDynLibFlavours", '_coconut.typing.Sequence[str]'), ("extraLibDirs", '_coconut.typing.Sequence[SymbolicPath]'), ("extraLibDirsStatic", '_coconut.typing.Sequence[SymbolicPath]'), ("includeDirs", '_coconut.typing.Sequence[SymbolicPath]'), ("includes", '_coconut.typing.Sequence[SymbolicPath]'), ("autogenIncludes", '_coconut.typing.Sequence[RelativePath]'), ("installIncludes", '_coconut.typing.Sequence[RelativePath]'), ("options", 'PerCompilerFlavor[_coconut.typing.Sequence[str]]'), ("profOptions", 'PerCompilerFlavor[_coconut.typing.Sequence[str]]'), ("sharedOptions", 'PerCompilerFlavor[_coconut.typing.Sequence[str]]'), ("profSharedOptions", 'PerCompilerFlavor[_coconut.typing.Sequence[str]]'), ("staticOptions", 'PerCompilerFlavor[_coconut.typing.Sequence[str]]'), ("customFieldsBI", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("targetBuildDepends", '_coconut.typing.Sequence[Dependency]'), ("mixins", '_coconut.typing.Sequence[Mixin]')])):  #26 (line in Coconut source)
    """
    data BuildInfo = BuildInfo {buildable :: Bool, buildTools :: [LegacyExeDependency], ...}
        deriving (Eq, Ord, Show, Read)
    -- one field for each that a component has in a .cabal file; those that
    --  aren't there are empty
    """  #81 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('buildable', 'buildTools', 'buildToolDepends', 'cppOptions', 'asmOptions', 'cmmOptions', 'ccOptions', 'cxxOptions', 'jsppOptions', 'ldOptions', 'hsc2hsOptions', 'pkgconfigDepends', 'frameworks', 'extraFrameworkDirs', 'asmSources', 'cmmSources', 'cSources', 'cxxSources', 'jsSources', 'hsSourceDirs', 'otherModules', 'virtualModules', 'autogenModules', 'defaultLanguage', 'otherLanguages', 'defaultExtensions', 'otherExtensions', 'oldExtensions', 'extraLibs', 'extraLibsStatic', 'extraGHCiLibs', 'extraBundledLibs', 'extraLibFlavours', 'extraDynLibFlavours', 'extraLibDirs', 'extraLibDirsStatic', 'includeDirs', 'includes', 'autogenIncludes', 'installIncludes', 'options', 'profOptions', 'sharedOptions', 'profSharedOptions', 'staticOptions', 'customFieldsBI', 'targetBuildDepends', 'mixins')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        buildable: bool  #26 (line in Coconut source)
        buildTools: _coconut.typing.Sequence[LegacyExeDependency]  #26 (line in Coconut source)
        buildToolDepends: _coconut.typing.Sequence[ExeDependency]  #26 (line in Coconut source)
        cppOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        asmOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        cmmOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        ccOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        cxxOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        jsppOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        ldOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        hsc2hsOptions: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        pkgconfigDepends: _coconut.typing.Sequence[PkgconfigDependency]  #26 (line in Coconut source)
        frameworks: _coconut.typing.Sequence[RelativePath]  #26 (line in Coconut source)
        extraFrameworkDirs: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        asmSources: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        cmmSources: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        cSources: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        cxxSources: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        jsSources: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        hsSourceDirs: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        otherModules: _coconut.typing.Sequence[ModuleName]  #26 (line in Coconut source)
        virtualModules: _coconut.typing.Sequence[ModuleName]  #26 (line in Coconut source)
        autogenModules: _coconut.typing.Sequence[ModuleName]  #26 (line in Coconut source)
        defaultLanguage: Maybe[Language]  #26 (line in Coconut source)
        otherLanguages: _coconut.typing.Sequence[Language]  #26 (line in Coconut source)
        defaultExtensions: _coconut.typing.Sequence[Extension]  #26 (line in Coconut source)
        otherExtensions: _coconut.typing.Sequence[Extension]  #26 (line in Coconut source)
        oldExtensions: _coconut.typing.Sequence[Extension]  #26 (line in Coconut source)
        extraLibs: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        extraLibsStatic: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        extraGHCiLibs: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        extraBundledLibs: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        extraLibFlavours: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        extraDynLibFlavours: _coconut.typing.Sequence[str]  #26 (line in Coconut source)
        extraLibDirs: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        extraLibDirsStatic: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        includeDirs: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        includes: _coconut.typing.Sequence[SymbolicPath]  #26 (line in Coconut source)
        autogenIncludes: _coconut.typing.Sequence[RelativePath]  #26 (line in Coconut source)
        installIncludes: _coconut.typing.Sequence[RelativePath]  #26 (line in Coconut source)
        options: PerCompilerFlavor[_coconut.typing.Sequence[str]]  #26 (line in Coconut source)
        profOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]  #26 (line in Coconut source)
        sharedOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]  #26 (line in Coconut source)
        profSharedOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]  #26 (line in Coconut source)
        staticOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]  #26 (line in Coconut source)
        customFieldsBI: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #26 (line in Coconut source)
        targetBuildDepends: _coconut.typing.Sequence[Dependency]  #26 (line in Coconut source)
        mixins: _coconut.typing.Sequence[Mixin]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (buildable, buildTools, buildToolDepends, cppOptions, asmOptions, cmmOptions, ccOptions, cxxOptions, jsppOptions, ldOptions, hsc2hsOptions, pkgconfigDepends, frameworks, extraFrameworkDirs, asmSources, cmmSources, cSources, cxxSources, jsSources, hsSourceDirs, otherModules, virtualModules, autogenModules, defaultLanguage, otherLanguages, defaultExtensions, otherExtensions, oldExtensions, extraLibs, extraLibsStatic, extraGHCiLibs, extraBundledLibs, extraLibFlavours, extraDynLibFlavours, extraLibDirs, extraLibDirsStatic, includeDirs, includes, autogenIncludes, installIncludes, options, profOptions, sharedOptions, profSharedOptions, staticOptions, customFieldsBI, targetBuildDepends, mixins,) = _coconut.data_field_getters(48)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    def __new__(cls,  #26 (line in Coconut source)
        buildable: bool=True,  #27 (line in Coconut source)
        buildTools: _coconut.typing.Sequence[LegacyExeDependency]=_NONE,  #28 (line in Coconut source)
        buildToolDepends: _coconut.typing.Sequence[ExeDependency]=_NONE,  #29 (line in Coconut source)
        cppOptions: _coconut.typing.Sequence[str]=_NONE,  #30 (line in Coconut source)
        asmOptions: _coconut.typing.Sequence[str]=_NONE,  #31 (line in Coconut source)
        cmmOptions: _coconut.typing.Sequence[str]=_NONE,  #32 (line in Coconut source)
        ccOptions: _coconut.typing.Sequence[str]=_NONE,  #33 (line in Coconut source)
        cxxOptions: _coconut.typing.Sequence[str]=_NONE,  #34 (line in Coconut source)
        jsppOptions: _coconut.typing.Sequence[str]=_NONE,  #35 (line in Coconut source)
        ldOptions: _coconut.typing.Sequence[str]=_NONE,  #36 (line in Coconut source)
        hsc2hsOptions: _coconut.typing.Sequence[str]=_NONE,  #37 (line in Coconut source)
        pkgconfigDepends: _coconut.typing.Sequence[PkgconfigDependency]=_NONE,  #38 (line in Coconut source)
        frameworks: _coconut.typing.Sequence[RelativePath]=_NONE,  #39 (line in Coconut source)
        extraFrameworkDirs: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #40 (line in Coconut source)
        asmSources: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #41 (line in Coconut source)
        cmmSources: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #42 (line in Coconut source)
        cSources: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #43 (line in Coconut source)
        cxxSources: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #44 (line in Coconut source)
        jsSources: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #45 (line in Coconut source)
        hsSourceDirs: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #46 (line in Coconut source)
        otherModules: _coconut.typing.Sequence[ModuleName]=_NONE,  #47 (line in Coconut source)
        virtualModules: _coconut.typing.Sequence[ModuleName]=_NONE,  #48 (line in Coconut source)
        autogenModules: _coconut.typing.Sequence[ModuleName]=_NONE,  #49 (line in Coconut source)
        defaultLanguage: Maybe[Language]=nothing,  #50 (line in Coconut source)
        otherLanguages: _coconut.typing.Sequence[Language]=_NONE,  #51 (line in Coconut source)
        defaultExtensions: _coconut.typing.Sequence[Extension]=_NONE,  #52 (line in Coconut source)
        otherExtensions: _coconut.typing.Sequence[Extension]=_NONE,  #53 (line in Coconut source)
        oldExtensions: _coconut.typing.Sequence[Extension]=_NONE,  #54 (line in Coconut source)
        extraLibs: _coconut.typing.Sequence[str]=_NONE,  #55 (line in Coconut source)
        extraLibsStatic: _coconut.typing.Sequence[str]=_NONE,  #56 (line in Coconut source)
        extraGHCiLibs: _coconut.typing.Sequence[str]=_NONE,  #57 (line in Coconut source)
        extraBundledLibs: _coconut.typing.Sequence[str]=_NONE,  #58 (line in Coconut source)
        extraLibFlavours: _coconut.typing.Sequence[str]=_NONE,  #59 (line in Coconut source)
        extraDynLibFlavours: _coconut.typing.Sequence[str]=_NONE,  #60 (line in Coconut source)
        extraLibDirs: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #61 (line in Coconut source)
        extraLibDirsStatic: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #62 (line in Coconut source)
        includeDirs: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #63 (line in Coconut source)
        includes: _coconut.typing.Sequence[SymbolicPath]=_NONE,  #64 (line in Coconut source)
        autogenIncludes: _coconut.typing.Sequence[RelativePath]=_NONE,  #65 (line in Coconut source)
        installIncludes: _coconut.typing.Sequence[RelativePath]=_NONE,  #66 (line in Coconut source)
        options: PerCompilerFlavor[_coconut.typing.Sequence[str]]=_NO_OPTIONS,  #67 (line in Coconut source)
        profOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]=_NO_OPTIONS,  #68 (line in Coconut source)
        sharedOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]=_NO_OPTIONS,  #69 (line in Coconut source)
        profSharedOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]=_NO_OPTIONS,  #70 (line in Coconut source)
        staticOptions: PerCompilerFlavor[_coconut.typing.Sequence[str]]=_NO_OPTIONS,  #71 (line in Coconut source)
        customFieldsBI: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=_NONE,  #72 (line in Coconut source)
        targetBuildDepends: _coconut.typing.Sequence[Dependency]=_NONE,  #73 (line in Coconut source)
        mixins: _coconut.typing.Sequence[Mixin]=_NONE):  #74 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (buildable, buildTools, buildToolDepends, cppOptions, asmOptions, cmmOptions, ccOptions, cxxOptions, jsppOptions, ldOptions, hsc2hsOptions, pkgconfigDepends, frameworks, extraFrameworkDirs, asmSources, cmmSources, cSources, cxxSources, jsSources, hsSourceDirs, otherModules, virtualModules, autogenModules, defaultLanguage, otherLanguages, defaultExtensions, otherExtensions, oldExtensions, extraLibs, extraLibsStatic, extraGHCiLibs, extraBundledLibs, extraLibFlavours, extraDynLibFlavours, extraLibDirs, extraLibDirsStatic, includeDirs, includes, autogenIncludes, installIncludes, options, profOptions, sharedOptions, profSharedOptions, staticOptions, customFieldsBI, targetBuildDepends, mixins))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23], 24: __new__.__defaults__[24], 25: __new__.__defaults__[25], 26: __new__.__defaults__[26], 27: __new__.__defaults__[27], 28: __new__.__defaults__[28], 29: __new__.__defaults__[29], 30: __new__.__defaults__[30], 31: __new__.__defaults__[31], 32: __new__.__defaults__[32], 33: __new__.__defaults__[33], 34: __new__.__defaults__[34], 35: __new__.__defaults__[35], 36: __new__.__defaults__[36], 37: __new__.__defaults__[37], 38: __new__.__defaults__[38], 39: __new__.__defaults__[39], 40: __new__.__defaults__[40], 41: __new__.__defaults__[41], 42: __new__.__defaults__[42], 43: __new__.__defaults__[43], 44: __new__.__defaults__[44], 45: __new__.__defaults__[45], 46: __new__.__defaults__[46], 47: __new__.__defaults__[47]}  #26 (line in Coconut source)
        _field_defaults = {"buildable": __new__.__defaults__[0], "buildTools": __new__.__defaults__[1], "buildToolDepends": __new__.__defaults__[2], "cppOptions": __new__.__defaults__[3], "asmOptions": __new__.__defaults__[4], "cmmOptions": __new__.__defaults__[5], "ccOptions": __new__.__defaults__[6], "cxxOptions": __new__.__defaults__[7], "jsppOptions": __new__.__defaults__[8], "ldOptions": __new__.__defaults__[9], "hsc2hsOptions": __new__.__defaults__[10], "pkgconfigDepends": __new__.__defaults__[11], "frameworks": __new__.__defaults__[12], "extraFrameworkDirs": __new__.__defaults__[13], "asmSources": __new__.__defaults__[14], "cmmSources": __new__.__defaults__[15], "cSources": __new__.__defaults__[16], "cxxSources": __new__.__defaults__[17], "jsSources": __new__.__defaults__[18], "hsSourceDirs": __new__.__defaults__[19], "otherModules": __new__.__defaults__[20], "virtualModules": __new__.__defaults__[21], "autogenModules": __new__.__defaults__[22], "defaultLanguage": __new__.__defaults__[23], "otherLanguages": __new__.__defaults__[24], "defaultExtensions": __new__.__defaults__[25], "otherExtensions": __new__.__defaults__[26], "oldExtensions": __new__.__defaults__[27], "extraLibs": __new__.__defaults__[28], "extraLibsStatic": __new__.__defaults__[29], "extraGHCiLibs": __new__.__defaults__[30], "extraBundledLibs": __new__.__defaults__[31], "extraLibFlavours": __new__.__defaults__[32], "extraDynLibFlavours": __new__.__defaults__[33], "extraLibDirs": __new__.__defaults__[34], "extraLibDirsStatic": __new__.__defaults__[35], "includeDirs": __new__.__defaults__[36], "includes": __new__.__defaults__[37], "autogenIncludes": __new__.__defaults__[38], "installIncludes": __new__.__defaults__[39], "options": __new__.__defaults__[40], "profOptions": __new__.__defaults__[41], "sharedOptions": __new__.__defaults__[42], "profSharedOptions": __new__.__defaults__[43], "staticOptions": __new__.__defaults__[44], "customFieldsBI": __new__.__defaults__[45], "targetBuildDepends": __new__.__defaults__[46], "mixins": __new__.__defaults__[47]}  #26 (line in Coconut source)
    __record_syntax__ = True  #83 (line in Coconut source)

    @_coconut_tco  #85 (line in Coconut source)
    def __mappend__(self, other: BuildInfo) -> BuildInfo:  #85 (line in Coconut source)
        return _coconut_tail_call_of(BuildInfo)(**{  #86 (line in Coconut source)
                name: _combined(name, getattr(self, name), getattr(other, name))  #88 (line in Coconut source)
                for name in T.cast(T.Any, BuildInfo)._fields})  #89 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __mempty__() -> BuildInfo:  #94 (line in Coconut source)
        return _coconut_tail_call_of(BuildInfo)()  #94 (line in Coconut source)


    #: the fields that don't say anything twice

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('buildable', 'buildTools', 'buildToolDepends', 'cppOptions', 'asmOptions', 'cmmOptions', 'ccOptions', 'cxxOptions', 'jsppOptions', 'ldOptions', 'hsc2hsOptions', 'pkgconfigDepends', 'frameworks', 'extraFrameworkDirs', 'asmSources', 'cmmSources', 'cSources', 'cxxSources', 'jsSources', 'hsSourceDirs', 'otherModules', 'virtualModules', 'autogenModules', 'defaultLanguage', 'otherLanguages', 'defaultExtensions', 'otherExtensions', 'oldExtensions', 'extraLibs', 'extraLibsStatic', 'extraGHCiLibs', 'extraBundledLibs', 'extraLibFlavours', 'extraDynLibFlavours', 'extraLibDirs', 'extraLibDirsStatic', 'includeDirs', 'includes', 'autogenIncludes', 'installIncludes', 'options', 'profOptions', 'sharedOptions', 'profSharedOptions', 'staticOptions', 'customFieldsBI', 'targetBuildDepends', 'mixins'))  #94 (line in Coconut source)

_DISTINCT = frozenset(  #98 (line in Coconut source)
    """
    frameworks extraFrameworkDirs asmSources cmmSources cSources cxxSources
    jsSources hsSourceDirs otherModules virtualModules autogenModules
    otherLanguages defaultExtensions otherExtensions oldExtensions extraLibDirs
    extraLibDirsStatic includeDirs includes autogenIncludes installIncludes
    targetBuildDepends
    """.split())  #105 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _combined(name: str, a: T.Any, b: T.Any) -> T.Any:  #109 (line in Coconut source)

        if name == "buildable":  #111 (line in Coconut source)
            return a and b  #111 (line in Coconut source)
        if name == "defaultLanguage":  #112 (line in Coconut source)
            return b if b else a  #112 (line in Coconut source)
        _coconut_case_a_0 = a  #113 (line in Coconut source)
        _coconut_case_b_0 = b  #113 (line in Coconut source)
        if name in _DISTINCT:  #113 (line in Coconut source)
            return list(dict.fromkeys([*_coconut_case_a_0, *_coconut_case_b_0]))  #113 (line in Coconut source)
        return mappend(a, b)  #114 (line in Coconut source)


#: emptyBuildInfo :: BuildInfo
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 name, a, b', {"name": 'str', "a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #109 (line in Coconut source)
    def _combined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                if _coconut_match_args[0] == "buildable":  #111 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #111 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #111 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_0  #111 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_1  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                a = _coconut_match_set_name_a  #111 (line in Coconut source)
                b = _coconut_match_set_name_b  #111 (line in Coconut source)

                return a and b  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                if _coconut_match_args[0] == "defaultLanguage":  #112 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #112 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #112 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_2  #112 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                a = _coconut_match_set_name_a  #112 (line in Coconut source)
                b = _coconut_match_set_name_b  #112 (line in Coconut source)

                return b if b else a  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #113 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #113 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #113 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_4  #113 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_5  #113 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_6  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                name = _coconut_match_set_name_name  #113 (line in Coconut source)
                a = _coconut_match_set_name_a  #113 (line in Coconut source)
                b = _coconut_match_set_name_b  #113 (line in Coconut source)
                if name in _DISTINCT:  #113 (line in Coconut source)

                    return list(dict.fromkeys([*a, *b]))  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut_match_check_0 = False  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #114 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #114 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_7  #114 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_8  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                a = _coconut_match_set_name_a  #114 (line in Coconut source)
                b = _coconut_match_set_name_b  #114 (line in Coconut source)

                return _coconut_tail_call_of(mappend)(a, b)  #114 (line in Coconut source)




        if _coconut_match_check_0 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _combined', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




emptyBuildInfo = BuildInfo()  #118 (line in Coconut source)


def allLanguages(info: BuildInfo) -> _coconut.typing.Sequence[Language]:  #121 (line in Coconut source)
    """
    allLanguages :: BuildInfo -> [Language]
    """  #124 (line in Coconut source)
    return [*info.defaultLanguage, *info.otherLanguages]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLanguages)  #121 (line in Coconut source)


def allExtensions(info: BuildInfo) -> _coconut.typing.Sequence[Extension]:  #128 (line in Coconut source)
    """
    allExtensions :: BuildInfo -> [Extension]
    -- those that are on everywhere, and those that modules may turn on
    """  #132 (line in Coconut source)
    return [*usedExtensions(info), *info.otherExtensions]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allExtensions)  #128 (line in Coconut source)


def usedExtensions(info: BuildInfo) -> _coconut.typing.Sequence[Extension]:  #136 (line in Coconut source)
    """
    usedExtensions :: BuildInfo -> [Extension]
    -- those that are on everywhere
    """  #140 (line in Coconut source)
    return [*info.oldExtensions, *info.defaultExtensions]  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usedExtensions)  #136 (line in Coconut source)


def usesTemplateHaskellOrQQ(info: BuildInfo) -> bool:  #144 (line in Coconut source)
    """
    usesTemplateHaskellOrQQ :: BuildInfo -> Bool
    """  #147 (line in Coconut source)
    return any(  #148 (line in Coconut source)
        (extension in allExtensions(info)  #149 (line in Coconut source)
        for extension in [  #150 (line in Coconut source)
            EnableExtension("TemplateHaskell"),  #151 (line in Coconut source)
            EnableExtension("QuasiQuotes")]))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usesTemplateHaskellOrQQ)  #144 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    def _options_for(compiler: CompilerFlavor, options: PerCompilerFlavor[_coconut.typing.Sequence[str]]) -> _coconut.typing.Sequence[str]:  #157 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, GHC, 'GHC', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, GHCJS, 'GHCJS', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(GHC, _coconut.typing.cast(GHC, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(compiler, _coconut_case_instance_0):  #159 (line in Coconut source)
            return options.ghc  #159 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(GHCJS, _coconut.typing.cast(GHCJS, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(compiler, _coconut_case_instance_1):  #160 (line in Coconut source)
            return options.ghcjs  #160 (line in Coconut source)
        return []  #161 (line in Coconut source)


else:  #157 (line in Coconut source)
    @_coconut_match_params('1 compiler, options', {"compiler": 'CompilerFlavor', "options": 'PerCompilerFlavor[_coconut.typing.Sequence[str]]', "return": '_coconut.typing.Sequence[str]'})  #157 (line in Coconut source)
    def _options_for(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, GHC if TYPE_CHECKING or _coconut_type(GHC) is _coconut_type else _coconut_checkable(GHC)):  #159 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, GHC, 'GHC', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_10  #159 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_1 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #159 (line in Coconut source)
                        _coconut_match_check_1 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, GHC, 'GHC', 0, ())  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                options = _coconut_match_set_name_options  #159 (line in Coconut source)

                return options.ghc  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, GHCJS if TYPE_CHECKING or _coconut_type(GHCJS) is _coconut_type else _coconut_checkable(GHCJS)):  #160 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, GHCJS, 'GHCJS', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_13  #160 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #160 (line in Coconut source)
                        _coconut_match_check_1 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, GHCJS, 'GHCJS', 0, ())  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                options = _coconut_match_set_name_options  #160 (line in Coconut source)

                return options.ghcjs  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2:  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)

                return []  #161 (line in Coconut source)



        if not _coconut_match_check_1:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _options_for', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #157 (line in Coconut source)




@_coconut_tco  #164 (line in Coconut source)
def hcOptions(compiler: CompilerFlavor, info: BuildInfo) -> _coconut.typing.Sequence[str]:  #164 (line in Coconut source)
    """
    hcOptions :: CompilerFlavor -> BuildInfo -> [String]
    -- the options for a compiler
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_options_for)(compiler, info.options)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcOptions)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def hcProfOptions(compiler: CompilerFlavor, info: BuildInfo) -> _coconut.typing.Sequence[str]:  #172 (line in Coconut source)
    """
    hcProfOptions :: CompilerFlavor -> BuildInfo -> [String]
    -- also when profiling
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_options_for)(compiler, info.profOptions)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcProfOptions)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def hcSharedOptions(compiler: CompilerFlavor, info: BuildInfo) -> _coconut.typing.Sequence[str]:  #180 (line in Coconut source)
    """
    hcSharedOptions :: CompilerFlavor -> BuildInfo -> [String]
    -- also for shared libraries
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_options_for)(compiler, info.sharedOptions)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcSharedOptions)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def hcProfSharedOptions(compiler: CompilerFlavor, info: BuildInfo) -> _coconut.typing.Sequence[str]:  #188 (line in Coconut source)
    """
    hcProfSharedOptions :: CompilerFlavor -> BuildInfo -> [String]
    -- also for shared libraries with profiling
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_options_for)(compiler, info.profSharedOptions)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcProfSharedOptions)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def hcStaticOptions(compiler: CompilerFlavor, info: BuildInfo) -> _coconut.typing.Sequence[str]:  #196 (line in Coconut source)
    """
    hcStaticOptions :: CompilerFlavor -> BuildInfo -> [String]
    -- also for static libraries
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_options_for)(compiler, info.staticOptions)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcStaticOptions)  #196 (line in Coconut source)


__all__ = [  #204 (line in Coconut source)
    "allExtensions",  #205 (line in Coconut source)
    "allLanguages",  #206 (line in Coconut source)
    "BuildInfo",  #207 (line in Coconut source)
    "emptyBuildInfo",  #208 (line in Coconut source)
    "hcOptions",  #209 (line in Coconut source)
    "hcProfOptions",  #210 (line in Coconut source)
    "hcProfSharedOptions",  #211 (line in Coconut source)
    "hcSharedOptions",  #212 (line in Coconut source)
    "hcStaticOptions",  #213 (line in Coconut source)
    "usedExtensions",  #214 (line in Coconut source)
    "usesTemplateHaskellOrQQ"]  #215 (line in Coconut source)
