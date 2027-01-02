#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a9df6fd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/PackageDescription/FieldGrammar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.PackageDescription.FieldGrammar: what all of the fields of .cabal
files are.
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

from prelude.Data.Maybe import fromMaybe  #8 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_0  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_10  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_12  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_2  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV2_0  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV2_2  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_14  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_16  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_6  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_8  #9 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #9 (line in Coconut source)
from prelude.Distribution.Compiler import PerCompilerFlavor  #23 (line in Coconut source)
from prelude.Distribution.FieldGrammar import Codec  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import CommaFSep  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import CommaVCat  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import FSep  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import FieldGrammar  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import FilePathNT  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import MQuoted  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import NoCommaFSep  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import RelativePathNT  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import SpecLicense  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import SpecVersion  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import SymbolicPathNT  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import TestedWith  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import Token  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import Token_  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import VCat  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import alaList  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import alsoFrom  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import availableSince  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import availableSinceWarn  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import booleanFieldDef  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import constant  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import deprecatedSince  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import freeTextField  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import freeTextFieldDef  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import freeTextFieldDefST  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import knownField  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import monoidalField  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import optionalField  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import optionalFieldDef  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import prefixedFields  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import record  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import removedIn  #24 (line in Coconut source)
from prelude.Distribution.FieldGrammar import uniqueField  #24 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import ParseResult  #60 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import parseFailure  #60 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import parseWarning  #60 (line in Coconut source)
from prelude.Distribution.ModuleName import ModuleName  #65 (line in Coconut source)
from prelude.Distribution.Parsec import parsecToken  #66 (line in Coconut source)
from prelude.Distribution.Parsec import parsecWarning  #66 (line in Coconut source)
from prelude.Distribution.Parsec.Position import Position  #67 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTEmptyFilePath  #68 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTExtraBenchmarkModule  #68 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTExtraMainIs  #68 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarnType  #68 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #74 (line in Coconut source)
from prelude.Distribution.Pretty import showToken  #74 (line in Coconut source)
from prelude.Distribution.SPDX import NONE  #75 (line in Coconut source)
from prelude.Distribution.Types.Benchmark import Benchmark  #76 (line in Coconut source)
from prelude.Distribution.Types.Benchmark import emptyBenchmark  #76 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkInterface import BenchmarkExeV10  #77 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkInterface import BenchmarkUnsupported  #77 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkType import BenchmarkType  #81 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkType import BenchmarkTypeExe  #81 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkType import benchmarkTypeExe  #81 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkType import knownBenchmarkTypes  #81 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #87 (line in Coconut source)
from prelude.Distribution.Types.BuildType import BuildType  #88 (line in Coconut source)
from prelude.Distribution.Types.Dependency import Dependency  #89 (line in Coconut source)
from prelude.Distribution.Types.ExeDependency import ExeDependency  #90 (line in Coconut source)
from prelude.Distribution.Types.Executable import Executable  #91 (line in Coconut source)
from prelude.Distribution.Types.ExecutableScope import ExecutablePublic  #92 (line in Coconut source)
from prelude.Distribution.Types.ExecutableScope import ExecutableScope  #92 (line in Coconut source)
from prelude.Distribution.Types.Flag import FlagName  #93 (line in Coconut source)
from prelude.Distribution.Types.Flag import PackageFlag  #93 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import ForeignLib  #94 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import LibVersionInfo  #94 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibOption import ForeignLibOption  #95 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import ForeignLibType  #96 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import ForeignLibTypeUnknown  #96 (line in Coconut source)
from prelude.Distribution.Types.LegacyExeDependency import LegacyExeDependency  #100 (line in Coconut source)
from prelude.Distribution.Types.Library import Library  #101 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LMainLibName  #102 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LibraryName  #102 (line in Coconut source)
from prelude.Distribution.Types.LibraryVisibility import LibraryVisibility  #103 (line in Coconut source)
from prelude.Distribution.Types.LibraryVisibility import LibraryVisibilityPrivate  #103 (line in Coconut source)
from prelude.Distribution.Types.LibraryVisibility import LibraryVisibilityPublic  #103 (line in Coconut source)
from prelude.Distribution.Types.Mixin import Mixin  #108 (line in Coconut source)
from prelude.Distribution.Types.ModuleReexport import ModuleReexport  #109 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import PackageDescription  #110 (line in Coconut source)
from prelude.Distribution.Types.PackageId import PackageIdentifier  #111 (line in Coconut source)
from prelude.Distribution.Types.PackageName import PackageName  #112 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigDependency import PkgconfigDependency  #113 (line in Coconut source)
from prelude.Distribution.Types.SetupBuildInfo import SetupBuildInfo  #114 (line in Coconut source)
from prelude.Distribution.Types.SourceRepo import RepoKind  #115 (line in Coconut source)
from prelude.Distribution.Types.SourceRepo import RepoType  #115 (line in Coconut source)
from prelude.Distribution.Types.SourceRepo import SourceRepo  #115 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import TestSuite  #116 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import emptyTestSuite  #116 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import TestSuiteExeV10  #117 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import TestSuiteLibV09  #117 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import TestSuiteUnsupported  #117 (line in Coconut source)
from prelude.Distribution.Types.TestType import TestType  #122 (line in Coconut source)
from prelude.Distribution.Types.TestType import TestTypeExe  #122 (line in Coconut source)
from prelude.Distribution.Types.TestType import TestTypeLib  #122 (line in Coconut source)
from prelude.Distribution.Types.TestType import knownTestTypes  #122 (line in Coconut source)
from prelude.Distribution.Types.TestType import testTypeExe  #122 (line in Coconut source)
from prelude.Distribution.Types.TestType import testTypeLib  #122 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #130 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #131 (line in Coconut source)
from prelude.Distribution.Utils.Path import sameDirectory  #132 (line in Coconut source)
from prelude.Language.Haskell.Extension import Extension  #133 (line in Coconut source)
from prelude.Language.Haskell.Extension import Language  #133 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #134 (line in Coconut source)
from prelude.Text.Parsec import try_ as attempt  #135 (line in Coconut source)
from prelude.base.classes import pure  #136 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #137 (line in Coconut source)
from prelude.base.types import Just  #138 (line in Coconut source)
from prelude.base.types import Left  #138 (line in Coconut source)
from prelude.base.types import Maybe  #138 (line in Coconut source)
from prelude.base.types import Nothing  #138 (line in Coconut source)
from prelude.base.types import nothing  #138 (line in Coconut source)

_NONE: T.Any = []  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


#: newtype CompatDataDir = CompatDataDir { getCompatDataDir :: SymbolicPath Pkg (Dir DataDir) }
CompatDataDir: Codec[str] = Codec(  #144 (line in Coconut source)
    parsecToken.__bind__(  #145 (line in Coconut source)
        lambda token: pure(token)  #146 (line in Coconut source)
        if token  #147 (line in Coconut source)
        else parsecWarning(PWTEmptyFilePath(), "empty FilePath").__fmap__(const(token))),  #148 (line in Coconut source)
    lambda _version, path: showToken(path))  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)

_paths: Codec[_coconut.typing.Sequence[str]] = alaList(FSep, FilePathNT)  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)

#: newtype CompatLicenseFile = CompatLicenseFile { getCompatLicenseFile :: [RelativePath Pkg File] }
CompatLicenseFile: Codec[_coconut.typing.Sequence[str]] = _paths._replace(  #156 (line in Coconut source)
    parser=(_coconut_op_U3c_U7c_U3e)(attempt(  #157 (line in Coconut source)
        parsecToken.__bind__(  #158 (line in Coconut source)
            lambda token: unexpected("non-empty-token") if token else pure(_NONE))),  #159 (line in Coconut source)
    _paths.parser))  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)

#: formatDependencyList :: [Dependency] -> List CommaVCat (Identity Dependency) Dependency
formatDependencyList = alaList(CommaVCat, Dependency)  #166 (line in Coconut source)

#: formatMixinList :: [Mixin] -> List CommaVCat (Identity Mixin) Mixin
formatMixinList = alaList(CommaVCat, Mixin)  #169 (line in Coconut source)

#: formatExtraSourceFiles :: [RelativePath Pkg File] -> List VCat (RelativePathNT Pkg File) (RelativePath Pkg File)
formatExtraSourceFiles = alaList(VCat, RelativePathNT)  #172 (line in Coconut source)

#: formatExposedModules :: [ModuleName] -> List VCat (MQuoted ModuleName) ModuleName
formatExposedModules = alaList(VCat, MQuoted(ModuleName))  #175 (line in Coconut source)

#: formatHsSourceDirs :: [SymbolicPath Pkg (Dir Source)] -> List FSep (SymbolicPathNT Pkg (Dir Source)) (SymbolicPath Pkg (Dir Source))
formatHsSourceDirs = alaList(FSep, SymbolicPathNT)  #178 (line in Coconut source)

#: formatOtherExtensions :: [Extension] -> List FSep (MQuoted Extension) Extension
formatOtherExtensions = alaList(FSep, MQuoted(Extension))  #181 (line in Coconut source)

#: formatOtherModules :: [ModuleName] -> List VCat (MQuoted ModuleName) ModuleName
formatOtherModules = formatExposedModules  #184 (line in Coconut source)

_modules = formatExposedModules  #186 (line in Coconut source)
_extensions = formatOtherExtensions  #187 (line in Coconut source)
_options = alaList(NoCommaFSep, Token_)  #188 (line in Coconut source)
_directories = alaList(FSep, SymbolicPathNT)  #189 (line in Coconut source)
_sources = alaList(VCat, SymbolicPathNT)  #190 (line in Coconut source)
_words = alaList(VCat, Token)  #191 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _since(version: CabalSpecVersion, name: str, codec: Codec[T.Any]) -> T.Any:  #194 (line in Coconut source)
    return _coconut_tail_call_of(availableSince)(version, _NONE, monoidalField(name, codec))  #195 (line in Coconut source)


# Package descriptions:

#: packageDescriptionFieldGrammar :: FieldGrammar c g => g PackageDescription PackageDescription
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_since)  #194 (line in Coconut source)


packageDescriptionFieldGrammar: FieldGrammar[PackageDescription] = record(  #201 (line in Coconut source)
    PackageDescription,  #202 (line in Coconut source)
    specVersion=optionalFieldDef("cabal-version", SpecVersion, CabalSpecV1_0()),  #203 (line in Coconut source)
    package=record(  #204 (line in Coconut source)
        PackageIdentifier,  #205 (line in Coconut source)
        pkgName=uniqueField("name", PackageName),  #206 (line in Coconut source)
        pkgVersion=uniqueField("version", Version)),  #207 (line in Coconut source)
    licenseRaw=optionalFieldDef("license", SpecLicense, Left(NONE())),  #209 (line in Coconut source)
    licenseFiles=alsoFrom(  #210 (line in Coconut source)
        monoidalField("license-file", CompatLicenseFile),  #211 (line in Coconut source)
        monoidalField("license-files", alaList(FSep, RelativePathNT))),  #212 (line in Coconut source)
    copyright=freeTextFieldDefST("copyright"),  #214 (line in Coconut source)
    maintainer=freeTextFieldDefST("maintainer"),  #215 (line in Coconut source)
    author=freeTextFieldDefST("author"),  #216 (line in Coconut source)
    stability=freeTextFieldDefST("stability"),  #217 (line in Coconut source)
    testedWith=monoidalField("tested-with", alaList(FSep, TestedWith)),  #218 (line in Coconut source)
    homepage=freeTextFieldDefST("homepage"),  #219 (line in Coconut source)
    pkgUrl=freeTextFieldDefST("package-url"),  #220 (line in Coconut source)
    bugReports=freeTextFieldDefST("bug-reports"),  #221 (line in Coconut source)
    synopsis=freeTextFieldDefST("synopsis"),  #222 (line in Coconut source)
    description=freeTextFieldDefST("description"),  #223 (line in Coconut source)
    category=freeTextFieldDefST("category"),  #224 (line in Coconut source)
    customFieldsPD=prefixedFields("x-"),  #225 (line in Coconut source)
    buildTypeRaw=optionalField("build-type", BuildType),  #226 (line in Coconut source)
    dataFiles=monoidalField("data-files", alaList(VCat, RelativePathNT)),  #227 (line in Coconut source)
    # an empty directory is the package's own
    dataDir=optionalFieldDef("data-dir", CompatDataDir, sameDirectory).__fmap__(  #229 (line in Coconut source)
        lambda path: path or sameDirectory),  #230 (line in Coconut source)
    extraSrcFiles=monoidalField("extra-source-files", formatExtraSourceFiles),  #232 (line in Coconut source)
    extraTmpFiles=monoidalField("extra-tmp-files", alaList(VCat, RelativePathNT)),  #233 (line in Coconut source)
    extraDocFiles=monoidalField("extra-doc-files", formatExtraSourceFiles),  #234 (line in Coconut source)
    extraFiles=_since(CabalSpecV3_14(), "extra-files", formatExtraSourceFiles))  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

_PLEASE_EXTENSIONS = "Please use 'default-extensions' or 'other-extensions' fields."  #238 (line in Coconut source)

#: buildInfoFieldGrammar :: FieldGrammar c g => g BuildInfo BuildInfo
buildInfoFieldGrammar: FieldGrammar[BuildInfo] = record(  #241 (line in Coconut source)
    BuildInfo,  #242 (line in Coconut source)
    buildable=booleanFieldDef("buildable", True),  #243 (line in Coconut source)
    buildTools=removedIn(  #244 (line in Coconut source)
        CabalSpecV3_0(),  #245 (line in Coconut source)
        "Please use 'build-tool-depends' field.",  #246 (line in Coconut source)
        deprecatedSince(  #247 (line in Coconut source)
            CabalSpecV2_0(),  #248 (line in Coconut source)
            "Please use 'build-tool-depends' field",  #249 (line in Coconut source)
            monoidalField("build-tools", alaList(CommaFSep, LegacyExeDependency)))),  #250 (line in Coconut source)
    buildToolDepends=monoidalField(  #253 (line in Coconut source)
        "build-tool-depends", alaList(CommaFSep, ExeDependency)),  #254 (line in Coconut source)
    cppOptions=monoidalField("cpp-options", _options),  #256 (line in Coconut source)
    asmOptions=_since(CabalSpecV3_0(), "asm-options", _options),  #257 (line in Coconut source)
    cmmOptions=_since(CabalSpecV3_0(), "cmm-options", _options),  #258 (line in Coconut source)
    ccOptions=monoidalField("cc-options", _options),  #259 (line in Coconut source)
    cxxOptions=_since(CabalSpecV2_2(), "cxx-options", _options),  #260 (line in Coconut source)
    jsppOptions=_since(CabalSpecV3_16(), "jspp-options", _options),  #261 (line in Coconut source)
    ldOptions=monoidalField("ld-options", _options),  #262 (line in Coconut source)
    hsc2hsOptions=_since(CabalSpecV3_6(), "hsc2hs-options", _options),  #263 (line in Coconut source)
    pkgconfigDepends=monoidalField(  #264 (line in Coconut source)
        "pkgconfig-depends", alaList(CommaFSep, PkgconfigDependency)),  #265 (line in Coconut source)
    frameworks=monoidalField("frameworks", alaList(FSep, RelativePathNT)),  #267 (line in Coconut source)
    extraFrameworkDirs=monoidalField("extra-framework-dirs", _directories),  #268 (line in Coconut source)
    asmSources=_since(CabalSpecV3_0(), "asm-sources", _sources),  #269 (line in Coconut source)
    cmmSources=_since(CabalSpecV3_0(), "cmm-sources", _sources),  #270 (line in Coconut source)
    cSources=monoidalField("c-sources", _sources),  #271 (line in Coconut source)
    cxxSources=_since(CabalSpecV2_2(), "cxx-sources", _sources),  #272 (line in Coconut source)
    jsSources=monoidalField("js-sources", _sources),  #273 (line in Coconut source)
    hsSourceDirs=alsoFrom(  #274 (line in Coconut source)
        monoidalField("hs-source-dirs", formatHsSourceDirs),  #275 (line in Coconut source)
        removedIn(  #276 (line in Coconut source)
            CabalSpecV3_0(),  #277 (line in Coconut source)
            "Please use 'hs-source-dirs' field.",  #278 (line in Coconut source)
            deprecatedSince(  #279 (line in Coconut source)
                CabalSpecV1_2(),  #280 (line in Coconut source)
                "Please use 'hs-source-dirs'",  #281 (line in Coconut source)
                monoidalField("hs-source-dir", _directories)))),  #282 (line in Coconut source)
    otherModules=monoidalField("other-modules", formatOtherModules),  #286 (line in Coconut source)
    virtualModules=_since(CabalSpecV2_2(), "virtual-modules", _modules),  #287 (line in Coconut source)
    autogenModules=_since(CabalSpecV2_0(), "autogen-modules", _modules),  #288 (line in Coconut source)
    defaultLanguage=availableSince(  #289 (line in Coconut source)
        CabalSpecV1_10(), nothing, optionalField("default-language", MQuoted(Language))),  #290 (line in Coconut source)
    otherLanguages=_since(  #292 (line in Coconut source)
        CabalSpecV1_10(), "other-languages", alaList(FSep, MQuoted(Language))),  #293 (line in Coconut source)
    defaultExtensions=_since(CabalSpecV1_10(), "default-extensions", _extensions),  #295 (line in Coconut source)
    otherExtensions=availableSinceWarn(  #296 (line in Coconut source)
        CabalSpecV1_10(), monoidalField("other-extensions", formatOtherExtensions)),  #297 (line in Coconut source)
    oldExtensions=removedIn(  #299 (line in Coconut source)
        CabalSpecV3_0(),  #300 (line in Coconut source)
        _PLEASE_EXTENSIONS,  #301 (line in Coconut source)
        deprecatedSince(  #302 (line in Coconut source)
            CabalSpecV1_12(),  #303 (line in Coconut source)
            _PLEASE_EXTENSIONS,  #304 (line in Coconut source)
            monoidalField("extensions", _extensions))),  #305 (line in Coconut source)
    extraLibs=monoidalField("extra-libraries", _words),  #308 (line in Coconut source)
    extraLibsStatic=_since(CabalSpecV3_8(), "extra-libraries-static", _words),  #309 (line in Coconut source)
    extraGHCiLibs=monoidalField("extra-ghci-libraries", _words),  #310 (line in Coconut source)
    extraBundledLibs=monoidalField("extra-bundled-libraries", _words),  #311 (line in Coconut source)
    extraLibFlavours=monoidalField("extra-library-flavours", _words),  #312 (line in Coconut source)
    extraDynLibFlavours=_since(  #313 (line in Coconut source)
        CabalSpecV3_0(), "extra-dynamic-library-flavours", _words),  #314 (line in Coconut source)
    extraLibDirs=monoidalField("extra-lib-dirs", _directories),  #316 (line in Coconut source)
    extraLibDirsStatic=_since(CabalSpecV3_8(), "extra-lib-dirs-static", _directories),  #317 (line in Coconut source)
    includeDirs=monoidalField("include-dirs", _directories),  #318 (line in Coconut source)
    includes=monoidalField("includes", _directories),  #319 (line in Coconut source)
    autogenIncludes=_since(CabalSpecV3_0(), "autogen-includes", _directories),  #320 (line in Coconut source)
    installIncludes=monoidalField("install-includes", _directories),  #321 (line in Coconut source)
    options=record(  #322 (line in Coconut source)
        PerCompilerFlavor,  #323 (line in Coconut source)
        knownField("jhc-options"),  #324 (line in Coconut source)
        knownField("hugs-options"),  #325 (line in Coconut source)
        knownField("nhc98-options"),  #326 (line in Coconut source)
        knownField("mhs-options"),  #327 (line in Coconut source)
        ghc=monoidalField("ghc-options", _options),  #328 (line in Coconut source)
        ghcjs=monoidalField("ghcjs-options", _options)),  #329 (line in Coconut source)
    profOptions=record(  #331 (line in Coconut source)
        PerCompilerFlavor,  #332 (line in Coconut source)
        ghc=monoidalField("ghc-prof-options", _options),  #333 (line in Coconut source)
        ghcjs=monoidalField("ghcjs-prof-options", _options)),  #334 (line in Coconut source)
    sharedOptions=record(  #336 (line in Coconut source)
        PerCompilerFlavor,  #337 (line in Coconut source)
        ghc=monoidalField("ghc-shared-options", _options),  #338 (line in Coconut source)
        ghcjs=monoidalField("ghcjs-shared-options", _options)),  #339 (line in Coconut source)
    profSharedOptions=record(  #341 (line in Coconut source)
        PerCompilerFlavor,  #342 (line in Coconut source)
        ghc=_since(CabalSpecV3_14(), "ghc-prof-shared-options", _options),  #343 (line in Coconut source)
        ghcjs=_since(CabalSpecV3_14(), "ghcjs-prof-shared-options", _options)),  #344 (line in Coconut source)
    customFieldsBI=prefixedFields("x-"),  #346 (line in Coconut source)
    targetBuildDepends=monoidalField("build-depends", formatDependencyList),  #347 (line in Coconut source)
    mixins=_since(CabalSpecV2_0(), "mixins", formatMixinList))  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def libraryFieldGrammar(name: LibraryName) -> FieldGrammar[Library]:  #352 (line in Coconut source)
    """
    libraryFieldGrammar :: FieldGrammar c g => LibraryName -> g Library Library
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(record)(_coconut_partial(  #356 (line in Coconut source)
        Library, name),  #357 (line in Coconut source)
        exposedModules=monoidalField("exposed-modules", formatExposedModules),  #358 (line in Coconut source)
        reexportedModules=monoidalField(  #359 (line in Coconut source)
            "reexported-modules", alaList(CommaVCat, ModuleReexport)),  #360 (line in Coconut source)
        signatures=_since(CabalSpecV2_0(), "signatures", _modules),  #362 (line in Coconut source)
        libExposed=booleanFieldDef("exposed", True),  #363 (line in Coconut source)
        libVisibility=constant(LibraryVisibilityPublic())  #364 (line in Coconut source)
        if name == LMainLibName()  #365 (line in Coconut source)
        else availableSince(  #366 (line in Coconut source)
            CabalSpecV3_0(),  #367 (line in Coconut source)
            LibraryVisibilityPrivate(),  #368 (line in Coconut source)
            optionalFieldDef(  #369 (line in Coconut source)
                "visibility", LibraryVisibility, LibraryVisibilityPrivate())),  #370 (line in Coconut source)
        libBuildInfo=buildInfoFieldGrammar)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(libraryFieldGrammar)  #352 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def foreignLibFieldGrammar(name: UnqualComponentName) -> FieldGrammar[ForeignLib]:  #377 (line in Coconut source)
    """
    foreignLibFieldGrammar :: FieldGrammar c g => UnqualComponentName -> g ForeignLib ForeignLib
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(record)(_coconut_partial(  #381 (line in Coconut source)
        ForeignLib, name),  #382 (line in Coconut source)
        foreignLibType=optionalFieldDef("type", ForeignLibType, ForeignLibTypeUnknown()),  #383 (line in Coconut source)
        foreignLibOptions=monoidalField("options", alaList(FSep, ForeignLibOption)),  #384 (line in Coconut source)
        foreignLibBuildInfo=buildInfoFieldGrammar,  #385 (line in Coconut source)
        foreignLibVersionInfo=optionalField("lib-version-info", LibVersionInfo),  #386 (line in Coconut source)
        foreignLibVersionLinux=optionalField("lib-version-linux", Version),  #387 (line in Coconut source)
        foreignLibModDefFile=monoidalField(  #388 (line in Coconut source)
            "mod-def-file", alaList(FSep, RelativePathNT)))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foreignLibFieldGrammar)  #377 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def executableFieldGrammar(name: UnqualComponentName) -> FieldGrammar[Executable]:  #394 (line in Coconut source)
    """
    executableFieldGrammar :: FieldGrammar c g => UnqualComponentName -> g Executable Executable
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(record)(_coconut_partial(  #398 (line in Coconut source)
        Executable, name),  #399 (line in Coconut source)
        modulePath=optionalFieldDef("main-is", RelativePathNT, ""),  #400 (line in Coconut source)
        exeScope=availableSince(  #401 (line in Coconut source)
            CabalSpecV2_0(),  #402 (line in Coconut source)
            ExecutablePublic(),  #403 (line in Coconut source)
            optionalFieldDef("scope", ExecutableScope, ExecutablePublic())),  #404 (line in Coconut source)
        buildInfo=buildInfoFieldGrammar)  #406 (line in Coconut source)


# Test suites and benchmarks, whose fields depend on their types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executableFieldGrammar)  #394 (line in Coconut source)


class TestSuiteStanza(_coconut.NamedTuple("TestSuiteStanza", [("testStanzaTestType", 'Maybe[TestType]'), ("testStanzaMainIs", 'Maybe[str]'), ("testStanzaTestModule", 'Maybe[ModuleName]'), ("testStanzaBuildInfo", 'BuildInfo'), ("testStanzaCodeGenerators", '_coconut.typing.Sequence[str]')])):  #413 (line in Coconut source)
    """
    data TestSuiteStanza = TestSuiteStanza
        { _testStanzaTestType :: Maybe TestType
        , _testStanzaMainIs :: Maybe (RelativePath Source File)
        , _testStanzaTestModule :: Maybe ModuleName
        , _testStanzaBuildInfo :: BuildInfo
        , _testStanzaCodeGenerators :: [String] }
    -- the fields of a test suite, as they're in the file
    """  #428 (line in Coconut source)

    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ('testStanzaTestType', 'testStanzaMainIs', 'testStanzaTestModule', 'testStanzaBuildInfo', 'testStanzaCodeGenerators')  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        testStanzaTestType: Maybe[TestType]  #413 (line in Coconut source)
        testStanzaMainIs: Maybe[str]  #413 (line in Coconut source)
        testStanzaTestModule: Maybe[ModuleName]  #413 (line in Coconut source)
        testStanzaBuildInfo: BuildInfo  #413 (line in Coconut source)
        testStanzaCodeGenerators: _coconut.typing.Sequence[str]  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (testStanzaTestType, testStanzaMainIs, testStanzaTestModule, testStanzaBuildInfo, testStanzaCodeGenerators,) = _coconut.data_field_getters(5)  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)
    def __new__(cls,  #413 (line in Coconut source)
        testStanzaTestType: Maybe[TestType]=nothing,  #414 (line in Coconut source)
        testStanzaMainIs: Maybe[str]=nothing,  #415 (line in Coconut source)
        testStanzaTestModule: Maybe[ModuleName]=nothing,  #416 (line in Coconut source)
        testStanzaBuildInfo: BuildInfo=BuildInfo(),  #417 (line in Coconut source)
        testStanzaCodeGenerators: _coconut.typing.Sequence[str]=_NONE):  #418 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (testStanzaTestType, testStanzaMainIs, testStanzaTestModule, testStanzaBuildInfo, testStanzaCodeGenerators))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #413 (line in Coconut source)
        _field_defaults = {"testStanzaTestType": __new__.__defaults__[0], "testStanzaMainIs": __new__.__defaults__[1], "testStanzaTestModule": __new__.__defaults__[2], "testStanzaBuildInfo": __new__.__defaults__[3], "testStanzaCodeGenerators": __new__.__defaults__[4]}  #413 (line in Coconut source)
    __infoField__ = "testStanzaBuildInfo"  #430 (line in Coconut source)


    #: testSuiteFieldGrammar :: FieldGrammar c g => g TestSuiteStanza TestSuiteStanza
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('testStanzaTestType', 'testStanzaMainIs', 'testStanzaTestModule', 'testStanzaBuildInfo', 'testStanzaCodeGenerators'))  #430 (line in Coconut source)

testSuiteFieldGrammar: FieldGrammar[TestSuiteStanza] = record(  #434 (line in Coconut source)
    TestSuiteStanza,  #435 (line in Coconut source)
    testStanzaTestType=optionalField("type", TestType),  #436 (line in Coconut source)
    testStanzaMainIs=optionalField("main-is", RelativePathNT),  #437 (line in Coconut source)
    testStanzaTestModule=optionalField("test-module", ModuleName),  #438 (line in Coconut source)
    testStanzaBuildInfo=buildInfoFieldGrammar,  #439 (line in Coconut source)
    testStanzaCodeGenerators=_since(  #440 (line in Coconut source)
        CabalSpecV3_8(), "code-generators", alaList(CommaFSep, Token)))  #441 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def _extra(  #446 (line in Coconut source)
    pos: Position,  #447 (line in Coconut source)
    kind: PWarnType,  #448 (line in Coconut source)
    there: Maybe[T.Any],  #449 (line in Coconut source)
    message: str,  #450 (line in Coconut source)
    result: T.Any  #451 (line in Coconut source)
    ) -> ParseResult[T.Any]:  #452 (line in Coconut source)
    """
    A result, with a warning if a field that isn't used is there.
    """  #455 (line in Coconut source)
    if there:  #458 (line in Coconut source)
        return _coconut_tail_call_of(parseWarning(pos, kind, message).__fmap__)(const(result))  #457 (line in Coconut source)
    return _coconut_tail_call_of(ParseResult)(Just(result))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extra)  #446 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def validateTestSuite(  #463 (line in Coconut source)
    version: CabalSpecVersion,  #464 (line in Coconut source)
    pos: Position,  #465 (line in Coconut source)
    stanza: TestSuiteStanza  #466 (line in Coconut source)
    ) -> ParseResult[TestSuite]:  #467 (line in Coconut source)
    """
    validateTestSuite :: CabalSpecVersion -> Position -> TestSuiteStanza -> ParseResult src TestSuite
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_test_suite)(  #471 (line in Coconut source)
        pos,  #472 (line in Coconut source)
        stanza,  #473 (line in Coconut source)
        emptyTestSuite._replace(  #474 (line in Coconut source)
            testBuildInfo=stanza.testStanzaBuildInfo,  #475 (line in Coconut source)
            testCodeGenerators=stanza.testStanzaCodeGenerators),  #476 (line in Coconut source)
        stanza.testStanzaTestType  #478 (line in Coconut source)
        or (  #479 (line in Coconut source)
            stanza.testStanzaMainIs.__fmap__(const(testTypeExe))  #480 (line in Coconut source)
            if version >= CabalSpecV3_8()  #481 (line in Coconut source)
            else nothing)  #482 (line in Coconut source)
        or stanza.testStanzaTestModule.__fmap__(const(testTypeLib)))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateTestSuite)  #463 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _missing(pos: Position, name: str, kind: T.Any, of: str, empty: T.Any) -> T.Any:  #488 (line in Coconut source)
    return _coconut_tail_call_of(parseFailure(  #489 (line in Coconut source)
        pos, f"The '{name}' field is required for the {prettyShow(kind)} {of} type."  #490 (line in Coconut source)
        ).__fmap__)(const(empty))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #488 (line in Coconut source)


def _unused(name: str, kind: T.Any, of: str) -> str:  #494 (line in Coconut source)
    return f"The '{name}' field is not used for the '{prettyShow(kind)}' {of} type."  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unused)  #494 (line in Coconut source)


if TYPE_CHECKING:  #498 (line in Coconut source)
    @_coconut_tco  #498 (line in Coconut source)
    def _test_suite(pos: Position, stanza: TestSuiteStanza, suite: TestSuite, kind: Maybe[TestType]) -> ParseResult[TestSuite]:  #498 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #498 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(kind, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #498 (line in Coconut source)
                pass  #498 (line in Coconut source)
            else:  #498 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #498 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #505 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TestTypeExe, 'TestTypeExe', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TestTypeExe, 'TestTypeExe', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, TestTypeLib, 'TestTypeLib', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #544 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #505 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #505 (line in Coconut source)
            return ParseResult(Just(suite))  #505 (line in Coconut source)
        if _coconut.isinstance(kind, Just):  #506 (line in Coconut source)
            _coconut_case_kind_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(kind))[0]  #506 (line in Coconut source)
            if _coconut_case_kind_0 not in knownTestTypes:  #506 (line in Coconut source)
                return (ParseResult(Just(suite._replace(testInterface=TestSuiteUnsupported(_coconut_case_kind_0)))))  #507 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #509 (line in Coconut source)
        if _coconut.isinstance(stanza, TestSuiteStanza) and _coconut.is_instance(stanza.testStanzaMainIs, _coconut_case_instance_1) and _coconut.isinstance(kind, Just) and _coconut.bool():  #511 (line in Coconut source)
            _coconut_case_kind_1 = _coconut_sentinel  #509 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(kind))[0]  #513 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, TestTypeExe)  #513 (line in Coconut source)
            return (_missing(pos, "main-is", _coconut_case_kind_1, "test suite", emptyTestSuite))  #515 (line in Coconut source)
        if _coconut.isinstance(stanza, TestSuiteStanza) and _coconut.isinstance(stanza.testStanzaMainIs, Just) and _coconut.isinstance(kind, Just) and _coconut.bool():  #519 (line in Coconut source)
            _coconut_case_kind_2 = _coconut_case_version_0 = _coconut_sentinel  #517 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(kind))[0]  #521 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, TestTypeExe)  #521 (line in Coconut source)
            _coconut_case_file_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(stanza.testStanzaMainIs))[0]  #522 (line in Coconut source)
            _coconut_case_module_0 = stanza.testStanzaTestModule  #522 (line in Coconut source)
            return _extra(  #522 (line in Coconut source)
                pos,  #523 (line in Coconut source)
                PWTExtraBenchmarkModule(),  #524 (line in Coconut source)
                _coconut_case_module_0,  #525 (line in Coconut source)
                _unused("test-module", _coconut_case_kind_2, "test suite"),  #526 (line in Coconut source)
                suite._replace(testInterface=TestSuiteExeV10(_coconut_case_version_0, _coconut_case_file_0)))  #527 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #529 (line in Coconut source)
        if _coconut.isinstance(stanza, TestSuiteStanza) and _coconut.is_instance(stanza.testStanzaTestModule, _coconut_case_instance_2) and _coconut.isinstance(kind, Just) and _coconut.bool():  #529 (line in Coconut source)
            _coconut_case_kind_3 = _coconut_sentinel  #529 (line in Coconut source)
            return (_missing(pos, "test-module", _coconut_case_kind_3, "test suite", emptyTestSuite))  #530 (line in Coconut source)
        if _coconut.isinstance(stanza, TestSuiteStanza) and _coconut.isinstance(stanza.testStanzaTestModule, Just) and _coconut.isinstance(kind, Just) and _coconut.bool():  #534 (line in Coconut source)
            _coconut_case_file_1 = _coconut_case_kind_4 = _coconut_case_version_1 = _coconut_sentinel  #532 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(kind))[0]  #536 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, TestTypeLib)  #536 (line in Coconut source)
            _coconut_case_module_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(stanza.testStanzaTestModule))[0]  #537 (line in Coconut source)
            return _extra(  #537 (line in Coconut source)
                pos,  #538 (line in Coconut source)
                PWTExtraMainIs(),  #539 (line in Coconut source)
                _coconut_case_file_1,  #540 (line in Coconut source)
                _unused("main-is", _coconut_case_kind_4, "test suite"),  #541 (line in Coconut source)
                suite._replace(testInterface=TestSuiteLibV09(_coconut_case_version_1, _coconut_case_module_1)))  #542 (line in Coconut source)
        if _coconut.isinstance(kind, Just):  #544 (line in Coconut source)
            return ParseResult(Just(suite))  #544 (line in Coconut source)


        raise _coconut.NotImplementedError  #498 (line in Coconut source)
else:  #498 (line in Coconut source)
    @_coconut_tco  #498 (line in Coconut source)
    @_coconut_match_params('4 pos, stanza, suite, kind', {"pos": 'Position', "stanza": 'TestSuiteStanza', "suite": 'TestSuite', "kind": 'Maybe[TestType]', "return": 'ParseResult[TestSuite]'})  #498 (line in Coconut source)
    def _test_suite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #498 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #498 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #498 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #498 (line in Coconut source)
        if not TYPE_CHECKING:  #498 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #498 (line in Coconut source)
        if not _coconut_match_check_0:  #505 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("suite" not in _coconut_match_kwargs):  #505 (line in Coconut source)
                _coconut_match_set_name_suite = _coconut_match_args[2]  #505 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #505 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #505 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #505 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_0 = True  #505 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #505 (line in Coconut source)
                        _coconut_match_check_0 = None  #505 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #505 (line in Coconut source)
            if _coconut_match_check_0:  #505 (line in Coconut source)
                suite = _coconut_match_set_name_suite  #505 (line in Coconut source)

                return _coconut_tail_call_of(ParseResult)(Just(suite))  #505 (line in Coconut source)

        if not _coconut_match_check_0:  #506 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("suite" not in _coconut_match_kwargs):  #506 (line in Coconut source)
                _coconut_match_set_name_suite = _coconut_match_args[2]  #506 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #506 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_0[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_0 = True  #506 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #506 (line in Coconut source)
                        _coconut_match_check_0 = None  #506 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #506 (line in Coconut source)
            if _coconut_match_check_0:  #506 (line in Coconut source)
                suite = _coconut_match_set_name_suite  #506 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #506 (line in Coconut source)
                if kind not in knownTestTypes:  #506 (line in Coconut source)

                    return _coconut_tail_call_of(ParseResult)(Just(suite._replace(testInterface=TestSuiteUnsupported(kind))))  #507 (line in Coconut source)
                else:  #506 (line in Coconut source)
                    _coconut_match_check_0 = False  #506 (line in Coconut source)

        if not _coconut_match_check_0:  #509 (line in Coconut source)
            if not TYPE_CHECKING:  #509 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1],  #509 (line in Coconut source)
                    TestSuiteStanza)) if _coconut_match_args_len == 4 else False  #511 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[3],  #509 (line in Coconut source)
                    Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_case_fact_0 else False  #513 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #509 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("pos" not in _coconut_match_kwargs):  #509 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[0]  #509 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #509 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3]  #509 (line in Coconut source)
                    if ((not TYPE_CHECKING or  #509 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_5,  #510 (line in Coconut source)
                        TestSuiteStanza))) and ((not TYPE_CHECKING or  #511 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_6,  #512 (line in Coconut source)
                        Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #513 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is TestSuiteStanza and _coconut.len(_coconut_match_temp_5) == 5 else _coconut_match_data_fields(_coconut_match_temp_5, TestSuiteStanza, 'TestSuiteStanza', 5)  #509 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #509 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #509 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_7[1]  #509 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_8[0]  #509 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_8[0]  #509 (line in Coconut source)
                            if (  #509 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and (  #511 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_10, TestTypeExe if TYPE_CHECKING or _coconut_type(TestTypeExe) is _coconut_type else _coconut_checkable(TestTypeExe))):  #513 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_10, TestTypeExe, 'TestTypeExe', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                                if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_1 is not None):  #509 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                                        _coconut_match_check_0 = True  #509 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #509 (line in Coconut source)
                                    _coconut_match_check_0 = None  #509 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #509 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #509 (line in Coconut source)
                            _coconut_match_check_0 = None  #509 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #509 (line in Coconut source)
                if _coconut_match_check_0:  #509 (line in Coconut source)
                    pos = _coconut_match_set_name_pos  #509 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #509 (line in Coconut source)

                    return _coconut_tail_call_of(_missing)(pos, "main-is", kind, "test suite", emptyTestSuite)  #515 (line in Coconut source)

        if not _coconut_match_check_0:  #517 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #517 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("pos" not in _coconut_match_kwargs) and ("suite" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[0]  #517 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #517 (line in Coconut source)
                    _coconut_match_set_name_suite = _coconut_match_args[2]  #517 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3]  #517 (line in Coconut source)
                    if ((not TYPE_CHECKING or  #517 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_12,  #518 (line in Coconut source)
                        TestSuiteStanza))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #519 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TestSuiteStanza and _coconut.len(_coconut_match_temp_12) == 5 else _coconut_match_data_fields(_coconut_match_temp_12, TestSuiteStanza, 'TestSuiteStanza', 5)  #517 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #517 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #517 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[1]  #517 (line in Coconut source)
                            _coconut_match_set_name_module = _coconut_match_temp_14[2]  #517 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_15[0]  #517 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15[0]  #517 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_16, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_17 or  #517 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_17, TestTypeExe if TYPE_CHECKING or _coconut_type(TestTypeExe) is _coconut_type else _coconut_checkable(TestTypeExe)))):  #521 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, TestTypeExe, 'TestTypeExe', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #517 (line in Coconut source)
                                if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #517 (line in Coconut source)
                                    _coconut_match_set_name_file = _coconut_match_temp_18[0]  #517 (line in Coconut source)
                                    _coconut_match_set_name_version = _coconut_match_temp_19[0]  #517 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #517 (line in Coconut source)
                                        _coconut_match_check_0 = True  #517 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #517 (line in Coconut source)
                                    _coconut_match_check_0 = None  #517 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_16, Just, 'Just', 1, ())  #517 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #517 (line in Coconut source)
                            _coconut_match_check_0 = None  #517 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #517 (line in Coconut source)
                if _coconut_match_check_0:  #517 (line in Coconut source)
                    pos = _coconut_match_set_name_pos  #517 (line in Coconut source)
                    file = _coconut_match_set_name_file  #517 (line in Coconut source)
                    module = _coconut_match_set_name_module  #517 (line in Coconut source)
                    suite = _coconut_match_set_name_suite  #517 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #517 (line in Coconut source)
                    version = _coconut_match_set_name_version  #517 (line in Coconut source)

                    return _coconut_tail_call_of(_extra)(  #522 (line in Coconut source)
                        pos,  #523 (line in Coconut source)
                        PWTExtraBenchmarkModule(),  #524 (line in Coconut source)
                        module,  #525 (line in Coconut source)
                        _unused("test-module", kind, "test suite"),  #526 (line in Coconut source)
                        suite._replace(testInterface=TestSuiteExeV10(version, file)))  #527 (line in Coconut source)

        if not _coconut_match_check_0:  #529 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #529 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("pos" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[0]  #529 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #529 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[3]  #529 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, TestSuiteStanza))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #529 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TestSuiteStanza and _coconut.len(_coconut_match_temp_20) == 5 else _coconut_match_data_fields(_coconut_match_temp_20, TestSuiteStanza, 'TestSuiteStanza', 5)  #529 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #529 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #529 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_22[2]  #529 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_23[0]  #529 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #529 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #529 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #529 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #529 (line in Coconut source)
                                        _coconut_match_check_0 = True  #529 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #529 (line in Coconut source)
                                    _coconut_match_check_0 = None  #529 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_24, Nothing, 'Nothing', 0, ())  #529 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #529 (line in Coconut source)
                            _coconut_match_check_0 = None  #529 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, Just, 'Just', 1, ())  #529 (line in Coconut source)
                if _coconut_match_check_0:  #529 (line in Coconut source)
                    pos = _coconut_match_set_name_pos  #529 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #529 (line in Coconut source)

                    return _coconut_tail_call_of(_missing)(pos, "test-module", kind, "test suite", emptyTestSuite)  #530 (line in Coconut source)

        if not _coconut_match_check_0:  #532 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #532 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("pos" not in _coconut_match_kwargs) and ("suite" not in _coconut_match_kwargs):  #532 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[0]  #532 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #532 (line in Coconut source)
                    _coconut_match_set_name_suite = _coconut_match_args[2]  #532 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3]  #532 (line in Coconut source)
                    if ((not TYPE_CHECKING or  #532 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_26,  #533 (line in Coconut source)
                        TestSuiteStanza))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #534 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is TestSuiteStanza and _coconut.len(_coconut_match_temp_26) == 5 else _coconut_match_data_fields(_coconut_match_temp_26, TestSuiteStanza, 'TestSuiteStanza', 5)  #532 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #532 (line in Coconut source)
                        if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_29 is not None):  #532 (line in Coconut source)
                            _coconut_match_set_name_file = _coconut_match_temp_28[1]  #532 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_28[2]  #532 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_29[0]  #532 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_29[0]  #532 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_30, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (  #532 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_31, TestTypeLib if TYPE_CHECKING or _coconut_type(TestTypeLib) is _coconut_type else _coconut_checkable(TestTypeLib))):  #536 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, TestTypeLib, 'TestTypeLib', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                                if (_coconut_match_temp_32 is not None) and (_coconut_match_temp_33 is not None):  #532 (line in Coconut source)
                                    _coconut_match_set_name_module = _coconut_match_temp_32[0]  #532 (line in Coconut source)
                                    _coconut_match_set_name_version = _coconut_match_temp_33[0]  #532 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #532 (line in Coconut source)
                                        _coconut_match_check_0 = True  #532 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #532 (line in Coconut source)
                                    _coconut_match_check_0 = None  #532 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_30, Just, 'Just', 1, ())  #532 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #532 (line in Coconut source)
                            _coconut_match_check_0 = None  #532 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, Just, 'Just', 1, ())  #532 (line in Coconut source)
                if _coconut_match_check_0:  #532 (line in Coconut source)
                    pos = _coconut_match_set_name_pos  #532 (line in Coconut source)
                    file = _coconut_match_set_name_file  #532 (line in Coconut source)
                    module = _coconut_match_set_name_module  #532 (line in Coconut source)
                    suite = _coconut_match_set_name_suite  #532 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #532 (line in Coconut source)
                    version = _coconut_match_set_name_version  #532 (line in Coconut source)

                    return _coconut_tail_call_of(_extra)(  #537 (line in Coconut source)
                        pos,  #538 (line in Coconut source)
                        PWTExtraMainIs(),  #539 (line in Coconut source)
                        file,  #540 (line in Coconut source)
                        _unused("main-is", kind, "test suite"),  #541 (line in Coconut source)
                        suite._replace(testInterface=TestSuiteLibV09(version, module)))  #542 (line in Coconut source)

        if not _coconut_match_check_0:  #544 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("suite" not in _coconut_match_kwargs):  #544 (line in Coconut source)
                _coconut_match_set_name_suite = _coconut_match_args[2]  #544 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3]  #544 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_34 or _coconut.isinstance(_coconut_match_temp_34, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #544 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #544 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #544 (line in Coconut source)
                        if not _coconut_match_kwargs:  #544 (line in Coconut source)
                            _coconut_match_check_0 = True  #544 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #544 (line in Coconut source)
                        _coconut_match_check_0 = None  #544 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, Just, 'Just', 1, ())  #544 (line in Coconut source)
            if _coconut_match_check_0:  #544 (line in Coconut source)
                suite = _coconut_match_set_name_suite  #544 (line in Coconut source)

                return _coconut_tail_call_of(ParseResult)(Just(suite))  #544 (line in Coconut source)



        if not _coconut_match_check_0:  #498 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_suite', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #498 (line in Coconut source)




def unvalidateTestSuite(suite: TestSuite) -> TestSuiteStanza:  #547 (line in Coconut source)
    """
    unvalidateTestSuite :: TestSuite -> TestSuiteStanza
    """  #550 (line in Coconut source)
    return TestSuiteStanza(  #551 (line in Coconut source)
        *_test_fields(suite.testInterface),  #552 (line in Coconut source)
        testStanzaBuildInfo=suite.testBuildInfo,  #553 (line in Coconut source)
        testStanzaCodeGenerators=suite.testCodeGenerators)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unvalidateTestSuite)  #547 (line in Coconut source)


if TYPE_CHECKING:  #558 (line in Coconut source)
    def _test_fields(interface: T.Any) -> (_coconut.typing.Tuple[Maybe[TestType], Maybe[str], Maybe[ModuleName]]):  #558 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, TestSuiteExeV10, 'TestSuiteExeV10', 2)  # type: _coconut_matched_fields  #560 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, TestSuiteLibV09, 'TestSuiteLibV09', 2)  # type: _coconut_matched_fields  #563 (line in Coconut source)
        if _coconut.isinstance(interface, TestSuiteExeV10):  #560 (line in Coconut source)
            _coconut_case_version_2 = _coconut.data_fields_tuple(_coconut.fields_of(TestSuiteExeV10)(interface))[0]  #560 (line in Coconut source)
            file = _coconut.data_fields_tuple(_coconut.fields_of(TestSuiteExeV10)(interface))[1]  #560 (line in Coconut source)
            return ((Just(TestTypeExe(_coconut_case_version_2)), Just(file), nothing))  #561 (line in Coconut source)
        if _coconut.isinstance(interface, TestSuiteLibV09):  #563 (line in Coconut source)
            _coconut_case_version_3 = _coconut.data_fields_tuple(_coconut.fields_of(TestSuiteLibV09)(interface))[0]  #563 (line in Coconut source)
            module = _coconut.data_fields_tuple(_coconut.fields_of(TestSuiteLibV09)(interface))[1]  #563 (line in Coconut source)
            return ((Just(TestTypeLib(_coconut_case_version_3)), nothing, Just(module)))  #564 (line in Coconut source)
        return (nothing, nothing, nothing)  #566 (line in Coconut source)


else:  #558 (line in Coconut source)
    @_coconut_match_params('1 interface', {"interface": 'T.Any', "return": '(_coconut.typing.Tuple[Maybe[TestType], Maybe[str], Maybe[ModuleName]])'})  #558 (line in Coconut source)
    def _test_fields(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #558 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
        if not _coconut_match_check_1:  #560 (line in Coconut source)
            if _coconut_match_args_len == 1:  #560 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #560 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, TestSuiteExeV10 if TYPE_CHECKING or _coconut_type(TestSuiteExeV10) is _coconut_type else _coconut_checkable(TestSuiteExeV10)):  #560 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, TestSuiteExeV10, 'TestSuiteExeV10', 2)  # type: _coconut_matched_fields  #560 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #560 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_37[0]  #560 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_37[1]  #560 (line in Coconut source)
                        if not _coconut_match_kwargs:  #560 (line in Coconut source)
                            _coconut_match_check_1 = True  #560 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #560 (line in Coconut source)
                        _coconut_match_check_1 = None  #560 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_36, TestSuiteExeV10, 'TestSuiteExeV10', 2, ())  #560 (line in Coconut source)
            if _coconut_match_check_1:  #560 (line in Coconut source)
                version = _coconut_match_set_name_version  #560 (line in Coconut source)
                file = _coconut_match_set_name_file  #560 (line in Coconut source)

                return ((Just(TestTypeExe(version)), Just(file), nothing))  #561 (line in Coconut source)

        if not _coconut_match_check_1:  #563 (line in Coconut source)
            if _coconut_match_args_len == 1:  #563 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #563 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, TestSuiteLibV09 if TYPE_CHECKING or _coconut_type(TestSuiteLibV09) is _coconut_type else _coconut_checkable(TestSuiteLibV09)):  #563 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, TestSuiteLibV09, 'TestSuiteLibV09', 2)  # type: _coconut_matched_fields  #563 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #563 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_39[0]  #563 (line in Coconut source)
                        _coconut_match_set_name_module = _coconut_match_temp_39[1]  #563 (line in Coconut source)
                        if not _coconut_match_kwargs:  #563 (line in Coconut source)
                            _coconut_match_check_1 = True  #563 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #563 (line in Coconut source)
                        _coconut_match_check_1 = None  #563 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_38, TestSuiteLibV09, 'TestSuiteLibV09', 2, ())  #563 (line in Coconut source)
            if _coconut_match_check_1:  #563 (line in Coconut source)
                version = _coconut_match_set_name_version  #563 (line in Coconut source)
                module = _coconut_match_set_name_module  #563 (line in Coconut source)

                return ((Just(TestTypeLib(version)), nothing, Just(module)))  #564 (line in Coconut source)

        if not _coconut_match_check_1:  #566 (line in Coconut source)
            if _coconut_match_args_len == 1:  #566 (line in Coconut source)
                if not _coconut_match_kwargs:  #566 (line in Coconut source)
                    _coconut_match_check_1 = True  #566 (line in Coconut source)
            if _coconut_match_check_1:  #566 (line in Coconut source)

                return (nothing, nothing, nothing)  #566 (line in Coconut source)



        if not _coconut_match_check_1:  #558 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_fields', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #558 (line in Coconut source)




class BenchmarkStanza(_coconut.NamedTuple("BenchmarkStanza", [("benchmarkStanzaBenchmarkType", 'Maybe[BenchmarkType]'), ("benchmarkStanzaMainIs", 'Maybe[str]'), ("benchmarkStanzaBenchmarkModule", 'Maybe[ModuleName]'), ("benchmarkStanzaBuildInfo", 'BuildInfo')])):  #569 (line in Coconut source)
    """
    data BenchmarkStanza = BenchmarkStanza
        { _benchmarkStanzaBenchmarkType :: Maybe BenchmarkType
        , _benchmarkStanzaMainIs :: Maybe (RelativePath Source File)
        , _benchmarkStanzaBenchmarkModule :: Maybe ModuleName
        , _benchmarkStanzaBuildInfo :: BuildInfo }
    """  #581 (line in Coconut source)

    __slots__ = ()  #569 (line in Coconut source)
    _coconut_is_data = True  #569 (line in Coconut source)
    __match_args__ = ('benchmarkStanzaBenchmarkType', 'benchmarkStanzaMainIs', 'benchmarkStanzaBenchmarkModule', 'benchmarkStanzaBuildInfo')  #569 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #569 (line in Coconut source)
    def __eq__(self, other):  #569 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #569 (line in Coconut source)
    def __hash__(self):  #569 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #569 (line in Coconut source)
    if not TYPE_CHECKING:  #569 (line in Coconut source)
        benchmarkStanzaBenchmarkType: Maybe[BenchmarkType]  #569 (line in Coconut source)
        benchmarkStanzaMainIs: Maybe[str]  #569 (line in Coconut source)
        benchmarkStanzaBenchmarkModule: Maybe[ModuleName]  #569 (line in Coconut source)
        benchmarkStanzaBuildInfo: BuildInfo  #569 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #569 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #569 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #569 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #569 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #569 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (benchmarkStanzaBenchmarkType, benchmarkStanzaMainIs, benchmarkStanzaBenchmarkModule, benchmarkStanzaBuildInfo,) = _coconut.data_field_getters(4)  #569 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #569 (line in Coconut source)
    def __new__(cls,  #569 (line in Coconut source)
        benchmarkStanzaBenchmarkType: Maybe[BenchmarkType]=nothing,  #570 (line in Coconut source)
        benchmarkStanzaMainIs: Maybe[str]=nothing,  #571 (line in Coconut source)
        benchmarkStanzaBenchmarkModule: Maybe[ModuleName]=nothing,  #572 (line in Coconut source)
        benchmarkStanzaBuildInfo: BuildInfo=BuildInfo()):  #573 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (benchmarkStanzaBenchmarkType, benchmarkStanzaMainIs, benchmarkStanzaBenchmarkModule, benchmarkStanzaBuildInfo))  #569 (line in Coconut source)
    if not TYPE_CHECKING:  #569 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #569 (line in Coconut source)
        _field_defaults = {"benchmarkStanzaBenchmarkType": __new__.__defaults__[0], "benchmarkStanzaMainIs": __new__.__defaults__[1], "benchmarkStanzaBenchmarkModule": __new__.__defaults__[2], "benchmarkStanzaBuildInfo": __new__.__defaults__[3]}  #569 (line in Coconut source)
    __infoField__ = "benchmarkStanzaBuildInfo"  #583 (line in Coconut source)


    #: benchmarkFieldGrammar :: FieldGrammar c g => g BenchmarkStanza BenchmarkStanza
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('benchmarkStanzaBenchmarkType', 'benchmarkStanzaMainIs', 'benchmarkStanzaBenchmarkModule', 'benchmarkStanzaBuildInfo'))  #583 (line in Coconut source)

benchmarkFieldGrammar: FieldGrammar[BenchmarkStanza] = record(  #587 (line in Coconut source)
    BenchmarkStanza,  #588 (line in Coconut source)
    benchmarkStanzaBenchmarkType=optionalField("type", BenchmarkType),  #589 (line in Coconut source)
    benchmarkStanzaMainIs=optionalField("main-is", RelativePathNT),  #590 (line in Coconut source)
    benchmarkStanzaBenchmarkModule=optionalField("benchmark-module", ModuleName),  #591 (line in Coconut source)
    benchmarkStanzaBuildInfo=buildInfoFieldGrammar)  #592 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #587 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def validateBenchmark(  #596 (line in Coconut source)
    version: CabalSpecVersion,  #597 (line in Coconut source)
    pos: Position,  #598 (line in Coconut source)
    stanza: BenchmarkStanza  #599 (line in Coconut source)
    ) -> ParseResult[Benchmark]:  #600 (line in Coconut source)
    """
    validateBenchmark :: CabalSpecVersion -> Position -> BenchmarkStanza -> ParseResult src Benchmark
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(_benchmark)(  #604 (line in Coconut source)
        pos,  #605 (line in Coconut source)
        stanza,  #606 (line in Coconut source)
        emptyBenchmark._replace(benchmarkBuildInfo=stanza.benchmarkStanzaBuildInfo),  #607 (line in Coconut source)
        stanza.benchmarkStanzaBenchmarkType  #608 (line in Coconut source)
        or (  #609 (line in Coconut source)
            stanza.benchmarkStanzaMainIs.__fmap__(const(benchmarkTypeExe))  #610 (line in Coconut source)
            if version >= CabalSpecV3_8()  #611 (line in Coconut source)
            else nothing))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateBenchmark)  #596 (line in Coconut source)


if TYPE_CHECKING:  #617 (line in Coconut source)
    @_coconut_tco  #617 (line in Coconut source)
    def _benchmark(pos: Position, stanza: BenchmarkStanza, benchmark: Benchmark, kind: Maybe[BenchmarkType]) -> ParseResult[Benchmark]:  #617 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #617 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(kind, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #617 (line in Coconut source)
                pass  #617 (line in Coconut source)
            else:  #617 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #617 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #624 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, BenchmarkTypeExe, 'BenchmarkTypeExe', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #644 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #624 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_3):  #624 (line in Coconut source)
            return ParseResult(Just(benchmark))  #624 (line in Coconut source)
        if _coconut.isinstance(stanza, BenchmarkStanza) and _coconut.isinstance(kind, Just) and _coconut.bool():  #627 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(kind))[0]  #629 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, BenchmarkTypeExe)  #629 (line in Coconut source)
            file = stanza.benchmarkStanzaMainIs  #629 (line in Coconut source)
            module = stanza.benchmarkStanzaBenchmarkModule  #629 (line in Coconut source)
            version = _coconut.data_fields_tuple(_coconut.fields_of(BenchmarkTypeExe)(_coconut_case_item_3))[0]  #629 (line in Coconut source)
            _coconut_case_kind_5 = _coconut_case_item_3  #630 (line in Coconut source)
            if _coconut_case_kind_5 in knownBenchmarkTypes:  #630 (line in Coconut source)
                return (_extra(  #632 (line in Coconut source)
                        pos,  #633 (line in Coconut source)
                        PWTExtraBenchmarkModule(),  #634 (line in Coconut source)
                        module,  #635 (line in Coconut source)
                        _unused("benchmark-module", _coconut_case_kind_5, "benchmark"),  #636 (line in Coconut source)
                        benchmark._replace(  #637 (line in Coconut source)
                            benchmarkInterface=BenchmarkExeV10(version, fromMaybe("", file))))  #638 (line in Coconut source)
                    if file  #641 (line in Coconut source)
                    else _missing(pos, "main-is", _coconut_case_kind_5, "benchmark", emptyBenchmark))  #642 (line in Coconut source)
        if _coconut.isinstance(kind, Just):  #645 (line in Coconut source)
            _coconut_case_kind_6 = _coconut_sentinel  #644 (line in Coconut source)
            return (ParseResult(  #645 (line in Coconut source)
                    Just(benchmark._replace(benchmarkInterface=BenchmarkUnsupported(_coconut_case_kind_6)))))  #646 (line in Coconut source)


        raise _coconut.NotImplementedError  #617 (line in Coconut source)
else:  #617 (line in Coconut source)
    @_coconut_tco  #617 (line in Coconut source)
    @_coconut_match_params('4 pos, stanza, benchmark, kind', {"pos": 'Position', "stanza": 'BenchmarkStanza', "benchmark": 'Benchmark', "kind": 'Maybe[BenchmarkType]', "return": 'ParseResult[Benchmark]'})  #617 (line in Coconut source)
    def _benchmark(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #617 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #617 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #617 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #617 (line in Coconut source)
        if not TYPE_CHECKING:  #617 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_sentinel  #617 (line in Coconut source)
        if not _coconut_match_check_2:  #624 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("benchmark" not in _coconut_match_kwargs):  #624 (line in Coconut source)
                _coconut_match_set_name_benchmark = _coconut_match_args[2]  #624 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[3]  #624 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #624 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #624 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #624 (line in Coconut source)
                        if not _coconut_match_kwargs:  #624 (line in Coconut source)
                            _coconut_match_check_2 = True  #624 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #624 (line in Coconut source)
                        _coconut_match_check_2 = None  #624 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_41, Nothing, 'Nothing', 0, ())  #624 (line in Coconut source)
            if _coconut_match_check_2:  #624 (line in Coconut source)
                benchmark = _coconut_match_set_name_benchmark  #624 (line in Coconut source)

                return _coconut_tail_call_of(ParseResult)(Just(benchmark))  #624 (line in Coconut source)

        if not _coconut_match_check_2:  #625 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("pos" not in _coconut_match_kwargs) and ("benchmark" not in _coconut_match_kwargs):  #625 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[0]  #625 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #625 (line in Coconut source)
                _coconut_match_set_name_benchmark = _coconut_match_args[2]  #625 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[3]  #625 (line in Coconut source)
                if (  #625 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_43,  #626 (line in Coconut source)
                    BenchmarkStanza)) and (  #627 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_44,  #628 (line in Coconut source)
                    Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #629 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is BenchmarkStanza and _coconut.len(_coconut_match_temp_43) == 4 else _coconut_match_data_fields(_coconut_match_temp_43, BenchmarkStanza, 'BenchmarkStanza', 4)  #625 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_44, Just, 'Just', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
                    if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_40 is not None):  #625 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_45[1]  #625 (line in Coconut source)
                        _coconut_match_set_name_module = _coconut_match_temp_45[2]  #625 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_40[0]  #625 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_40[0]  #625 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_46, BenchmarkTypeExe if TYPE_CHECKING or _coconut_type(BenchmarkTypeExe) is _coconut_type else _coconut_checkable(BenchmarkTypeExe)):  #625 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, BenchmarkTypeExe, 'BenchmarkTypeExe', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
                            if _coconut_match_temp_47 is not None:  #625 (line in Coconut source)
                                _coconut_match_set_name_version = _coconut_match_temp_47[0]  #625 (line in Coconut source)
                                if not _coconut_match_kwargs:  #625 (line in Coconut source)
                                    _coconut_match_check_2 = True  #625 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #625 (line in Coconut source)
                                _coconut_match_check_2 = None  #625 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_46, BenchmarkTypeExe, 'BenchmarkTypeExe', 1, ())  #625 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #625 (line in Coconut source)
                        _coconut_match_check_2 = None  #625 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_44, Just, 'Just', 1, ())  #625 (line in Coconut source)
            if _coconut_match_check_2:  #625 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #625 (line in Coconut source)
                file = _coconut_match_set_name_file  #625 (line in Coconut source)
                module = _coconut_match_set_name_module  #625 (line in Coconut source)
                benchmark = _coconut_match_set_name_benchmark  #625 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #625 (line in Coconut source)
                version = _coconut_match_set_name_version  #625 (line in Coconut source)
                if kind in knownBenchmarkTypes:  #630 (line in Coconut source)

                    if file:  #641 (line in Coconut source)
                        return _coconut_tail_call_of(_extra)(  #632 (line in Coconut source)
                                pos,  #633 (line in Coconut source)
                                PWTExtraBenchmarkModule(),  #634 (line in Coconut source)
                                module,  #635 (line in Coconut source)
                                _unused("benchmark-module", kind, "benchmark"),  #636 (line in Coconut source)
                                benchmark._replace(  #637 (line in Coconut source)
                                    benchmarkInterface=BenchmarkExeV10(version, fromMaybe("", file))))  #638 (line in Coconut source)
                    return _coconut_tail_call_of(_missing)(pos, "main-is", kind, "benchmark", emptyBenchmark)  #642 (line in Coconut source)
                else:  #630 (line in Coconut source)
                    _coconut_match_check_2 = False  #625 (line in Coconut source)

        if not _coconut_match_check_2:  #644 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("benchmark" not in _coconut_match_kwargs):  #644 (line in Coconut source)
                _coconut_match_set_name_benchmark = _coconut_match_args[2]  #644 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[3]  #644 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_40 is _coconut_match_temp_48 or _coconut.isinstance(_coconut_match_temp_48, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #644 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_40 is not _coconut_match_temp_48 else _coconut_match_temp_48  # type: _coconut_matched_fields  #644 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #644 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_49[0]  #644 (line in Coconut source)
                        if not _coconut_match_kwargs:  #644 (line in Coconut source)
                            _coconut_match_check_2 = True  #644 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #644 (line in Coconut source)
                        _coconut_match_check_2 = None  #644 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_48, Just, 'Just', 1, ())  #644 (line in Coconut source)
            if _coconut_match_check_2:  #644 (line in Coconut source)
                benchmark = _coconut_match_set_name_benchmark  #644 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #644 (line in Coconut source)

                return _coconut_tail_call_of(ParseResult)(  #645 (line in Coconut source)
                        Just(benchmark._replace(benchmarkInterface=BenchmarkUnsupported(kind))))  #646 (line in Coconut source)



        if not _coconut_match_check_2:  #617 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _benchmark', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #617 (line in Coconut source)




def unvalidateBenchmark(benchmark: Benchmark) -> BenchmarkStanza:  #651 (line in Coconut source)
    """
    unvalidateBenchmark :: Benchmark -> BenchmarkStanza
    """  #654 (line in Coconut source)
    return BenchmarkStanza(  #655 (line in Coconut source)
        *_benchmark_fields(benchmark.benchmarkInterface),  #656 (line in Coconut source)
        benchmarkStanzaBuildInfo=benchmark.benchmarkBuildInfo)  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unvalidateBenchmark)  #651 (line in Coconut source)


if TYPE_CHECKING:  #661 (line in Coconut source)
    def _benchmark_fields(interface: T.Any) -> (_coconut.typing.Tuple[Maybe[BenchmarkType], Maybe[str]]):  #661 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, BenchmarkExeV10, 'BenchmarkExeV10', 2)  # type: _coconut_matched_fields  #663 (line in Coconut source)
        if _coconut.isinstance(interface, BenchmarkExeV10):  #663 (line in Coconut source)
            version = _coconut.data_fields_tuple(_coconut.fields_of(BenchmarkExeV10)(interface))[0]  #663 (line in Coconut source)
            file = _coconut.data_fields_tuple(_coconut.fields_of(BenchmarkExeV10)(interface))[1]  #663 (line in Coconut source)
            return ((Just(BenchmarkTypeExe(version)), Just(file) if file else nothing))  #664 (line in Coconut source)
        return (nothing, nothing)  #666 (line in Coconut source)


# The other sections:


else:  #661 (line in Coconut source)
    @_coconut_match_params('1 interface', {"interface": 'T.Any', "return": '(_coconut.typing.Tuple[Maybe[BenchmarkType], Maybe[str]])'})  #661 (line in Coconut source)
    def _benchmark_fields(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #661 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #661 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #661 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #661 (line in Coconut source)
        if not _coconut_match_check_3:  #663 (line in Coconut source)
            if _coconut_match_args_len == 1:  #663 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #663 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, BenchmarkExeV10 if TYPE_CHECKING or _coconut_type(BenchmarkExeV10) is _coconut_type else _coconut_checkable(BenchmarkExeV10)):  #663 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, BenchmarkExeV10, 'BenchmarkExeV10', 2)  # type: _coconut_matched_fields  #663 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #663 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_51[0]  #663 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_51[1]  #663 (line in Coconut source)
                        if not _coconut_match_kwargs:  #663 (line in Coconut source)
                            _coconut_match_check_3 = True  #663 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #663 (line in Coconut source)
                        _coconut_match_check_3 = None  #663 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_50, BenchmarkExeV10, 'BenchmarkExeV10', 2, ())  #663 (line in Coconut source)
            if _coconut_match_check_3:  #663 (line in Coconut source)
                version = _coconut_match_set_name_version  #663 (line in Coconut source)
                file = _coconut_match_set_name_file  #663 (line in Coconut source)

                return ((Just(BenchmarkTypeExe(version)), Just(file) if file else nothing))  #664 (line in Coconut source)

        if not _coconut_match_check_3:  #666 (line in Coconut source)
            if _coconut_match_args_len == 1:  #666 (line in Coconut source)
                if not _coconut_match_kwargs:  #666 (line in Coconut source)
                    _coconut_match_check_3 = True  #666 (line in Coconut source)
            if _coconut_match_check_3:  #666 (line in Coconut source)

                return (nothing, nothing)  #666 (line in Coconut source)






        if not _coconut_match_check_3:  #661 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _benchmark_fields', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #661 (line in Coconut source)




@_coconut_tco  #672 (line in Coconut source)
def flagFieldGrammar(name: FlagName) -> FieldGrammar[PackageFlag]:  #672 (line in Coconut source)
    """
    flagFieldGrammar :: FieldGrammar c g => FlagName -> g PackageFlag PackageFlag
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(record)(_coconut_partial(  #676 (line in Coconut source)
        PackageFlag, name),  #677 (line in Coconut source)
        flagDescription=freeTextFieldDef("description"),  #678 (line in Coconut source)
        flagDefault=booleanFieldDef("default", True),  #679 (line in Coconut source)
        flagManual=booleanFieldDef("manual", False))  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagFieldGrammar)  #672 (line in Coconut source)


@_coconut_tco  #684 (line in Coconut source)
def sourceRepoFieldGrammar(kind: RepoKind) -> FieldGrammar[SourceRepo]:  #684 (line in Coconut source)
    """
    sourceRepoFieldGrammar :: FieldGrammar c g => RepoKind -> g SourceRepo SourceRepo
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(record)(_coconut_partial(  #688 (line in Coconut source)
        SourceRepo, kind),  #689 (line in Coconut source)
        repoType=optionalField("type", RepoType),  #690 (line in Coconut source)
        repoLocation=freeTextField("location"),  #691 (line in Coconut source)
        repoModule=optionalField("module", Token),  #692 (line in Coconut source)
        repoBranch=optionalField("branch", Token),  #693 (line in Coconut source)
        repoTag=optionalField("tag", Token),  #694 (line in Coconut source)
        repoSubdir=optionalField("subdir", FilePathNT))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceRepoFieldGrammar)  #684 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def setupBInfoFieldGrammar(default: bool) -> FieldGrammar[SetupBuildInfo]:  #699 (line in Coconut source)
    """
    setupBInfoFieldGrammar :: FieldGrammar c g => Bool -> g SetupBuildInfo SetupBuildInfo
    """  #702 (line in Coconut source)
    return _coconut_tail_call_of(record)(_coconut_partial(  #703 (line in Coconut source)
        SetupBuildInfo, defaultSetupDepends=default),  #704 (line in Coconut source)
        setupDepends=monoidalField("setup-depends", alaList(CommaVCat, Dependency)))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setupBInfoFieldGrammar)  #699 (line in Coconut source)


__all__ = [  #709 (line in Coconut source)
    "benchmarkFieldGrammar",  #710 (line in Coconut source)
    "BenchmarkStanza",  #711 (line in Coconut source)
    "buildInfoFieldGrammar",  #712 (line in Coconut source)
    "CompatDataDir",  #713 (line in Coconut source)
    "CompatLicenseFile",  #714 (line in Coconut source)
    "executableFieldGrammar",  #715 (line in Coconut source)
    "flagFieldGrammar",  #716 (line in Coconut source)
    "foreignLibFieldGrammar",  #717 (line in Coconut source)
    "formatDependencyList",  #718 (line in Coconut source)
    "formatExposedModules",  #719 (line in Coconut source)
    "formatExtraSourceFiles",  #720 (line in Coconut source)
    "formatHsSourceDirs",  #721 (line in Coconut source)
    "formatMixinList",  #722 (line in Coconut source)
    "formatOtherExtensions",  #723 (line in Coconut source)
    "formatOtherModules",  #724 (line in Coconut source)
    "libraryFieldGrammar",  #725 (line in Coconut source)
    "packageDescriptionFieldGrammar",  #726 (line in Coconut source)
    "setupBInfoFieldGrammar",  #727 (line in Coconut source)
    "sourceRepoFieldGrammar",  #728 (line in Coconut source)
    "testSuiteFieldGrammar",  #729 (line in Coconut source)
    "TestSuiteStanza",  #730 (line in Coconut source)
    "unvalidateBenchmark",  #731 (line in Coconut source)
    "unvalidateTestSuite",  #732 (line in Coconut source)
    "validateBenchmark",  #733 (line in Coconut source)
    "validateTestSuite"]  #734 (line in Coconut source)
