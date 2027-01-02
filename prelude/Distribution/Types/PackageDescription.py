#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26c2782d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/PackageDescription.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.PackageDescription: everything that a .cabal file says
about a package, once its conditions have been decided.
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

from prelude.Data.Maybe import listToMaybe  #8 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_0  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV2_2  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #9 (line in Coconut source)
from prelude.Distribution.Compiler import CompilerFlavor  #14 (line in Coconut source)
from prelude.Distribution.License import License  #15 (line in Coconut source)
from prelude.Distribution.License import UnspecifiedLicense  #15 (line in Coconut source)
from prelude.Distribution.License import licenseToSPDX  #15 (line in Coconut source)
from prelude.Distribution.SPDX.License import AnyLicense  #16 (line in Coconut source)
from prelude.Distribution.Types.Benchmark import Benchmark  #17 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #18 (line in Coconut source)
from prelude.Distribution.Types.BuildType import BuildType  #19 (line in Coconut source)
from prelude.Distribution.Types.BuildType import Custom  #19 (line in Coconut source)
from prelude.Distribution.Types.BuildType import Simple  #19 (line in Coconut source)
from prelude.Distribution.Types.Component import CBench  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import CExe  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import CFLib  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import CLib  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import CTest  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import Component  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import componentBuildInfo  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import componentBuildable  #20 (line in Coconut source)
from prelude.Distribution.Types.Component import componentName  #20 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import ComponentName  #31 (line in Coconut source)
from prelude.Distribution.Types.ComponentRequestedSpec import AnyComponentRequestedSpec  #32 (line in Coconut source)
from prelude.Distribution.Types.ComponentRequestedSpec import componentEnabled  #32 (line in Coconut source)
from prelude.Distribution.Types.Dependency import Dependency  #36 (line in Coconut source)
from prelude.Distribution.Types.Executable import Executable  #37 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import ForeignLib  #38 (line in Coconut source)
from prelude.Distribution.Types.HookedBuildInfo import HookedBuildInfo  #39 (line in Coconut source)
from prelude.Distribution.Types.Library import Library  #40 (line in Coconut source)
from prelude.Distribution.Types.PackageId import PackageIdentifier  #41 (line in Coconut source)
from prelude.Distribution.Types.PackageName import PackageName  #42 (line in Coconut source)
from prelude.Distribution.Types.SetupBuildInfo import SetupBuildInfo  #43 (line in Coconut source)
from prelude.Distribution.Types.SourceRepo import SourceRepo  #44 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import TestSuite  #45 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #46 (line in Coconut source)
from prelude.Distribution.Types.Version import nullVersion  #47 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #48 (line in Coconut source)
from prelude.Distribution.Utils.Path import RelativePath  #49 (line in Coconut source)
from prelude.Distribution.Utils.Path import SymbolicPath  #49 (line in Coconut source)
from prelude.Distribution.Utils.Path import sameDirectory  #49 (line in Coconut source)
from prelude.base.classes import mappend  #50 (line in Coconut source)
from prelude.base.deriving import Ord  #51 (line in Coconut source)
from prelude.base.deriving import Read  #51 (line in Coconut source)
from prelude.base.deriving import deriving  #51 (line in Coconut source)
from prelude.base.foldable import mapM_  #52 (line in Coconut source)
from prelude.base.io import IO  #53 (line in Coconut source)
from prelude.base.show import show  #54 (line in Coconut source)
from prelude.base.types import Either  #55 (line in Coconut source)
from prelude.base.types import Just  #55 (line in Coconut source)
from prelude.base.types import Maybe  #55 (line in Coconut source)
from prelude.base.types import Nothing  #55 (line in Coconut source)
from prelude.base.types import Right  #55 (line in Coconut source)
from prelude.base.types import Unit  #55 (line in Coconut source)
from prelude.base.types import either  #55 (line in Coconut source)
from prelude.base.types import error  #55 (line in Coconut source)
from prelude.base.types import maybe  #55 (line in Coconut source)
from prelude.base.types import nothing  #55 (line in Coconut source)

_NONE: T.Any = []  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
_UNKNOWN = PackageIdentifier(PackageName(""), nullVersion)  #69 (line in Coconut source)


@deriving(Ord, Read)  #72 (line in Coconut source)
class PackageDescription(_coconut.NamedTuple("PackageDescription", [("specVersion", 'CabalSpecVersion'), ("package", 'PackageIdentifier'), ("licenseRaw", 'Either[AnyLicense, License]'), ("licenseFiles", '_coconut.typing.Sequence[RelativePath]'), ("copyright", 'str'), ("maintainer", 'str'), ("author", 'str'), ("stability", 'str'), ("testedWith", '_coconut.typing.Sequence[(_coconut.typing.Tuple[CompilerFlavor, VersionRange])]'), ("homepage", 'str'), ("pkgUrl", 'str'), ("bugReports", 'str'), ("sourceRepos", '_coconut.typing.Sequence[SourceRepo]'), ("synopsis", 'str'), ("description", 'str'), ("category", 'str'), ("customFieldsPD", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("buildTypeRaw", 'Maybe[BuildType]'), ("setupBuildInfo", 'Maybe[SetupBuildInfo]'), ("library", 'Maybe[Library]'), ("subLibraries", '_coconut.typing.Sequence[Library]'), ("executables", '_coconut.typing.Sequence[Executable]'), ("foreignLibs", '_coconut.typing.Sequence[ForeignLib]'), ("testSuites", '_coconut.typing.Sequence[TestSuite]'), ("benchmarks", '_coconut.typing.Sequence[Benchmark]'), ("dataFiles", '_coconut.typing.Sequence[RelativePath]'), ("dataDir", 'SymbolicPath'), ("extraSrcFiles", '_coconut.typing.Sequence[RelativePath]'), ("extraTmpFiles", '_coconut.typing.Sequence[RelativePath]'), ("extraDocFiles", '_coconut.typing.Sequence[RelativePath]'), ("extraFiles", '_coconut.typing.Sequence[RelativePath]')])):  #73 (line in Coconut source)
    """
    data PackageDescription = PackageDescription
        { specVersion :: CabalSpecVersion, package :: PackageIdentifier
        , licenseRaw :: Either SPDX.License License, ... }
        deriving (Eq, Ord, Show, Read)
    -- one field for each that a .cabal file has, and the package's components
    """  #112 (line in Coconut source)

    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('specVersion', 'package', 'licenseRaw', 'licenseFiles', 'copyright', 'maintainer', 'author', 'stability', 'testedWith', 'homepage', 'pkgUrl', 'bugReports', 'sourceRepos', 'synopsis', 'description', 'category', 'customFieldsPD', 'buildTypeRaw', 'setupBuildInfo', 'library', 'subLibraries', 'executables', 'foreignLibs', 'testSuites', 'benchmarks', 'dataFiles', 'dataDir', 'extraSrcFiles', 'extraTmpFiles', 'extraDocFiles', 'extraFiles')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        specVersion: CabalSpecVersion  #73 (line in Coconut source)
        package: PackageIdentifier  #73 (line in Coconut source)
        licenseRaw: Either[AnyLicense, License]  #73 (line in Coconut source)
        licenseFiles: _coconut.typing.Sequence[RelativePath]  #73 (line in Coconut source)
        copyright: str  #73 (line in Coconut source)
        maintainer: str  #73 (line in Coconut source)
        author: str  #73 (line in Coconut source)
        stability: str  #73 (line in Coconut source)
        testedWith: _coconut.typing.Sequence[(_coconut.typing.Tuple[CompilerFlavor, VersionRange])]  #73 (line in Coconut source)
        homepage: str  #73 (line in Coconut source)
        pkgUrl: str  #73 (line in Coconut source)
        bugReports: str  #73 (line in Coconut source)
        sourceRepos: _coconut.typing.Sequence[SourceRepo]  #73 (line in Coconut source)
        synopsis: str  #73 (line in Coconut source)
        description: str  #73 (line in Coconut source)
        category: str  #73 (line in Coconut source)
        customFieldsPD: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #73 (line in Coconut source)
        buildTypeRaw: Maybe[BuildType]  #73 (line in Coconut source)
        setupBuildInfo: Maybe[SetupBuildInfo]  #73 (line in Coconut source)
        library: Maybe[Library]  #73 (line in Coconut source)
        subLibraries: _coconut.typing.Sequence[Library]  #73 (line in Coconut source)
        executables: _coconut.typing.Sequence[Executable]  #73 (line in Coconut source)
        foreignLibs: _coconut.typing.Sequence[ForeignLib]  #73 (line in Coconut source)
        testSuites: _coconut.typing.Sequence[TestSuite]  #73 (line in Coconut source)
        benchmarks: _coconut.typing.Sequence[Benchmark]  #73 (line in Coconut source)
        dataFiles: _coconut.typing.Sequence[RelativePath]  #73 (line in Coconut source)
        dataDir: SymbolicPath  #73 (line in Coconut source)
        extraSrcFiles: _coconut.typing.Sequence[RelativePath]  #73 (line in Coconut source)
        extraTmpFiles: _coconut.typing.Sequence[RelativePath]  #73 (line in Coconut source)
        extraDocFiles: _coconut.typing.Sequence[RelativePath]  #73 (line in Coconut source)
        extraFiles: _coconut.typing.Sequence[RelativePath]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (specVersion, package, licenseRaw, licenseFiles, copyright, maintainer, author, stability, testedWith, homepage, pkgUrl, bugReports, sourceRepos, synopsis, description, category, customFieldsPD, buildTypeRaw, setupBuildInfo, library, subLibraries, executables, foreignLibs, testSuites, benchmarks, dataFiles, dataDir, extraSrcFiles, extraTmpFiles, extraDocFiles, extraFiles,) = _coconut.data_field_getters(31)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    def __new__(cls,  #73 (line in Coconut source)
        specVersion: CabalSpecVersion=CabalSpecV1_0(),  #74 (line in Coconut source)
        package: PackageIdentifier=_UNKNOWN,  #75 (line in Coconut source)
        licenseRaw: Either[AnyLicense, License]=Right(UnspecifiedLicense()),  #76 (line in Coconut source)
        licenseFiles: _coconut.typing.Sequence[RelativePath]=_NONE,  #77 (line in Coconut source)
        copyright: str="",  #78 (line in Coconut source)
        maintainer: str="",  #79 (line in Coconut source)
        author: str="",  #80 (line in Coconut source)
        stability: str="",  #81 (line in Coconut source)
        testedWith: _coconut.typing.Sequence[(_coconut.typing.Tuple[CompilerFlavor, VersionRange])]=_NONE,  #82 (line in Coconut source)
        homepage: str="",  #83 (line in Coconut source)
        pkgUrl: str="",  #84 (line in Coconut source)
        bugReports: str="",  #85 (line in Coconut source)
        sourceRepos: _coconut.typing.Sequence[SourceRepo]=_NONE,  #86 (line in Coconut source)
        synopsis: str="",  #87 (line in Coconut source)
        description: str="",  #88 (line in Coconut source)
        category: str="",  #89 (line in Coconut source)
        customFieldsPD: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=_NONE,  #90 (line in Coconut source)
        buildTypeRaw: Maybe[BuildType]=nothing,  #91 (line in Coconut source)
        setupBuildInfo: Maybe[SetupBuildInfo]=nothing,  #92 (line in Coconut source)
        library: Maybe[Library]=nothing,  #93 (line in Coconut source)
        subLibraries: _coconut.typing.Sequence[Library]=_NONE,  #94 (line in Coconut source)
        executables: _coconut.typing.Sequence[Executable]=_NONE,  #95 (line in Coconut source)
        foreignLibs: _coconut.typing.Sequence[ForeignLib]=_NONE,  #96 (line in Coconut source)
        testSuites: _coconut.typing.Sequence[TestSuite]=_NONE,  #97 (line in Coconut source)
        benchmarks: _coconut.typing.Sequence[Benchmark]=_NONE,  #98 (line in Coconut source)
        dataFiles: _coconut.typing.Sequence[RelativePath]=_NONE,  #99 (line in Coconut source)
        dataDir: SymbolicPath=sameDirectory,  #100 (line in Coconut source)
        extraSrcFiles: _coconut.typing.Sequence[RelativePath]=_NONE,  #101 (line in Coconut source)
        extraTmpFiles: _coconut.typing.Sequence[RelativePath]=_NONE,  #102 (line in Coconut source)
        extraDocFiles: _coconut.typing.Sequence[RelativePath]=_NONE,  #103 (line in Coconut source)
        extraFiles: _coconut.typing.Sequence[RelativePath]=_NONE):  #104 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (specVersion, package, licenseRaw, licenseFiles, copyright, maintainer, author, stability, testedWith, homepage, pkgUrl, bugReports, sourceRepos, synopsis, description, category, customFieldsPD, buildTypeRaw, setupBuildInfo, library, subLibraries, executables, foreignLibs, testSuites, benchmarks, dataFiles, dataDir, extraSrcFiles, extraTmpFiles, extraDocFiles, extraFiles))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23], 24: __new__.__defaults__[24], 25: __new__.__defaults__[25], 26: __new__.__defaults__[26], 27: __new__.__defaults__[27], 28: __new__.__defaults__[28], 29: __new__.__defaults__[29], 30: __new__.__defaults__[30]}  #73 (line in Coconut source)
        _field_defaults = {"specVersion": __new__.__defaults__[0], "package": __new__.__defaults__[1], "licenseRaw": __new__.__defaults__[2], "licenseFiles": __new__.__defaults__[3], "copyright": __new__.__defaults__[4], "maintainer": __new__.__defaults__[5], "author": __new__.__defaults__[6], "stability": __new__.__defaults__[7], "testedWith": __new__.__defaults__[8], "homepage": __new__.__defaults__[9], "pkgUrl": __new__.__defaults__[10], "bugReports": __new__.__defaults__[11], "sourceRepos": __new__.__defaults__[12], "synopsis": __new__.__defaults__[13], "description": __new__.__defaults__[14], "category": __new__.__defaults__[15], "customFieldsPD": __new__.__defaults__[16], "buildTypeRaw": __new__.__defaults__[17], "setupBuildInfo": __new__.__defaults__[18], "library": __new__.__defaults__[19], "subLibraries": __new__.__defaults__[20], "executables": __new__.__defaults__[21], "foreignLibs": __new__.__defaults__[22], "testSuites": __new__.__defaults__[23], "benchmarks": __new__.__defaults__[24], "dataFiles": __new__.__defaults__[25], "dataDir": __new__.__defaults__[26], "extraSrcFiles": __new__.__defaults__[27], "extraTmpFiles": __new__.__defaults__[28], "extraDocFiles": __new__.__defaults__[29], "extraFiles": __new__.__defaults__[30]}  #73 (line in Coconut source)
    __record_syntax__ = True  #114 (line in Coconut source)


    #: emptyPackageDescription :: PackageDescription
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('specVersion', 'package', 'licenseRaw', 'licenseFiles', 'copyright', 'maintainer', 'author', 'stability', 'testedWith', 'homepage', 'pkgUrl', 'bugReports', 'sourceRepos', 'synopsis', 'description', 'category', 'customFieldsPD', 'buildTypeRaw', 'setupBuildInfo', 'library', 'subLibraries', 'executables', 'foreignLibs', 'testSuites', 'benchmarks', 'dataFiles', 'dataDir', 'extraSrcFiles', 'extraTmpFiles', 'extraDocFiles', 'extraFiles'))  #114 (line in Coconut source)

emptyPackageDescription = PackageDescription()  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def license_(pkg: PackageDescription) -> AnyLicense:  #121 (line in Coconut source)
    """
    license :: PackageDescription -> SPDX.License
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda x: x, licenseToSPDX, pkg.licenseRaw)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(license_)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def buildType(pkg: PackageDescription) -> BuildType:  #128 (line in Coconut source)
    """
    buildType :: PackageDescription -> BuildType
    -- or what it is if it isn't given
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #133 (line in Coconut source)
        Simple()  #134 (line in Coconut source)
        if pkg.specVersion >= CabalSpecV2_2() and pkg.setupBuildInfo == nothing  #135 (line in Coconut source)
        else Custom(),  #136 (line in Coconut source)
        lambda x: x,  #137 (line in Coconut source)
        pkg.buildTypeRaw)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildType)  #128 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def _with(  #142 (line in Coconut source)
    parts: _coconut.typing.Sequence[_coconut_typevar_A_0],  #143 (line in Coconut source)
    info: _coconut.typing.Callable[[_coconut_typevar_A_0], BuildInfo],  #144 (line in Coconut source)
    action: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[Unit]]  #145 (line in Coconut source)
    ) -> IO[Unit]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(action, [part for part in parts if info(part).buildable])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def hasPublicLib(pkg: PackageDescription) -> bool:  #150 (line in Coconut source)
    """
    hasPublicLib :: PackageDescription -> Bool
    -- whether it has a main library, which can be built
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(False, ((lambda _coconut_obj: _coconut_obj.libBuildInfo.buildable) if TYPE_CHECKING else _coconut.operator.attrgetter("libBuildInfo.buildable")), pkg.library)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasPublicLib)  #150 (line in Coconut source)


def hasLibs(pkg: PackageDescription) -> bool:  #158 (line in Coconut source)
    """
    hasLibs :: PackageDescription -> Bool
    -- whether any can be built, as for the other functions like it
    """  #162 (line in Coconut source)
    return any((library.libBuildInfo.buildable for library in allLibraries(pkg)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasLibs)  #158 (line in Coconut source)


def allLibraries(pkg: PackageDescription) -> _coconut.typing.Sequence[Library]:  #166 (line in Coconut source)
    """
    allLibraries :: PackageDescription -> [Library]
    """  #169 (line in Coconut source)
    return [*pkg.library, *pkg.subLibraries]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLibraries)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def withLib(pkg: PackageDescription, action: _coconut.typing.Callable[[Library], IO[Unit]]) -> IO[Unit]:  #173 (line in Coconut source)
    """
    withLib :: PackageDescription -> (Library -> IO ()) -> IO ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_with)(allLibraries(pkg), ((lambda _coconut_obj: _coconut_obj.libBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("libBuildInfo")), action)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLib)  #173 (line in Coconut source)


def hasExes(pkg: PackageDescription) -> bool:  #180 (line in Coconut source)
    """
    hasExes :: PackageDescription -> Bool
    """  #183 (line in Coconut source)
    return any((exe.buildInfo.buildable for exe in pkg.executables))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasExes)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def withExe(pkg: PackageDescription, action: _coconut.typing.Callable[[Executable], IO[Unit]]) -> IO[Unit]:  #187 (line in Coconut source)
    """
    withExe :: PackageDescription -> (Executable -> IO ()) -> IO ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_with)(pkg.executables, ((lambda _coconut_obj: _coconut_obj.buildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("buildInfo")), action)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExe)  #187 (line in Coconut source)


def hasTests(pkg: PackageDescription) -> bool:  #194 (line in Coconut source)
    """
    hasTests :: PackageDescription -> Bool
    """  #197 (line in Coconut source)
    return any((test.testBuildInfo.buildable for test in pkg.testSuites))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasTests)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def withTest(pkg: PackageDescription, action: _coconut.typing.Callable[[TestSuite], IO[Unit]]) -> IO[Unit]:  #201 (line in Coconut source)
    """
    withTest :: PackageDescription -> (TestSuite -> IO ()) -> IO ()
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(_with)(pkg.testSuites, ((lambda _coconut_obj: _coconut_obj.testBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("testBuildInfo")), action)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTest)  #201 (line in Coconut source)


def hasBenchmarks(pkg: PackageDescription) -> bool:  #208 (line in Coconut source)
    """
    hasBenchmarks :: PackageDescription -> Bool
    """  #211 (line in Coconut source)
    return any((bench.benchmarkBuildInfo.buildable for bench in pkg.benchmarks))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasBenchmarks)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def withBenchmark(pkg: PackageDescription, action: _coconut.typing.Callable[[Benchmark], IO[Unit]]) -> IO[Unit]:  #215 (line in Coconut source)
    """
    withBenchmark :: PackageDescription -> (Benchmark -> IO ()) -> IO ()
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_with)(pkg.benchmarks, ((lambda _coconut_obj: _coconut_obj.benchmarkBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("benchmarkBuildInfo")), action)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBenchmark)  #215 (line in Coconut source)


def hasForeignLibs(pkg: PackageDescription) -> bool:  #222 (line in Coconut source)
    """
    hasForeignLibs :: PackageDescription -> Bool
    """  #225 (line in Coconut source)
    return any((library.foreignLibBuildInfo.buildable for library in pkg.foreignLibs))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasForeignLibs)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def withForeignLib(pkg: PackageDescription, action: _coconut.typing.Callable[[ForeignLib], IO[Unit]]) -> IO[Unit]:  #229 (line in Coconut source)
    """
    withForeignLib :: PackageDescription -> (ForeignLib -> IO ()) -> IO ()
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_with)(pkg.foreignLibs, ((lambda _coconut_obj: _coconut_obj.foreignLibBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("foreignLibBuildInfo")), action)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withForeignLib)  #229 (line in Coconut source)


def pkgComponents(pkg: PackageDescription) -> _coconut.typing.Sequence[Component]:  #236 (line in Coconut source)
    """
    pkgComponents :: PackageDescription -> [Component]
    """  #239 (line in Coconut source)
    return [  #240 (line in Coconut source)
        *map(CLib, allLibraries(pkg)),  #241 (line in Coconut source)
        *map(CFLib, pkg.foreignLibs),  #242 (line in Coconut source)
        *map(CExe, pkg.executables),  #243 (line in Coconut source)
        *map(CTest, pkg.testSuites),  #244 (line in Coconut source)
        *map(CBench, pkg.benchmarks)]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pkgComponents)  #236 (line in Coconut source)


def pkgBuildableComponents(pkg: PackageDescription) -> _coconut.typing.Sequence[Component]:  #249 (line in Coconut source)
    """
    pkgBuildableComponents :: PackageDescription -> [Component]
    """  #252 (line in Coconut source)
    return [component for component in pkgComponents(pkg) if componentBuildable(component)]  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pkgBuildableComponents)  #249 (line in Coconut source)


def enabledComponents(  #256 (line in Coconut source)
    pkg: PackageDescription,  #257 (line in Coconut source)
    requested: AnyComponentRequestedSpec) -> _coconut.typing.Sequence[Component]:  #258 (line in Coconut source)
    """
    enabledComponents :: PackageDescription -> ComponentRequestedSpec -> [Component]
    """  #262 (line in Coconut source)
    return [  #263 (line in Coconut source)
        component  #264 (line in Coconut source)
        for component in pkgBuildableComponents(pkg)  #265 (line in Coconut source)
        if componentEnabled(requested, component)]  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enabledComponents)  #256 (line in Coconut source)


def allBuildInfo(pkg: PackageDescription) -> _coconut.typing.Sequence[BuildInfo]:  #270 (line in Coconut source)
    """
    allBuildInfo :: PackageDescription -> [BuildInfo]
    """  #273 (line in Coconut source)
    return [componentBuildInfo(component) for component in pkgComponents(pkg)]  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allBuildInfo)  #270 (line in Coconut source)


def enabledBuildInfos(  #277 (line in Coconut source)
    pkg: PackageDescription,  #278 (line in Coconut source)
    requested: AnyComponentRequestedSpec) -> _coconut.typing.Sequence[BuildInfo]:  #279 (line in Coconut source)
    """
    enabledBuildInfos :: PackageDescription -> ComponentRequestedSpec -> [BuildInfo]
    """  #283 (line in Coconut source)
    return [componentBuildInfo(component) for component in enabledComponents(pkg, requested)]  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enabledBuildInfos)  #277 (line in Coconut source)


def allBuildDepends(pkg: PackageDescription) -> _coconut.typing.Sequence[Dependency]:  #287 (line in Coconut source)
    """
    allBuildDepends :: PackageDescription -> [Dependency]
    """  #290 (line in Coconut source)
    return [dependency for info in allBuildInfo(pkg) for dependency in info.targetBuildDepends]  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allBuildDepends)  #287 (line in Coconut source)


def enabledBuildDepends(  #294 (line in Coconut source)
    pkg: PackageDescription,  #295 (line in Coconut source)
    requested: AnyComponentRequestedSpec) -> _coconut.typing.Sequence[Dependency]:  #296 (line in Coconut source)
    """
    enabledBuildDepends :: PackageDescription -> ComponentRequestedSpec -> [Dependency]
    """  #300 (line in Coconut source)
    return [  #301 (line in Coconut source)
        dependency  #302 (line in Coconut source)
        for info in enabledBuildInfos(pkg, requested)  #303 (line in Coconut source)
        for dependency in info.targetBuildDepends]  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enabledBuildDepends)  #294 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def _with_info(info: Maybe[BuildInfo], library: Maybe[Library]) -> Maybe[Library]:  #308 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #308 (line in Coconut source)
            if _coconut.isinstance(info, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #308 (line in Coconut source)
                pass  #308 (line in Coconut source)
            elif _coconut.isinstance(info, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #308 (line in Coconut source)
                _coconut.match_unhandled(info)  #308 (line in Coconut source)
                if _coconut.isinstance(library, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(library, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #308 (line in Coconut source)
                    pass  #308 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut.match_must_be_total(library)  #308 (line in Coconut source)
            else:  #308 (line in Coconut source)
                _coconut.match_unhandled(info)  #308 (line in Coconut source)
                if _coconut.isinstance(library, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #308 (line in Coconut source)
                    pass  #308 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut.match_must_be_total(library)  #308 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        if _coconut.is_instance(info, _coconut_case_instance_0):  #310 (line in Coconut source)
            return library  #310 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #311 (line in Coconut source)
        if _coconut.is_instance(library, _coconut_case_instance_1):  #311 (line in Coconut source)
            return nothing  #311 (line in Coconut source)
        if _coconut.isinstance(info, Just) and _coconut.isinstance(library, Just):  #313 (line in Coconut source)
            _coconut_case_info_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(info))[0]  #313 (line in Coconut source)
            _coconut_case_library_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(library))[0]  #313 (line in Coconut source)
            return (Just(_coconut_case_library_0._replace(libBuildInfo=mappend(_coconut_case_info_0, _coconut_case_library_0.libBuildInfo))))  #313 (line in Coconut source)


        raise _coconut.NotImplementedError  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    @_coconut_match_params('1 info, library', {"info": 'Maybe[BuildInfo]', "library": 'Maybe[Library]', "return": 'Maybe[Library]'})  #308 (line in Coconut source)
    def _with_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #308 (line in Coconut source)
        if not _coconut_match_check_0:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("library" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #310 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("library")  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #310 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    _coconut_match_set_name_library = _coconut_match_temp_1  #310 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_0 = True  #310 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #310 (line in Coconut source)
                        _coconut_match_check_0 = None  #310 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #310 (line in Coconut source)
            if _coconut_match_check_0:  #310 (line in Coconut source)
                library = _coconut_match_set_name_library  #310 (line in Coconut source)

                return library  #310 (line in Coconut source)

        if not _coconut_match_check_0:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 2:  #311 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #311 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_0 = True  #311 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #311 (line in Coconut source)
                        _coconut_match_check_0 = None  #311 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #311 (line in Coconut source)
            if _coconut_match_check_0:  #311 (line in Coconut source)

                return nothing  #311 (line in Coconut source)

        if not _coconut_match_check_0:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 2:  #312 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #312 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #312 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #312 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #312 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_7[0]  #312 (line in Coconut source)
                        _coconut_match_set_name_library = _coconut_match_temp_8[0]  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_0 = True  #312 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #312 (line in Coconut source)
                        _coconut_match_check_0 = None  #312 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #312 (line in Coconut source)
            if _coconut_match_check_0:  #312 (line in Coconut source)
                info = _coconut_match_set_name_info  #312 (line in Coconut source)
                library = _coconut_match_set_name_library  #312 (line in Coconut source)

                return _coconut_tail_call_of(Just)(library._replace(libBuildInfo=mappend(info, library.libBuildInfo)))  #313 (line in Coconut source)



        if not _coconut_match_check_0:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_info', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #308 (line in Coconut source)




def _update_first(  #317 (line in Coconut source)
    executables: _coconut.typing.Sequence[Executable],  #318 (line in Coconut source)
    item: (_coconut.typing.Tuple[UnqualComponentName, BuildInfo])) -> _coconut.typing.Sequence[Executable]:  #319 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_info_0 = item  #325 (line in Coconut source)
    _coconut_where_place_0 = next(  #326 (line in Coconut source)
        (i for i, exe in enumerate(executables) if exe.exeName == _coconut_where_name_0), None)  #327 (line in Coconut source)


    return [  #321 (line in Coconut source)
        exe._replace(buildInfo=mappend(_coconut_where_info_0, exe.buildInfo)) if i == _coconut_where_place_0 else exe  #322 (line in Coconut source)
        for i, exe in enumerate(executables)]  #323 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update_first)  #317 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def updatePackageDescription(  #331 (line in Coconut source)
    hooked: HookedBuildInfo,  #332 (line in Coconut source)
    pkg: PackageDescription  #333 (line in Coconut source)
    ) -> PackageDescription:  #334 (line in Coconut source)
    """
    updatePackageDescription :: HookedBuildInfo -> PackageDescription -> PackageDescription
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(pkg._replace)(  #338 (line in Coconut source)
        library=_with_info(hooked[0], pkg.library),  #339 (line in Coconut source)
        executables=reduce(_update_first, reversed(hooked[1]), pkg.executables))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updatePackageDescription)  #331 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def lookupComponent(pkg: PackageDescription, name: ComponentName) -> Maybe[Component]:  #344 (line in Coconut source)
    """
    lookupComponent :: PackageDescription -> ComponentName -> Maybe Component
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([found for found in pkgComponents(pkg) if componentName(found) == name])  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupComponent)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def getComponent(pkg: PackageDescription, name: ComponentName) -> Component:  #351 (line in Coconut source)
    """
    getComponent :: PackageDescription -> ComponentName -> Component
    """  #354 (line in Coconut source)
    _coconut_case_match_to_0 = lookupComponent(pkg, name)  #355 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #356 (line in Coconut source)
    if TYPE_CHECKING:  #356 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #356 (line in Coconut source)
        _coconut_match_set_name_component = _coconut.unmatched  #356 (line in Coconut source)
        component = _coconut.unmatched  #356 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #356 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #356 (line in Coconut source)
            _coconut_match_set_name_component = _coconut_match_temp_9[0]  #356 (line in Coconut source)
            _coconut_case_match_check_0 = True  #356 (line in Coconut source)
    if _coconut_case_match_check_0:  #356 (line in Coconut source)
        component = _coconut_match_set_name_component  #356 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #356 (line in Coconut source)
        return component  #356 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #357 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #357 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #357 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #357 (line in Coconut source)
                _coconut_case_match_check_0 = True  #357 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #357 (line in Coconut source)
            return _coconut_tail_call_of(error)(  #357 (line in Coconut source)
                "internal error: the package description contains no "  #358 (line in Coconut source)
                + f"component corresponding to {show(name)}")  #359 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #355 (line in Coconut source)
                _coconut.match_already_handled()  #355 (line in Coconut source)
            else:  #355 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #355 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #355 (line in Coconut source)

    raise _coconut_MatchError('match lookupComponent(pkg, name):', _coconut_case_match_to_0)  #355 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getComponent)  #351 (line in Coconut source)


__all__ = [  #363 (line in Coconut source)
    "allBuildDepends",  #364 (line in Coconut source)
    "allBuildInfo",  #365 (line in Coconut source)
    "allLibraries",  #366 (line in Coconut source)
    "buildType",  #367 (line in Coconut source)
    "emptyPackageDescription",  #368 (line in Coconut source)
    "enabledBuildDepends",  #369 (line in Coconut source)
    "enabledBuildInfos",  #370 (line in Coconut source)
    "enabledComponents",  #371 (line in Coconut source)
    "getComponent",  #372 (line in Coconut source)
    "hasBenchmarks",  #373 (line in Coconut source)
    "hasExes",  #374 (line in Coconut source)
    "hasForeignLibs",  #375 (line in Coconut source)
    "hasLibs",  #376 (line in Coconut source)
    "hasPublicLib",  #377 (line in Coconut source)
    "hasTests",  #378 (line in Coconut source)
    "license_",  #379 (line in Coconut source)
    "lookupComponent",  #380 (line in Coconut source)
    "PackageDescription",  #381 (line in Coconut source)
    "pkgBuildableComponents",  #382 (line in Coconut source)
    "pkgComponents",  #383 (line in Coconut source)
    "updatePackageDescription",  #384 (line in Coconut source)
    "withBenchmark",  #385 (line in Coconut source)
    "withExe",  #386 (line in Coconut source)
    "withForeignLib",  #387 (line in Coconut source)
    "withLib",  #388 (line in Coconut source)
    "withTest"]  #389 (line in Coconut source)
