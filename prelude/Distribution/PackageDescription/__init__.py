#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeca44eb8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/PackageDescription/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.PackageDescription: what .cabal files say about packages. This
has all of the types; PackageDescription.Parsec reads files,
PackageDescription.PrettyPrint writes them, and
PackageDescription.Configuration decides their conditions.

    from prelude.Distribution.PackageDescription.Parsec import parseGenericPackageDescriptionMaybe

    parseGenericPackageDescriptionMaybe(source)  # Just(GenericPackageDescription(...))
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Distribution.Types import Benchmark as _Benchmark  #14 (line in Coconut source)
from prelude.Distribution.Types import BenchmarkInterface as _BenchmarkInterface  #15 (line in Coconut source)
from prelude.Distribution.Types import BenchmarkType as _BenchmarkType  #16 (line in Coconut source)
from prelude.Distribution.Types import BuildInfo as _BuildInfo  #17 (line in Coconut source)
from prelude.Distribution.Types import BuildType as _BuildType  #18 (line in Coconut source)
from prelude.Distribution.Types import ComponentName as _ComponentName  #19 (line in Coconut source)
from prelude.Distribution.Types import CondTree as _CondTree  #20 (line in Coconut source)
from prelude.Distribution.Types import Condition as _Condition  #21 (line in Coconut source)
from prelude.Distribution.Types import ConfVar as _ConfVar  #22 (line in Coconut source)
from prelude.Distribution.Types import Dependency as _Dependency  #23 (line in Coconut source)
from prelude.Distribution.Types import ExeDependency as _ExeDependency  #24 (line in Coconut source)
from prelude.Distribution.Types import Executable as _Executable  #25 (line in Coconut source)
from prelude.Distribution.Types import ExecutableScope as _ExecutableScope  #26 (line in Coconut source)
from prelude.Distribution.Types import Flag as _Flag  #27 (line in Coconut source)
from prelude.Distribution.Types import ForeignLib as _ForeignLib  #28 (line in Coconut source)
from prelude.Distribution.Types import ForeignLibOption as _ForeignLibOption  #29 (line in Coconut source)
from prelude.Distribution.Types import ForeignLibType as _ForeignLibType  #30 (line in Coconut source)
from prelude.Distribution.Types import GenericPackageDescription as _GenericPackageDescription  #31 (line in Coconut source)
from prelude.Distribution.Types import HookedBuildInfo as _HookedBuildInfo  #34 (line in Coconut source)
from prelude.Distribution.Types import IncludeRenaming as _IncludeRenaming  #35 (line in Coconut source)
from prelude.Distribution.Types import LegacyExeDependency as _LegacyExeDependency  #36 (line in Coconut source)
from prelude.Distribution.Types import Library as _Library  #37 (line in Coconut source)
from prelude.Distribution.Types import LibraryName as _LibraryName  #38 (line in Coconut source)
from prelude.Distribution.Types import LibraryVisibility as _LibraryVisibility  #39 (line in Coconut source)
from prelude.Distribution.Types import Mixin as _Mixin  #40 (line in Coconut source)
from prelude.Distribution.Types import ModuleReexport as _ModuleReexport  #41 (line in Coconut source)
from prelude.Distribution.Types import ModuleRenaming as _ModuleRenaming  #42 (line in Coconut source)
from prelude.Distribution.Types import PackageDescription as _PackageDescription  #43 (line in Coconut source)
from prelude.Distribution.Types import PackageId as _PackageId  #44 (line in Coconut source)
from prelude.Distribution.Types import PackageName as _PackageName  #45 (line in Coconut source)
from prelude.Distribution.Types import PkgconfigDependency as _PkgconfigDependency  #46 (line in Coconut source)
from prelude.Distribution.Types import PkgconfigName as _PkgconfigName  #47 (line in Coconut source)
from prelude.Distribution.Types import PkgconfigVersion as _PkgconfigVersion  #48 (line in Coconut source)
from prelude.Distribution.Types import PkgconfigVersionRange as _PkgconfigVersionRange  #49 (line in Coconut source)
from prelude.Distribution.Types import SetupBuildInfo as _SetupBuildInfo  #50 (line in Coconut source)
from prelude.Distribution.Types import SourceRepo as _SourceRepo  #51 (line in Coconut source)
from prelude.Distribution.Types import TestSuite as _TestSuite  #52 (line in Coconut source)
from prelude.Distribution.Types import TestSuiteInterface as _TestSuiteInterface  #53 (line in Coconut source)
from prelude.Distribution.Types import TestType as _TestType  #54 (line in Coconut source)
from prelude.Distribution.Types import UnqualComponentName as _UnqualComponentName  #55 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Benchmark")  # NOQA (re-exported)  #56 (line in Coconut source)
from prelude.Distribution.Types.Benchmark import *  # NOQA (re-exported)  #56 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #56 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.BenchmarkInterface")  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkInterface import *  # NOQA (re-exported)  #57 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #57 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.BenchmarkType")  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Distribution.Types.BenchmarkType import *  # NOQA (re-exported)  #58 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #58 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.BuildInfo")  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import *  # NOQA (re-exported)  #59 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #59 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.BuildType")  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Distribution.Types.BuildType import *  # NOQA (re-exported)  #60 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #60 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ComponentName")  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import *  # NOQA (re-exported)  #61 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #61 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.CondTree")  # NOQA (re-exported)  #62 (line in Coconut source)
from prelude.Distribution.Types.CondTree import *  # NOQA (re-exported)  #62 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #62 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Condition")  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Distribution.Types.Condition import *  # NOQA (re-exported)  #63 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #63 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ConfVar")  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import *  # NOQA (re-exported)  #64 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #64 (line in Coconut source)
_coconut_star_import_9 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Dependency")  # NOQA (re-exported)  #65 (line in Coconut source)
from prelude.Distribution.Types.Dependency import *  # NOQA (re-exported)  #65 (line in Coconut source)
_coconut_star_import_9.finish()  # NOQA (re-exported)  #65 (line in Coconut source)
_coconut_star_import_10 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ExeDependency")  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.Distribution.Types.ExeDependency import *  # NOQA (re-exported)  #66 (line in Coconut source)
_coconut_star_import_10.finish()  # NOQA (re-exported)  #66 (line in Coconut source)
_coconut_star_import_11 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Executable")  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Distribution.Types.Executable import *  # NOQA (re-exported)  #67 (line in Coconut source)
_coconut_star_import_11.finish()  # NOQA (re-exported)  #67 (line in Coconut source)
_coconut_star_import_12 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ExecutableScope")  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Distribution.Types.ExecutableScope import *  # NOQA (re-exported)  #68 (line in Coconut source)
_coconut_star_import_12.finish()  # NOQA (re-exported)  #68 (line in Coconut source)
_coconut_star_import_13 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Flag")  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.Distribution.Types.Flag import *  # NOQA (re-exported)  #69 (line in Coconut source)
_coconut_star_import_13.finish()  # NOQA (re-exported)  #69 (line in Coconut source)
_coconut_star_import_14 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ForeignLib")  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import *  # NOQA (re-exported)  #70 (line in Coconut source)
_coconut_star_import_14.finish()  # NOQA (re-exported)  #70 (line in Coconut source)
_coconut_star_import_15 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ForeignLibOption")  # NOQA (re-exported)  #71 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibOption import *  # NOQA (re-exported)  #71 (line in Coconut source)
_coconut_star_import_15.finish()  # NOQA (re-exported)  #71 (line in Coconut source)
_coconut_star_import_16 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ForeignLibType")  # NOQA (re-exported)  #72 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import *  # NOQA (re-exported)  #72 (line in Coconut source)
_coconut_star_import_16.finish()  # NOQA (re-exported)  #72 (line in Coconut source)
_coconut_star_import_17 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.GenericPackageDescription")  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Distribution.Types.GenericPackageDescription import *  # NOQA (re-exported)  #73 (line in Coconut source)
_coconut_star_import_17.finish()  # NOQA (re-exported)  #73 (line in Coconut source)
_coconut_star_import_18 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.HookedBuildInfo")  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Distribution.Types.HookedBuildInfo import *  # NOQA (re-exported)  #74 (line in Coconut source)
_coconut_star_import_18.finish()  # NOQA (re-exported)  #74 (line in Coconut source)
_coconut_star_import_19 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.IncludeRenaming")  # NOQA (re-exported)  #75 (line in Coconut source)
from prelude.Distribution.Types.IncludeRenaming import *  # NOQA (re-exported)  #75 (line in Coconut source)
_coconut_star_import_19.finish()  # NOQA (re-exported)  #75 (line in Coconut source)
_coconut_star_import_20 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.LegacyExeDependency")  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Distribution.Types.LegacyExeDependency import *  # NOQA (re-exported)  #76 (line in Coconut source)
_coconut_star_import_20.finish()  # NOQA (re-exported)  #76 (line in Coconut source)
_coconut_star_import_21 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Library")  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.Distribution.Types.Library import *  # NOQA (re-exported)  #77 (line in Coconut source)
_coconut_star_import_21.finish()  # NOQA (re-exported)  #77 (line in Coconut source)
_coconut_star_import_22 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.LibraryName")  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import *  # NOQA (re-exported)  #78 (line in Coconut source)
_coconut_star_import_22.finish()  # NOQA (re-exported)  #78 (line in Coconut source)
_coconut_star_import_23 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.LibraryVisibility")  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Distribution.Types.LibraryVisibility import *  # NOQA (re-exported)  #79 (line in Coconut source)
_coconut_star_import_23.finish()  # NOQA (re-exported)  #79 (line in Coconut source)
_coconut_star_import_24 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Mixin")  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Distribution.Types.Mixin import *  # NOQA (re-exported)  #80 (line in Coconut source)
_coconut_star_import_24.finish()  # NOQA (re-exported)  #80 (line in Coconut source)
_coconut_star_import_25 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ModuleReexport")  # NOQA (re-exported)  #81 (line in Coconut source)
from prelude.Distribution.Types.ModuleReexport import *  # NOQA (re-exported)  #81 (line in Coconut source)
_coconut_star_import_25.finish()  # NOQA (re-exported)  #81 (line in Coconut source)
_coconut_star_import_26 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ModuleRenaming")  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Distribution.Types.ModuleRenaming import *  # NOQA (re-exported)  #82 (line in Coconut source)
_coconut_star_import_26.finish()  # NOQA (re-exported)  #82 (line in Coconut source)
_coconut_star_import_27 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PackageDescription")  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import *  # NOQA (re-exported)  #83 (line in Coconut source)
_coconut_star_import_27.finish()  # NOQA (re-exported)  #83 (line in Coconut source)
_coconut_star_import_28 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PackageId")  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Distribution.Types.PackageId import *  # NOQA (re-exported)  #84 (line in Coconut source)
_coconut_star_import_28.finish()  # NOQA (re-exported)  #84 (line in Coconut source)
_coconut_star_import_29 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PackageName")  # NOQA (re-exported)  #85 (line in Coconut source)
from prelude.Distribution.Types.PackageName import *  # NOQA (re-exported)  #85 (line in Coconut source)
_coconut_star_import_29.finish()  # NOQA (re-exported)  #85 (line in Coconut source)
_coconut_star_import_30 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PkgconfigDependency")  # NOQA (re-exported)  #86 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigDependency import *  # NOQA (re-exported)  #86 (line in Coconut source)
_coconut_star_import_30.finish()  # NOQA (re-exported)  #86 (line in Coconut source)
_coconut_star_import_31 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PkgconfigName")  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigName import *  # NOQA (re-exported)  #87 (line in Coconut source)
_coconut_star_import_31.finish()  # NOQA (re-exported)  #87 (line in Coconut source)
_coconut_star_import_32 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PkgconfigVersion")  # NOQA (re-exported)  #88 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigVersion import *  # NOQA (re-exported)  #88 (line in Coconut source)
_coconut_star_import_32.finish()  # NOQA (re-exported)  #88 (line in Coconut source)
_coconut_star_import_33 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PkgconfigVersionRange")  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigVersionRange import *  # NOQA (re-exported)  #89 (line in Coconut source)
_coconut_star_import_33.finish()  # NOQA (re-exported)  #89 (line in Coconut source)
_coconut_star_import_34 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.SetupBuildInfo")  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Distribution.Types.SetupBuildInfo import *  # NOQA (re-exported)  #90 (line in Coconut source)
_coconut_star_import_34.finish()  # NOQA (re-exported)  #90 (line in Coconut source)
_coconut_star_import_35 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.SourceRepo")  # NOQA (re-exported)  #91 (line in Coconut source)
from prelude.Distribution.Types.SourceRepo import *  # NOQA (re-exported)  #91 (line in Coconut source)
_coconut_star_import_35.finish()  # NOQA (re-exported)  #91 (line in Coconut source)
_coconut_star_import_36 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.TestSuite")  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import *  # NOQA (re-exported)  #92 (line in Coconut source)
_coconut_star_import_36.finish()  # NOQA (re-exported)  #92 (line in Coconut source)
_coconut_star_import_37 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.TestSuiteInterface")  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import *  # NOQA (re-exported)  #93 (line in Coconut source)
_coconut_star_import_37.finish()  # NOQA (re-exported)  #93 (line in Coconut source)
_coconut_star_import_38 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.TestType")  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Distribution.Types.TestType import *  # NOQA (re-exported)  #94 (line in Coconut source)
_coconut_star_import_38.finish()  # NOQA (re-exported)  #94 (line in Coconut source)
_coconut_star_import_39 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.UnqualComponentName")  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import *  # NOQA (re-exported)  #95 (line in Coconut source)
_coconut_star_import_39.finish()  # NOQA (re-exported)  #95 (line in Coconut source)

__all__: T.List[str] = []  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
__all__.extend(_Benchmark.__all__)  # NOQA (re-exported; pyright reads this form)  #98 (line in Coconut source)
__all__.extend(_BenchmarkInterface.__all__)  # NOQA (re-exported; pyright reads this form)  #99 (line in Coconut source)
__all__.extend(_BenchmarkType.__all__)  # NOQA (re-exported; pyright reads this form)  #100 (line in Coconut source)
__all__.extend(_BuildInfo.__all__)  # NOQA (re-exported; pyright reads this form)  #101 (line in Coconut source)
__all__.extend(_BuildType.__all__)  # NOQA (re-exported; pyright reads this form)  #102 (line in Coconut source)
__all__.extend(_ComponentName.__all__)  # NOQA (re-exported; pyright reads this form)  #103 (line in Coconut source)
__all__.extend(_CondTree.__all__)  # NOQA (re-exported; pyright reads this form)  #104 (line in Coconut source)
__all__.extend(_Condition.__all__)  # NOQA (re-exported; pyright reads this form)  #105 (line in Coconut source)
__all__.extend(_ConfVar.__all__)  # NOQA (re-exported; pyright reads this form)  #106 (line in Coconut source)
__all__.extend(_Dependency.__all__)  # NOQA (re-exported; pyright reads this form)  #107 (line in Coconut source)
__all__.extend(_ExeDependency.__all__)  # NOQA (re-exported; pyright reads this form)  #108 (line in Coconut source)
__all__.extend(_Executable.__all__)  # NOQA (re-exported; pyright reads this form)  #109 (line in Coconut source)
__all__.extend(_ExecutableScope.__all__)  # NOQA (re-exported; pyright reads this form)  #110 (line in Coconut source)
__all__.extend(_Flag.__all__)  # NOQA (re-exported; pyright reads this form)  #111 (line in Coconut source)
__all__.extend(_ForeignLib.__all__)  # NOQA (re-exported; pyright reads this form)  #112 (line in Coconut source)
__all__.extend(_ForeignLibOption.__all__)  # NOQA (re-exported; pyright reads this form)  #113 (line in Coconut source)
__all__.extend(_ForeignLibType.__all__)  # NOQA (re-exported; pyright reads this form)  #114 (line in Coconut source)
__all__.extend(_GenericPackageDescription.__all__)  # NOQA (re-exported; pyright reads this form)  #115 (line in Coconut source)
__all__.extend(_HookedBuildInfo.__all__)  # NOQA (re-exported; pyright reads this form)  #116 (line in Coconut source)
__all__.extend(_IncludeRenaming.__all__)  # NOQA (re-exported; pyright reads this form)  #117 (line in Coconut source)
__all__.extend(_LegacyExeDependency.__all__)  # NOQA (re-exported; pyright reads this form)  #118 (line in Coconut source)
__all__.extend(_Library.__all__)  # NOQA (re-exported; pyright reads this form)  #119 (line in Coconut source)
__all__.extend(_LibraryName.__all__)  # NOQA (re-exported; pyright reads this form)  #120 (line in Coconut source)
__all__.extend(_LibraryVisibility.__all__)  # NOQA (re-exported; pyright reads this form)  #121 (line in Coconut source)
__all__.extend(_Mixin.__all__)  # NOQA (re-exported; pyright reads this form)  #122 (line in Coconut source)
__all__.extend(_ModuleReexport.__all__)  # NOQA (re-exported; pyright reads this form)  #123 (line in Coconut source)
__all__.extend(_ModuleRenaming.__all__)  # NOQA (re-exported; pyright reads this form)  #124 (line in Coconut source)
__all__.extend(_PackageDescription.__all__)  # NOQA (re-exported; pyright reads this form)  #125 (line in Coconut source)
__all__.extend(_PackageId.__all__)  # NOQA (re-exported; pyright reads this form)  #126 (line in Coconut source)
__all__.extend(_PackageName.__all__)  # NOQA (re-exported; pyright reads this form)  #127 (line in Coconut source)
__all__.extend(_PkgconfigDependency.__all__)  # NOQA (re-exported; pyright reads this form)  #128 (line in Coconut source)
__all__.extend(_PkgconfigName.__all__)  # NOQA (re-exported; pyright reads this form)  #129 (line in Coconut source)
__all__.extend(_PkgconfigVersion.__all__)  # NOQA (re-exported; pyright reads this form)  #130 (line in Coconut source)
__all__.extend(_PkgconfigVersionRange.__all__)  # NOQA (re-exported; pyright reads this form)  #131 (line in Coconut source)
__all__.extend(_SetupBuildInfo.__all__)  # NOQA (re-exported; pyright reads this form)  #132 (line in Coconut source)
__all__.extend(_SourceRepo.__all__)  # NOQA (re-exported; pyright reads this form)  #133 (line in Coconut source)
__all__.extend(_TestSuite.__all__)  # NOQA (re-exported; pyright reads this form)  #134 (line in Coconut source)
__all__.extend(_TestSuiteInterface.__all__)  # NOQA (re-exported; pyright reads this form)  #135 (line in Coconut source)
__all__.extend(_TestType.__all__)  # NOQA (re-exported; pyright reads this form)  #136 (line in Coconut source)
__all__.extend(_UnqualComponentName.__all__)  # NOQA (re-exported; pyright reads this form)  #137 (line in Coconut source)
