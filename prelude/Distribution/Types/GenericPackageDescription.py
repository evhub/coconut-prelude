#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa7554567

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/GenericPackageDescription.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.GenericPackageDescription: everything that a .cabal file
says, with its conditions.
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

from prelude.Distribution.Types.Benchmark import Benchmark  #8 (line in Coconut source)
from prelude.Distribution.Types.CondTree import CondTree  #9 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import ConfVar  #10 (line in Coconut source)
from prelude.Distribution.Types.Executable import Executable  #11 (line in Coconut source)
from prelude.Distribution.Types.Flag import PackageFlag  #12 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import ForeignLib  #13 (line in Coconut source)
from prelude.Distribution.Types.Library import Library  #14 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import PackageDescription  #15 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import emptyPackageDescription  #15 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import TestSuite  #19 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #20 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)

_NONE: T.Any = []  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


class GenericPackageDescription(_coconut.NamedTuple("GenericPackageDescription", [("packageDescription", 'PackageDescription'), ("gpdScannedVersion", 'Maybe[Version]'), ("genPackageFlags", '_coconut.typing.Sequence[PackageFlag]'), ("condLibrary", 'Maybe[CondTree[ConfVar, Library]]'), ("condSubLibraries", '_coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Library]])]'), ("condForeignLibs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, ForeignLib]])]'), ("condExecutables", '_coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Executable]])]'), ("condTestSuites", '_coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, TestSuite]])]'), ("condBenchmarks", '_coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Benchmark]])]')])):  #27 (line in Coconut source)
    """
    data GenericPackageDescription = GenericPackageDescription
        { packageDescription :: PackageDescription
        , gpdScannedVersion :: Maybe Version
        , genPackageFlags :: [PackageFlag]
        , condLibrary :: Maybe (CondTree ConfVar Library)
        , condSubLibraries :: [(UnqualComponentName, CondTree ConfVar Library)]
        , condForeignLibs :: [(UnqualComponentName, CondTree ConfVar ForeignLib)]
        , condExecutables :: [(UnqualComponentName, CondTree ConfVar Executable)]
        , condTestSuites :: [(UnqualComponentName, CondTree ConfVar TestSuite)]
        , condBenchmarks :: [(UnqualComponentName, CondTree ConfVar Benchmark)] }
        deriving (Eq, Show)
    """  #50 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('packageDescription', 'gpdScannedVersion', 'genPackageFlags', 'condLibrary', 'condSubLibraries', 'condForeignLibs', 'condExecutables', 'condTestSuites', 'condBenchmarks')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        packageDescription: PackageDescription  #27 (line in Coconut source)
        gpdScannedVersion: Maybe[Version]  #27 (line in Coconut source)
        genPackageFlags: _coconut.typing.Sequence[PackageFlag]  #27 (line in Coconut source)
        condLibrary: Maybe[CondTree[ConfVar, Library]]  #27 (line in Coconut source)
        condSubLibraries: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Library]])]  #27 (line in Coconut source)
        condForeignLibs: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, ForeignLib]])]  #27 (line in Coconut source)
        condExecutables: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Executable]])]  #27 (line in Coconut source)
        condTestSuites: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, TestSuite]])]  #27 (line in Coconut source)
        condBenchmarks: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Benchmark]])]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (packageDescription, gpdScannedVersion, genPackageFlags, condLibrary, condSubLibraries, condForeignLibs, condExecutables, condTestSuites, condBenchmarks,) = _coconut.data_field_getters(9)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    def __new__(cls,  #27 (line in Coconut source)
        packageDescription: PackageDescription=emptyPackageDescription,  #28 (line in Coconut source)
        gpdScannedVersion: Maybe[Version]=nothing,  #29 (line in Coconut source)
        genPackageFlags: _coconut.typing.Sequence[PackageFlag]=_NONE,  #30 (line in Coconut source)
        condLibrary: Maybe[CondTree[ConfVar, Library]]=nothing,  #31 (line in Coconut source)
        condSubLibraries: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Library]])]=_NONE,  #32 (line in Coconut source)
        condForeignLibs: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, ForeignLib]])]=_NONE,  #33 (line in Coconut source)
        condExecutables: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Executable]])]=_NONE,  #34 (line in Coconut source)
        condTestSuites: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, TestSuite]])]=_NONE,  #35 (line in Coconut source)
        condBenchmarks: _coconut.typing.Sequence[(_coconut.typing.Tuple[UnqualComponentName, CondTree[ConfVar, Benchmark]])]=_NONE):  #36 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (packageDescription, gpdScannedVersion, genPackageFlags, condLibrary, condSubLibraries, condForeignLibs, condExecutables, condTestSuites, condBenchmarks))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #27 (line in Coconut source)
        _field_defaults = {"packageDescription": __new__.__defaults__[0], "gpdScannedVersion": __new__.__defaults__[1], "genPackageFlags": __new__.__defaults__[2], "condLibrary": __new__.__defaults__[3], "condSubLibraries": __new__.__defaults__[4], "condForeignLibs": __new__.__defaults__[5], "condExecutables": __new__.__defaults__[6], "condTestSuites": __new__.__defaults__[7], "condBenchmarks": __new__.__defaults__[8]}  #27 (line in Coconut source)
    __record_syntax__ = True  #52 (line in Coconut source)


    #: emptyGenericPackageDescription :: GenericPackageDescription
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('packageDescription', 'gpdScannedVersion', 'genPackageFlags', 'condLibrary', 'condSubLibraries', 'condForeignLibs', 'condExecutables', 'condTestSuites', 'condBenchmarks'))  #52 (line in Coconut source)

emptyGenericPackageDescription = GenericPackageDescription()  #56 (line in Coconut source)


__all__ = [  #59 (line in Coconut source)
    "emptyGenericPackageDescription",  #60 (line in Coconut source)
    "GenericPackageDescription"]  #61 (line in Coconut source)
