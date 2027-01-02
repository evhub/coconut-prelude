#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a1e1f67

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/SBV/Provers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Provers: asking solvers about problems: whether something is always true (prove), when it
is (sat and allSat), what the best solution is (optimize), and whether nothing goes wrong (safe).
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
from fractions import Fraction  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import ArrayModel  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import FALSE  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import inOrder  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import sameAs  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import showValue  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import toValue  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import TRUE  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import variable  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import isEnumeration  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KFunction  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KReal  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import showBaseKind  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Model import ite  #34 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sAnd  #34 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sOr  #34 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import defaultSMTCfg  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import described  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import Goal  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import metricOf  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import Objective  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import problem  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import runSymbolic  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SMTConfig  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import State  #35 (line in Coconut source)
from prelude.Data.SBV.SMTLib import ProgramSolver  #46 (line in Coconut source)
from prelude.Data.SBV.Solver.Own import Model  #47 (line in Coconut source)
from prelude.Data.SBV.Solver.Own import Optimum  #47 (line in Coconut source)
from prelude.Data.SBV.Solver.Search import Undecided  #48 (line in Coconut source)

# What there is at the end:


class SMTModel(_coconut.NamedTuple("SMTModel", [("objectives", 'T.Tuple[(_coconut.typing.Tuple[str, Kind, Optimum]), ...]'), ("assocs", 'T.Tuple[(_coconut.typing.Tuple[str, Kind, T.Any]), ...]'), ("functions", 'T.Tuple[(_coconut.typing.Tuple[str, KFunction, ArrayModel]), ...]'), ("hidden", 'T.FrozenSet[str]')])):  #53 (line in Coconut source)
    """
    data SMTModel
    -- a solution: what was optimized, the variables' values, and the functions; and the names of
    --  the variables that aren't shown
    """  #63 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('objectives', 'assocs', 'functions', 'hidden')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        objectives: T.Tuple[(_coconut.typing.Tuple[str, Kind, Optimum]), ...]  #53 (line in Coconut source)
        assocs: T.Tuple[(_coconut.typing.Tuple[str, Kind, T.Any]), ...]  #53 (line in Coconut source)
        functions: T.Tuple[(_coconut.typing.Tuple[str, KFunction, ArrayModel]), ...]  #53 (line in Coconut source)
        hidden: T.FrozenSet[str]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (objectives, assocs, functions, hidden,) = _coconut.data_field_getters(4)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        objectives: T.Tuple[(_coconut.typing.Tuple[str, Kind, Optimum]), ...],  #54 (line in Coconut source)
        assocs: T.Tuple[(_coconut.typing.Tuple[str, Kind, T.Any]), ...],  #55 (line in Coconut source)
        functions: T.Tuple[(_coconut.typing.Tuple[str, KFunction, ArrayModel]), ...],  #56 (line in Coconut source)
        hidden: T.FrozenSet[str]=frozenset()):  #57 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (objectives, assocs, functions, hidden))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #53 (line in Coconut source)
        _field_defaults = {"hidden": __new__.__defaults__[0]}  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('objectives', 'assocs', 'functions', 'hidden'))  #53 (line in Coconut source)

class _coconut_union_SMTResult(_coconut.union_base):  #66 (line in Coconut source)
    """
    data SMTResult = Unsatisfiable .. | Satisfiable .. | SatExtField .. | Unknown ..
    -- there's no solution (and maybe the names of constraints that can't be true together), or
    --  there's one; or the best one is infinite, or as close as wanted to something; or the solver
    --  doesn't know, for a reason
    """  #72 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unsatisfiable], _coconut.typing.Type[Satisfiable], _coconut.typing.Type[SatExtField], _coconut.typing.Type[Unknown]], ...]]'  #66 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SMTResult]]'  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        _coconut_union_variants = ('Unsatisfiable', 'Satisfiable', 'SatExtField', 'Unknown')  #66 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SMTResult = _coconut.class_named(_coconut_py_str('SMTResult'))(_coconut_union_SMTResult)  #66 (line in Coconut source)
class Unsatisfiable(_coconut_union_SMTResult, _coconut.NamedTuple("Unsatisfiable", [("core", '_coconut.typing.Optional[T.Tuple[str, ...]]')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('core',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        core: _coconut.typing.Optional[T.Tuple[str, ...]]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (core,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('core',))  #73 (line in Coconut source)
class Satisfiable(_coconut_union_SMTResult, _coconut.NamedTuple("Satisfiable", [("model", 'SMTModel')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('model',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        model: SMTModel  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (model,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('model',))  #74 (line in Coconut source)
class SatExtField(_coconut_union_SMTResult, _coconut.NamedTuple("SatExtField", [("model", 'SMTModel')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('model',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        model: SMTModel  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (model,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('model',))  #75 (line in Coconut source)
class Unknown(_coconut_union_SMTResult, _coconut.NamedTuple("Unknown", [("reason", 'str')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('reason',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        reason: str  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #76 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    SMTResult: _coconut.typing.TypeAlias = Unsatisfiable | Satisfiable | SatExtField | Unknown  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _coconut_union_SMTResult.__union_variants__ = (Unsatisfiable, Satisfiable, SatExtField, Unknown)  #66 (line in Coconut source)
    _coconut_union_SMTResult.__union__ = _coconut_union_SMTResult  #66 (line in Coconut source)
    SMTResult = _coconut_union_SMTResult  #66 (line in Coconut source)

def showModel(model: SMTModel, extended: bool=False) -> str:  #79 (line in Coconut source)
    """
    showModel :: SMTConfig -> SMTModel -> String
    """  #82 (line in Coconut source)
    lines = [  #83 (line in Coconut source)
        line for name, kind, x in model.assocs if name not in model.hidden  #84 (line in Coconut source)
        for line in [(name, _shown(kind, x)),]  #85 (line in Coconut source)
        ] if not extended else []  #86 (line in Coconut source)
    best = [(name, _shown_optimum(kind, x)) for name, kind, x in model.objectives]  #87 (line in Coconut source)
    functions = (  #88 (line in Coconut source)
        "\n\n".join([_shown_function(*f) for f in model.functions]) if not extended else "")  #89 (line in Coconut source)
    variables = _aligned([*lines, *best])  #91 (line in Coconut source)
    return "\n\n".join(_coconut.filter(None, [variables, functions])) or (  #92 (line in Coconut source)
        "[There are no variables bound by the model.]" if not model.assocs  #93 (line in Coconut source)
        else "[There are no model-variables bound by the model.]")  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showModel)  #79 (line in Coconut source)


def _aligned(lines: T.List[(_coconut.typing.Tuple[str, str])]) -> str:  #98 (line in Coconut source)
    """Names and values, both of which end at the same place."""  #99 (line in Coconut source)
    _coconut_where_width_0 = max([0, *(len(name) for name, _ in lines)])  #104 (line in Coconut source)
    _coconut_where_size_0 = max([0, *(_before_type(x) for _, x in lines)])  #105 (line in Coconut source)


    return "\n".join(  #100 (line in Coconut source)
        [f"  {name.ljust(_coconut_where_width_0)} = {' ' * (_coconut_where_size_0 - _before_type(x))}{x}"  #101 (line in Coconut source)
        for name, x in lines])  #102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aligned)  #98 (line in Coconut source)


def _before_type(x: str) -> int:  #108 (line in Coconut source)
    return len(x.rpartition(" :: ")[0])  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before_type)  #108 (line in Coconut source)


def _shown(kind: Kind, x: T.Any) -> str:  #111 (line in Coconut source)
    return f"{showValue(kind, x)} :: {showBaseKind(kind)}"  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #111 (line in Coconut source)


def _shown_optimum(kind: Kind, best: Optimum) -> str:  #114 (line in Coconut source)
    _coconut_where_small_0 = Fraction(best.beside)  #116 (line in Coconut source)
    _coconut_where_size_1 = showValue(KReal(), abs(_coconut_where_small_0))  #117 (line in Coconut source)
    _coconut_where_part_0 = "epsilon" if abs(_coconut_where_small_0) == 1 else f"({_coconut_where_size_1} * epsilon)"  #118 (line in Coconut source)
    _coconut_where_text_0 = (  #119 (line in Coconut source)
        ("-oo" if best.infinite < 0 else "oo") if best.infinite  #120 (line in Coconut source)
        else showValue(kind, toValue(kind, best.value)) if not  #121 (line in Coconut source)
        _coconut_where_small_0 else ("-" if _coconut_where_small_0 < 0 else "") + _coconut_where_part_0 if best.value == 0  #122 (line in Coconut source)
        else f"{showValue(kind, toValue(kind, best.value))} {'-' if _coconut_where_small_0 < 0 else '+'} {_coconut_where_part_0}")  #123 (line in Coconut source)


    return f"{_coconut_where_text_0} :: {showBaseKind(kind)}"  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_optimum)  #114 (line in Coconut source)


def _shown_function(name: str, kind: KFunction, table: ArrayModel) -> str:  #127 (line in Coconut source)
    """A function, one line for each argument at which it's not the same as elsewhere."""  #128 (line in Coconut source)
    rows = [*(  #129 (line in Coconut source)
            ([_argument(k, x) for k, x in zip(kind.args, args)], y)  #131 (line in Coconut source)
            for args, y in table.assocs),  #132 (line in Coconut source)
        (["_" for _ in kind.args], table.default)]  #134 (line in Coconut source)
    widths = [max((len(args[i]) for args, _ in rows)) for i in range(len(kind.args))]  #136 (line in Coconut source)
    results = [showValue(kind.result, y) for _, y in rows]  #137 (line in Coconut source)
    width = max(_coconut.map(len, results))  #138 (line in Coconut source)
    return "\n".join([  #139 (line in Coconut source)
        f"  {name} :: {' -> '.join(map(showBaseKind, (*kind.args, kind.result)))}", *(  #140 (line in Coconut source)
            f"  {name} {' '.join([_coconut_comp_x.ljust(n) for _coconut_comp_x, n in zip(args, widths)])} = {y.rjust(width)}"  #142 (line in Coconut source)
            for (args, _), y in zip(rows, results))])  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_function)  #127 (line in Coconut source)


def _argument(kind: Kind, x: T.Any) -> str:  #148 (line in Coconut source)
    _coconut_where_text_1 = showValue(kind, x)  #151 (line in Coconut source)


    return (f"({_coconut_where_text_1})" if _coconut_where_text_1[0] == "-" else _coconut_where_text_1)  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument)  #148 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    def _shown_result(none: str, unknown: str, empty: str, some: str, extended: str, result: SMTResult) -> str:  #154 (line in Coconut source)
        """A result, given what to call each kind of it."""  #154 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #154 (line in Coconut source)
            if _coconut.isinstance(result, Unsatisfiable) or _coconut.isinstance(result, Satisfiable) or _coconut.isinstance(result, SatExtField) or _coconut.isinstance(result, Unknown):  #154 (line in Coconut source)
                pass  #154 (line in Coconut source)
            else:  #154 (line in Coconut source)
                _coconut.match_must_be_total(result)  #154 (line in Coconut source)
        if _coconut.isinstance(result, Unsatisfiable):  #164 (line in Coconut source)
            core = result.core  #164 (line in Coconut source)
            return none if core is None else "\n".join(  #164 (line in Coconut source)
                [f"{none}. Unsat core:", *(f"    {name}" for name in core)])  #165 (line in Coconut source)
        if _coconut.isinstance(result, Satisfiable):  #167 (line in Coconut source)
            _coconut_case_model_0 = result.model  #168 (line in Coconut source)
            return (empty if not _coconut_case_model_0.assocs and not _coconut_case_model_0.functions and not _coconut_case_model_0.objectives  #168 (line in Coconut source)
                else some + showModel(_coconut_case_model_0))  #169 (line in Coconut source)
        if _coconut.isinstance(result, SatExtField):  #171 (line in Coconut source)
            _coconut_case_model_1 = result.model  #171 (line in Coconut source)
            return extended + showModel(_coconut_case_model_1, True)  #171 (line in Coconut source)
        if _coconut.isinstance(result, Unknown):  #172 (line in Coconut source)
            reason = result.reason  #172 (line in Coconut source)
            return f"{unknown}.\n  Reason: {reason}"  #172 (line in Coconut source)


        raise _coconut.NotImplementedError  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_match_params('6 none, unknown, empty, some, extended, result', {"none": 'str', "unknown": 'str', "empty": 'str', "some": 'str', "extended": 'str', "result": 'SMTResult', "return": 'str'})  #154 (line in Coconut source)
    def _shown_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """A result, given what to call each kind of it."""  #154 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("none" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_none = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[5]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Unsatisfiable):  #164 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Unsatisfiable and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Unsatisfiable, 'Unsatisfiable', 1)  #164 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_core = _coconut_match_temp_1[0]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                none = _coconut_match_set_name_none  #164 (line in Coconut source)
                core = _coconut_match_set_name_core  #164 (line in Coconut source)

                return none if core is None else "\n".join(  #164 (line in Coconut source)
                    [f"{none}. Unsat core:", *(f"    {name}" for name in core)])  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("empty" not in _coconut_match_kwargs) and ("some" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #167 (line in Coconut source)
                _coconut_match_set_name_some = _coconut_match_args[3]  #167 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[5]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Satisfiable):  #167 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Satisfiable and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Satisfiable, 'Satisfiable', 1)  #167 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_model = _coconut_match_temp_3[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #167 (line in Coconut source)
                some = _coconut_match_set_name_some  #167 (line in Coconut source)
                model = _coconut_match_set_name_model  #167 (line in Coconut source)

                return (empty if not model.assocs and not model.functions and not model.objectives  #168 (line in Coconut source)
                    else some + showModel(model))  #169 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("extended" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_extended = _coconut_match_args[4]  #171 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[5]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, SatExtField):  #171 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is SatExtField and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, SatExtField, 'SatExtField', 1)  #171 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_model = _coconut_match_temp_5[0]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                extended = _coconut_match_set_name_extended  #171 (line in Coconut source)
                model = _coconut_match_set_name_model  #171 (line in Coconut source)

                return extended + showModel(model, True)  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #172 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("unknown" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_unknown = _coconut_match_args[1]  #172 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[5]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Unknown):  #172 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Unknown and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Unknown, 'Unknown', 1)  #172 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_7[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                unknown = _coconut_match_set_name_unknown  #172 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #172 (line in Coconut source)

                return f"{unknown}.\n  Reason: {reason}"  #172 (line in Coconut source)



        if _coconut_match_check_0 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_result', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




class ThmResult(_coconut.NamedTuple("ThmResult", [("result", 'SMTResult')])):  #175 (line in Coconut source)
    """
    newtype ThmResult = ThmResult SMTResult
    -- what prove gives: show says Q.E.D., or has a counter-example
    """  #179 (line in Coconut source)

    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('result',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        result: SMTResult  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)

    @_coconut_tco  #181 (line in Coconut source)
    def __show__(self) -> str:  #181 (line in Coconut source)
        return _coconut_tail_call_of(_shown_result)(  #181 (line in Coconut source)
            "Q.E.D.",  #182 (line in Coconut source)
            "Unknown",  #183 (line in Coconut source)
            "Falsifiable",  #184 (line in Coconut source)
            "Falsifiable. Counter-example:\n",  #185 (line in Coconut source)
            "Falsifiable in an extension field:\n",  #186 (line in Coconut source)
            self.result)  #187 (line in Coconut source)


    @_coconut_tco  #190 (line in Coconut source)
    def __repr__(self) -> str:  #190 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #190 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #190 (line in Coconut source)

class SatResult(_coconut.NamedTuple("SatResult", [("result", 'SMTResult')])):  #193 (line in Coconut source)
    """
    newtype SatResult = SatResult SMTResult
    """  #196 (line in Coconut source)

    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('result',)  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        result: SMTResult  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

    @_coconut_tco  #198 (line in Coconut source)
    def __show__(self) -> str:  #198 (line in Coconut source)
        return _coconut_tail_call_of(_shown_result)(  #198 (line in Coconut source)
            "Unsatisfiable",  #199 (line in Coconut source)
            "Unknown",  #200 (line in Coconut source)
            "Satisfiable",  #201 (line in Coconut source)
            "Satisfiable. Model:\n",  #202 (line in Coconut source)
            "Satisfiable in an extension field. Model:\n",  #203 (line in Coconut source)
            self.result)  #204 (line in Coconut source)


    @_coconut_tco  #207 (line in Coconut source)
    def __repr__(self) -> str:  #207 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #207 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #207 (line in Coconut source)

class SafeResult(_coconut.NamedTuple("SafeResult", [("place", '_coconut.typing.Optional[str]'), ("name", 'str'), ("result", 'SMTResult')])):  #210 (line in Coconut source)
    """
    newtype SafeResult = SafeResult (Maybe String, String, SMTResult)
    """  #213 (line in Coconut source)

    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('place', 'name', 'result')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        place: _coconut.typing.Optional[str]  #210 (line in Coconut source)
        name: str  #210 (line in Coconut source)
        result: SMTResult  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, name, result,) = _coconut.data_field_getters(3)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

    @_coconut_tco  #215 (line in Coconut source)
    def __show__(self) -> str:  #215 (line in Coconut source)
        _coconut_where_start_0 = f"{'' if self.place is None else f'{self.place}: '}{self.name}: "  #224 (line in Coconut source)

        return _coconut_tail_call_of(_shown_result)(  #216 (line in Coconut source)
            f"{_coconut_where_start_0}No violations detected",  #217 (line in Coconut source)
            f"{_coconut_where_start_0}Unknown",  #218 (line in Coconut source)
            f"{_coconut_where_start_0}Violated",  #219 (line in Coconut source)
            f"{_coconut_where_start_0}Violated. Model:\n",  #220 (line in Coconut source)
            f"{_coconut_where_start_0}Violated in an extension field:\n",  #221 (line in Coconut source)
            self.result)  #222 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def __repr__(self) -> str:  #226 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #226 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'name', 'result'))  #226 (line in Coconut source)

class AllSatResult(_coconut.NamedTuple("AllSatResult", [("results", 'T.Tuple[SMTResult, ...]'), ("limited", 'bool'), ("unknown", '_coconut.typing.Optional[str]')])):  #229 (line in Coconut source)
    """
    data AllSatResult
    -- all solutions, or as many as were asked for; or as were found before the solver didn't know
    """  #233 (line in Coconut source)

    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('results', 'limited', 'unknown')  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        results: T.Tuple[SMTResult, ...]  #229 (line in Coconut source)
        limited: bool  #229 (line in Coconut source)
        unknown: _coconut.typing.Optional[str]  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results, limited, unknown,) = _coconut.data_field_getters(3)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)

    def __show__(self) -> str:  #235 (line in Coconut source)
        _coconut_where_size_2 = len(self.results)  #248 (line in Coconut source)
        _coconut_where_warning_0 = "" if self.unknown is None else (  #249 (line in Coconut source)
            " (Search stopped since solver has returned unknown.)")  #250 (line in Coconut source)

        return "\n".join([*(  #236 (line in Coconut source)
                _shown_result("", "", f"{head}Satisfiable", head, head, x)  #238 (line in Coconut source)
                for i, x in enumerate(self.results) for head in [f"Solution #{i + 1}:\n",]), (  #239 (line in Coconut source)
                "Search stopped since model count request was reached." if self.limited  #242 (line in Coconut source)
                else "No solutions found." if _coconut_where_size_2 == 0  #243 (line in Coconut source)
                else f"This is the only solution.{_coconut_where_warning_0}" if _coconut_where_size_2 == 1  #244 (line in Coconut source)
                else f"Found {_coconut_where_size_2} different solutions.{_coconut_where_warning_0}")])  #245 (line in Coconut source)


    @_coconut_tco  #253 (line in Coconut source)
    def __repr__(self) -> str:  #253 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #253 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results', 'limited', 'unknown'))  #253 (line in Coconut source)

class _coconut_union_OptimizeResult(_coconut.union_base):  #256 (line in Coconut source)
    """
    data OptimizeResult = LexicographicResult SMTResult
                        | ParetoResult (Bool, [SMTResult])
                        | IndependentResult [(String, SMTResult)]
    """  #261 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    if TYPE_CHECKING:  #256 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LexicographicResult], _coconut.typing.Type[ParetoResult], _coconut.typing.Type[IndependentResult]], ...]]'  #256 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OptimizeResult]]'  #256 (line in Coconut source)
    else:  #256 (line in Coconut source)
        _coconut_union_variants = ('LexicographicResult', 'ParetoResult', 'IndependentResult')  #256 (line in Coconut source)

    if TYPE_CHECKING:  #267 (line in Coconut source)
        @_coconut_tco  #267 (line in Coconut source)
        def __show__(self: OptimizeResult) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #267 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #267 (line in Coconut source)
                if _coconut.isinstance(self, LexicographicResult) or _coconut.isinstance(self, IndependentResult) or _coconut.isinstance(self, ParetoResult):  #267 (line in Coconut source)
                    pass  #267 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #267 (line in Coconut source)
            if _coconut.isinstance(self, LexicographicResult):  #269 (line in Coconut source)
                result = self.result  #269 (line in Coconut source)
                return _shown_optimal("", result)  #269 (line in Coconut source)
            if _coconut.isinstance(self, IndependentResult):  #270 (line in Coconut source)
                _coconut_case_results_0 = self.results  #270 (line in Coconut source)
                return "\n".join(  #270 (line in Coconut source)
                    [_shown_optimal(f"Objective {show(name)}: ", x) for name, x in _coconut_case_results_0]  #271 (line in Coconut source)
                    ) or "There are no objectives to display models for."  #272 (line in Coconut source)
            if _coconut.isinstance(self, ParetoResult) and _coconut.isinstance(self.limited, _coconut.bool) and self.limited is False and _coconut.isinstance(self.results, _coconut.abc.Sequence) and not _coconut.isinstance(self.results, (_coconut.str, _coconut.bytes)) and _coconut.len(self.results) == 1 and _coconut.bool():  #273 (line in Coconut source)
                only = self.results[0]  # pyright: ignore[reportGeneralTypeIssues]  #273 (line in Coconut source)
                return _shown_optimal(  #273 (line in Coconut source)
                    "Unique pareto front: ", only)  #274 (line in Coconut source)
            if _coconut.isinstance(self, ParetoResult):  #276 (line in Coconut source)
                limited = self.limited  #276 (line in Coconut source)
                _coconut_case_results_1 = self.results  #277 (line in Coconut source)
                return ("\n".join(  #277 (line in Coconut source)
                        [_shown_optimal(f"Pareto front #{i + 1}: ", x)  #278 (line in Coconut source)
                        for i, x in enumerate(_coconut_case_results_1)])  #279 (line in Coconut source)
                    or "There are no pareto optimal values to display models for."  #281 (line in Coconut source)
                    ) + (  #282 (line in Coconut source)
                    "\n*** Note: Pareto-front extraction was terminated as requested by the user."  #283 (line in Coconut source)
                    + "\n***       There might be many other results!"  #284 (line in Coconut source)
                    if limited else "")  #285 (line in Coconut source)

            raise _coconut.NotImplementedError  #267 (line in Coconut source)
    else:  #267 (line in Coconut source)
        @_coconut_tco  #267 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #267 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #267 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #267 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #267 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
            if not _coconut_match_check_1:  #269 (line in Coconut source)
                if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #269 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, LexicographicResult):  #269 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is LexicographicResult and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, LexicographicResult, 'LexicographicResult', 1)  #269 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #269 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_9[0]  #269 (line in Coconut source)
                            if not _coconut_match_kwargs:  #269 (line in Coconut source)
                                _coconut_match_check_1 = True  #269 (line in Coconut source)
                if _coconut_match_check_1:  #269 (line in Coconut source)
                    result = _coconut_match_set_name_result  #269 (line in Coconut source)

                    return _coconut_tail_call_of(_shown_optimal)("", result)  #269 (line in Coconut source)

            if not _coconut_match_check_1:  #270 (line in Coconut source)
                if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #270 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, IndependentResult):  #270 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is IndependentResult and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, IndependentResult, 'IndependentResult', 1)  #270 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #270 (line in Coconut source)
                            _coconut_match_set_name_results = _coconut_match_temp_11[0]  #270 (line in Coconut source)
                            if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                _coconut_match_check_1 = True  #270 (line in Coconut source)
                if _coconut_match_check_1:  #270 (line in Coconut source)
                    results = _coconut_match_set_name_results  #270 (line in Coconut source)

                    return "\n".join(  #270 (line in Coconut source)
                        [_shown_optimal(f"Objective {show(name)}: ", x) for name, x in results]  #271 (line in Coconut source)
                        ) or "There are no objectives to display models for."  #272 (line in Coconut source)

            if not _coconut_match_check_1:  #273 (line in Coconut source)
                if not TYPE_CHECKING:  #273 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], ParetoResult)) if _coconut_match_args_len == 1 else False  #273 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #273 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[0]  #273 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, ParetoResult)):  #273 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ParetoResult and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, ParetoResult, 'ParetoResult', 2)  #273 (line in Coconut source)
                            if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] is False):  #273 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_temp_13[1]  #273 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #273 (line in Coconut source)
                                    _coconut_match_set_name_only = _coconut_match_temp_14[0]  #273 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #273 (line in Coconut source)
                                        _coconut_match_check_1 = True  #273 (line in Coconut source)
                    if _coconut_match_check_1:  #273 (line in Coconut source)
                        only = _coconut_match_set_name_only  #273 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #273 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ParetoResult(False, (only,)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #273 (line in Coconut source)

                        return _coconut_tail_call_of(_shown_optimal)(  #273 (line in Coconut source)
                            "Unique pareto front: ", only)  #274 (line in Coconut source)

            if not _coconut_match_check_1:  #276 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #277 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #276 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[0]  #276 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, ParetoResult)):  #276 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is ParetoResult and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, ParetoResult, 'ParetoResult', 2)  #276 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #276 (line in Coconut source)
                                _coconut_match_set_name_limited = _coconut_match_temp_16[0]  #276 (line in Coconut source)
                                _coconut_match_set_name_results = _coconut_match_temp_16[1]  #276 (line in Coconut source)
                                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                                    _coconut_match_check_1 = True  #276 (line in Coconut source)
                    if _coconut_match_check_1:  #276 (line in Coconut source)
                        limited = _coconut_match_set_name_limited  #276 (line in Coconut source)
                        results = _coconut_match_set_name_results  #276 (line in Coconut source)

                        return ("\n".join(  #277 (line in Coconut source)
                                [_shown_optimal(f"Pareto front #{i + 1}: ", x)  #278 (line in Coconut source)
                                for i, x in enumerate(results)])  #279 (line in Coconut source)
                            or "There are no pareto optimal values to display models for."  #281 (line in Coconut source)
                            ) + (  #282 (line in Coconut source)
                            "\n*** Note: Pareto-front extraction was terminated as requested by the user."  #283 (line in Coconut source)
                            + "\n***       There might be many other results!"  #284 (line in Coconut source)
                            if limited else "")  #285 (line in Coconut source)


            if _coconut_match_check_1 is False:  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)




    @_coconut_tco  #288 (line in Coconut source)
    def __repr__(self: OptimizeResult) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #288 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #256 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OptimizeResult = _coconut.class_named(_coconut_py_str('OptimizeResult'))(_coconut_union_OptimizeResult)  #256 (line in Coconut source)
class LexicographicResult(_coconut_union_OptimizeResult, _coconut.NamedTuple("LexicographicResult", [("result", 'SMTResult')]), _coconut.union_variant):  #262 (line in Coconut source)
    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ('result',)  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        result: SMTResult  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #262 (line in Coconut source)
class ParetoResult(_coconut_union_OptimizeResult, _coconut.NamedTuple("ParetoResult", [("limited", 'bool'), ("results", 'T.Tuple[SMTResult, ...]')]), _coconut.union_variant):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('limited', 'results')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        limited: bool  #263 (line in Coconut source)
        results: T.Tuple[SMTResult, ...]  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limited, results,) = _coconut.data_field_getters(2)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limited', 'results'))  #263 (line in Coconut source)
class IndependentResult(_coconut_union_OptimizeResult, _coconut.NamedTuple("IndependentResult", [("results", 'T.Tuple[(_coconut.typing.Tuple[str, SMTResult]), ...]')]), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('results',)  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        results: T.Tuple[(_coconut.typing.Tuple[str, SMTResult]), ...]  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results,) = _coconut.data_field_getters(1)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results',))  #264 (line in Coconut source)

if TYPE_CHECKING:  #256 (line in Coconut source)
    OptimizeResult: _coconut.typing.TypeAlias = LexicographicResult | ParetoResult | IndependentResult  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    _coconut_union_OptimizeResult.__union_variants__ = (LexicographicResult, ParetoResult, IndependentResult)  #256 (line in Coconut source)
    _coconut_union_OptimizeResult.__union__ = _coconut_union_OptimizeResult  #256 (line in Coconut source)
    OptimizeResult = _coconut_union_OptimizeResult  #256 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def _shown_optimal(start: str, result: SMTResult) -> str:  #291 (line in Coconut source)
    return _coconut_tail_call_of(_shown_result)(  #291 (line in Coconut source)
        f"{start}Unsatisfiable.",  #292 (line in Coconut source)
        f"{start}Unknown.",  #293 (line in Coconut source)
        f"{start}Optimal with no assignments.",  #294 (line in Coconut source)
        f"{start}Optimal model:\n",  #295 (line in Coconut source)
        f"{start}Optimal in an extension field:\n",  #296 (line in Coconut source)
        result)  #297 (line in Coconut source)


# Finding out:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_optimal)  #291 (line in Coconut source)


def modelOf(  #304 (line in Coconut source)
    state: State,  #305 (line in Coconut source)
    model: Model,  #306 (line in Coconut source)
    best: T.Tuple[(_coconut.typing.Tuple[str, Kind, Optimum]), ...]=()  #307 (line in Coconut source)
    ) -> SMTModel:  #308 (line in Coconut source)
    """A solution of a problem."""  #309 (line in Coconut source)
    everything = state.everything()  #310 (line in Coconut source)
    used = [  #311 (line in Coconut source)
        (name, KFunction(args, result)) for name, args, result in dict.fromkeys(  #312 (line in Coconut source)
            (x.info for x in everything if x.op == "app"))]  #313 (line in Coconut source)
    return SMTModel(  #316 (line in Coconut source)
        best, (  #317 (line in Coconut source)
            *((name, x.kind, model.value(x)) for name, x in state.inputs),  #319 (line in Coconut source)
            *((x.info, x.kind, model.value(x)) for x in everything if x.op == "label")),  #320 (line in Coconut source)
        tuple(  #322 (line in Coconut source)
            ((name, kind, ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := model.functions.get((name, kind.args, kind.result))) else ArrayModel(  #323 (line in Coconut source)
                (), _nothing_known(model, kind.result)) if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else  #324 (line in Coconut source)
            ArrayModel(  #323 (line in Coconut source)
                (), _nothing_known(model, kind.result)) if  #324 (line in Coconut source)
            (__coconut_none_coalesce_0__ := model.functions.get((name, kind.args, kind.result))) is None else __coconut_none_coalesce_0__))  #323 (line in Coconut source)
            for name, kind in used)),  #326 (line in Coconut source)
        frozenset((name for name, _ in state.inputs if state.config.isNonModelVar(name))))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modelOf)  #304 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _nothing_known(model: Model, kind: Kind) -> T.Any:  #332 (line in Coconut source)
    return _coconut_tail_call_of(model.value)(  #332 (line in Coconut source)
        variable(kind, "nothing!"))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_known)  #332 (line in Coconut source)


def resultOf(state: State, answer: str) -> SMTResult:  #337 (line in Coconut source)
    return (Satisfiable(modelOf(state, state.model())) if answer == "sat"  #338 (line in Coconut source)
        else Unsatisfiable(coreOf(state) if state.named else None) if answer == "unsat"  #339 (line in Coconut source)
        else Unknown(state.started().reasonUnknown()))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultOf)  #337 (line in Coconut source)


def coreOf(state: State) -> T.Tuple[str, ...]:  #344 (line in Coconut source)
    """The names of constraints that can't all be true."""  #345 (line in Coconut source)
    blamed = set(_coconut.map(id, state.started().blamed))  #346 (line in Coconut source)
    return tuple((name for name, x in state.named if id(x) in blamed))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coreOf)  #344 (line in Coconut source)


def _described(config: SMTConfig, goal: Goal) -> (_coconut.typing.Tuple[State, SBool]):  #350 (line in Coconut source)
    """What a goal says, and what it wants to be true."""  #351 (line in Coconut source)
    state = State(config)  #352 (line in Coconut source)
    return (state, unIO(runSymbolic(state, problem(goal))))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #350 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def satWith(config: SMTConfig, goal: Goal) -> IO[SatResult]:  #356 (line in Coconut source)
    """
    satWith :: Satisfiable a => SMTConfig -> a -> IO SatResult
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_sat, config, goal))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satWith)  #356 (line in Coconut source)


def _sat(config: SMTConfig, goal: Goal) -> SatResult:  #363 (line in Coconut source)
    state, wanted = _described(config, goal)  #364 (line in Coconut source)
    state.require(wanted)  #365 (line in Coconut source)
    return SatResult(resultOf(state, state.check()))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sat)  #363 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def sat(goal: Goal) -> IO[SatResult]:  #369 (line in Coconut source)
    """
    sat :: Satisfiable a => a -> IO SatResult
    -- values that make something true
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(satWith)(defaultSMTCfg, goal)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sat)  #369 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def proveWith(config: SMTConfig, goal: Goal) -> IO[ThmResult]:  #377 (line in Coconut source)
    """
    proveWith :: Provable a => SMTConfig -> a -> IO ThmResult
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_prove, config, goal))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proveWith)  #377 (line in Coconut source)


def _prove(config: SMTConfig, goal: Goal) -> ThmResult:  #384 (line in Coconut source)
    state, wanted = _described(config, goal)  #385 (line in Coconut source)
    state.require(~wanted)  #386 (line in Coconut source)
    return ThmResult(resultOf(state, state.check()))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prove)  #384 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def prove(goal: Goal) -> IO[ThmResult]:  #390 (line in Coconut source)
    """
    prove :: Provable a => a -> IO ThmResult
    -- whether something is always true, or values for which it isn't
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(proveWith)(defaultSMTCfg, goal)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prove)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def isTheoremWith(config: SMTConfig, goal: Goal) -> IO[bool]:  #398 (line in Coconut source)
    """
    isTheoremWith :: Provable a => SMTConfig -> a -> IO Bool
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(proveWith(config, goal).__fmap__)(lambda found: not _certainly(found.result))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTheoremWith)  #398 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def isTheorem(goal: Goal) -> IO[bool]:  #405 (line in Coconut source)
    """
    isTheorem :: Provable a => a -> IO Bool
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(isTheoremWith)(defaultSMTCfg, goal)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTheorem)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def isSatisfiableWith(config: SMTConfig, goal: Goal) -> IO[bool]:  #412 (line in Coconut source)
    """
    isSatisfiableWith :: Satisfiable a => SMTConfig -> a -> IO Bool
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(satWith(config, goal).__fmap__)(lambda found: _certainly(found.result))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSatisfiableWith)  #412 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def isSatisfiable(goal: Goal) -> IO[bool]:  #419 (line in Coconut source)
    """
    isSatisfiable :: Satisfiable a => a -> IO Bool
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(isSatisfiableWith)(defaultSMTCfg, goal)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSatisfiable)  #419 (line in Coconut source)


if TYPE_CHECKING:  #426 (line in Coconut source)
    @_coconut_tco  #426 (line in Coconut source)
    def _certainly(result: SMTResult) -> bool:  #426 (line in Coconut source)
        """Whether there's a solution, which is an error if the solver doesn't know."""  #426 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #426 (line in Coconut source)
            if _coconut.isinstance(result, Unsatisfiable) or _coconut.isinstance(result, Satisfiable) or _coconut.isinstance(result, SatExtField) or _coconut.isinstance(result, Unknown):  #426 (line in Coconut source)
                pass  #426 (line in Coconut source)
            else:  #426 (line in Coconut source)
                _coconut.match_must_be_total(result)  #426 (line in Coconut source)
        if _coconut.isinstance(result, Unsatisfiable):  #429 (line in Coconut source)
            return False  #429 (line in Coconut source)
        if (_coconut.isinstance(result, Satisfiable) or _coconut.isinstance(result, SatExtField)):  #430 (line in Coconut source)
            return True  #430 (line in Coconut source)
        if _coconut.isinstance(result, Unknown):  #431 (line in Coconut source)
            reason = result.reason  #431 (line in Coconut source)
            return error(f"the solver doesn't know: {reason}")  #431 (line in Coconut source)


        raise _coconut.NotImplementedError  #426 (line in Coconut source)
else:  #426 (line in Coconut source)
    @_coconut_tco  #426 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'SMTResult', "return": 'bool'})  #426 (line in Coconut source)
    def _certainly(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #426 (line in Coconut source)
        """Whether there's a solution, which is an error if the solver doesn't know."""  #426 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #426 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #426 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #426 (line in Coconut source)
        if not _coconut_match_check_2:  #429 (line in Coconut source)
            if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Unsatisfiable):  #429 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Unsatisfiable and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Unsatisfiable, 'Unsatisfiable', 1)  #429 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #429 (line in Coconut source)
                        if not _coconut_match_kwargs:  #429 (line in Coconut source)
                            _coconut_match_check_2 = True  #429 (line in Coconut source)
            if _coconut_match_check_2:  #429 (line in Coconut source)

                return False  #429 (line in Coconut source)

        if not _coconut_match_check_2:  #430 (line in Coconut source)
            if _coconut_match_args_len == 1:  #430 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #430 (line in Coconut source)
                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                    _coconut_match_check_2 = True  #430 (line in Coconut source)
            if _coconut_match_check_2:  #430 (line in Coconut source)
                _coconut_match_check_2 = False  #430 (line in Coconut source)
                if not _coconut_match_check_2:  #430 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Satisfiable):  #430 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Satisfiable and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Satisfiable, 'Satisfiable', 1)  #430 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #430 (line in Coconut source)
                            _coconut_match_check_2 = True  #430 (line in Coconut source)

                if not _coconut_match_check_2:  #430 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19  #430 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, SatExtField):  #430 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is SatExtField and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, SatExtField, 'SatExtField', 1)  #430 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #430 (line in Coconut source)
                            _coconut_match_check_2 = True  #430 (line in Coconut source)

            if _coconut_match_check_2:  #430 (line in Coconut source)

                return True  #430 (line in Coconut source)

        if not _coconut_match_check_2:  #431 (line in Coconut source)
            if _coconut_match_args_len == 1:  #431 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #431 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Unknown):  #431 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Unknown and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, Unknown, 'Unknown', 1)  #431 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #431 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_24[0]  #431 (line in Coconut source)
                        if not _coconut_match_kwargs:  #431 (line in Coconut source)
                            _coconut_match_check_2 = True  #431 (line in Coconut source)
            if _coconut_match_check_2:  #431 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #431 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"the solver doesn't know: {reason}")  #431 (line in Coconut source)



        if _coconut_match_check_2 is False:  #426 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _certainly', _coconut_match_args, _coconut_match_kwargs)  #426 (line in Coconut source)




@_coconut_tco  #434 (line in Coconut source)
def isVacuousProofWith(config: SMTConfig, goal: Goal) -> IO[bool]:  #434 (line in Coconut source)
    """
    isVacuousProofWith :: Provable a => SMTConfig -> a -> IO Bool
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _described(config, goal)[0].check() == "unsat")  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isVacuousProofWith)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def isVacuousProof(goal: Goal) -> IO[bool]:  #441 (line in Coconut source)
    """
    isVacuousProof :: Provable a => a -> IO Bool
    -- whether something can only be proved because its constraints can't be true
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(isVacuousProofWith)(defaultSMTCfg, goal)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isVacuousProof)  #441 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def allSatWith(config: SMTConfig, goal: Goal) -> IO[AllSatResult]:  #449 (line in Coconut source)
    """
    allSatWith :: Satisfiable a => SMTConfig -> a -> IO AllSatResult
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_all_sat, config, goal))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allSatWith)  #449 (line in Coconut source)


def _all_sat(config: SMTConfig, goal: Goal) -> AllSatResult:  #456 (line in Coconut source)
    state, wanted = _described(config, goal)  #457 (line in Coconut source)
    state.require(wanted)  #458 (line in Coconut source)
    results: T.List[SMTResult] = []  #459 (line in Coconut source)
    limit = config.allSatMaxModelCount  #460 (line in Coconut source)
    while (limit is None or len(results) < limit) and state.check() == "sat":  #461 (line in Coconut source)
        results.append(resultOf(state, "sat"))  # NOQA (only used here)  #462 (line in Coconut source)
        state.require(another(state, state.model()))  #463 (line in Coconut source)
    reason = state.started().reasonUnknown()  #464 (line in Coconut source)
    return AllSatResult(  #465 (line in Coconut source)
        tuple(results), limit is not None and len(results) >= limit, reason or None)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_sat)  #456 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def another(state: State, model: Model) -> SBool:  #470 (line in Coconut source)
    """That a solution differs from this one, in a variable that's shown or a function."""  #471 (line in Coconut source)
    different = [  #472 (line in Coconut source)
        ~sameAs(x, literalOf(x.kind, model.value(x))) for name, x in state.inputs  #473 (line in Coconut source)
        if not state.config.isNonModelVar(name)]  #474 (line in Coconut source)
    functions = dict.fromkeys((x.info for x in state.everything() if x.op == "app"))  #476 (line in Coconut source)
    return _coconut_tail_call_of(sOr)([  #477 (line in Coconut source)
        *different, *(  #478 (line in Coconut source)
            _differs(info, table) for info in functions  #480 (line in Coconut source)
            for table in [model.functions.get(info),] if table is not None)])  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(another)  #470 (line in Coconut source)


def _differs(info: T.Any, table: ArrayModel) -> SBool:  #486 (line in Coconut source)
    """That a function isn't the same as one in a solution, for some arguments."""  #487 (line in Coconut source)
    name, kinds, result = info  #488 (line in Coconut source)
    args = tuple(  #489 (line in Coconut source)
        (variable(kind, f"elsewhere!{name}!{i}!{id(table)}")  #490 (line in Coconut source)
        for i, kind in enumerate(kinds)))  #491 (line in Coconut source)
    known = reduce(  #493 (line in Coconut source)
        lambda rest, item: ite(  #494 (line in Coconut source)
            sAnd((sameAs(x, literalOf(x.kind, y)) for x, y in zip(args, item[0]))),  #495 (line in Coconut source)
            literalOf(result, item[1]),  #496 (line in Coconut source)
            rest),  #497 (line in Coconut source)
        table.assocs[::-1],  #499 (line in Coconut source)
        literalOf(result, table.default))  #500 (line in Coconut source)
    return ~sameAs(make("app", info, args, result), known)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_differs)  #486 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def allSat(goal: Goal) -> IO[AllSatResult]:  #505 (line in Coconut source)
    """
    allSat :: Satisfiable a => a -> IO AllSatResult
    -- all solutions, which can take forever if there are infinitely many: set the config's
    --  allSatMaxModelCount for only some of them
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(allSatWith)(defaultSMTCfg, goal)  #511 (line in Coconut source)


# Whether anything goes wrong:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allSat)  #505 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def safeWith(config: SMTConfig, goal: Goal) -> IO[T.List[SafeResult]]:  #517 (line in Coconut source)
    """
    safeWith :: SExecutable IO a => SMTConfig -> a -> IO [SafeResult]
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_safe, config, goal))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeWith)  #517 (line in Coconut source)


def _safe(config: SMTConfig, goal: Goal) -> T.List[SafeResult]:  #524 (line in Coconut source)
    state, wanted = _result_of(config, goal)  #525 (line in Coconut source)
    found = reached([*state.everything(), *wanted])  #526 (line in Coconut source)

    def violated(x: SBV[T.Any], when: SBool) -> SafeResult:  #528 (line in Coconut source)
        state.push()  #529 (line in Coconut source)
        state.require(when & ~x.args[0])  #530 (line in Coconut source)
        result = resultOf(state, state.check())  #531 (line in Coconut source)
        state.pop()  # NOQA (a state of the solver)  #532 (line in Coconut source)
        return SafeResult(x.info[1], x.info[0], result)  #533 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(violated, None, lambda: {"SBV": lambda: SBV, "T": lambda: T, "SBool": lambda: SBool, "SafeResult": lambda: SafeResult})  #528 (line in Coconut source)


    return [violated(x, when) for x, when in found if x.op == "assert"]  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_safe)  #524 (line in Coconut source)


def _result_of(config: SMTConfig, goal: Goal) -> (_coconut.typing.Tuple[State, T.List[SBV[T.Any]]]):  #538 (line in Coconut source)
    """What a function or description gives, which needn't be a condition here."""  #539 (line in Coconut source)
    kept: T.List[SBV[T.Any]] = []  #540 (line in Coconut source)

    def keep(x: T.Any) -> SBool:  #542 (line in Coconut source)
        kept.extend([x,] if (isinstance)(x, SBV) else x if (_coconut.isinstance)(x, (list, tuple)) else [])  # NOQA (only used here)  #543 (line in Coconut source)
        return TRUE  #544 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(keep, None, lambda: {"T": lambda: T, "SBool": lambda: SBool})  #542 (line in Coconut source)


    state = State(config)  #546 (line in Coconut source)
    unIO(runSymbolic(state, described(goal).__fmap__(keep)))  #547 (line in Coconut source)
    return (state, kept)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_of)  #538 (line in Coconut source)


def reached(xs: _coconut.typing.Iterable[SBV[T.Any]]) -> T.List[(_coconut.typing.Tuple[SBV[T.Any], SBool])]:  #551 (line in Coconut source)
    """
    Everything that some values are made of, with when it matters: what's only in a branch of
    an ite doesn't if the other one is taken.
    """  #555 (line in Coconut source)
    everything = inOrder(xs)  #556 (line in Coconut source)
    when: T.Dict[SBV[T.Any], SBool] = {x: TRUE for x in xs}  #557 (line in Coconut source)

    def visit(x: SBV[T.Any]) -> None:  #559 (line in Coconut source)
        now = (FALSE if (__coconut_none_coalesce_1__ := when.get(x)) is None else __coconut_none_coalesce_1__)  #560 (line in Coconut source)
        conditions = (  #561 (line in Coconut source)
            [now, now & x.args[0], now & ~x.args[0]]  #562 (line in Coconut source)
            if x.op == "ite"  #563 (line in Coconut source)
            else [now for _ in x.args])  #564 (line in Coconut source)
        when.update(((y, ((FALSE if (__coconut_none_coalesce_2__ := when.get(y)) is None else __coconut_none_coalesce_2__)) | test) for y, test in zip(x.args, conditions)))  # NOQA (only used here)  #566 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"SBV": lambda: SBV, "T": lambda: T})  #559 (line in Coconut source)


    (  #570 (line in Coconut source)
        (consume)(  #574 (line in Coconut source)
        (map)(visit,  #573 (line in Coconut source)
        (reversed)(everything))))  #572 (line in Coconut source)
    return [(x, when[x]) for x in everything]  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reached)  #551 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def safe(goal: Goal) -> IO[T.List[SafeResult]]:  #579 (line in Coconut source)
    """
    safe :: SExecutable IO a => a -> IO [SafeResult]
    -- whether anything that sAssert says can be wrong
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(safeWith)(defaultSMTCfg, goal)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe)  #579 (line in Coconut source)


def isSafe(x: SafeResult) -> bool:  #587 (line in Coconut source)
    """
    isSafe :: SafeResult -> Bool
    """  #590 (line in Coconut source)
    return (_coconut.isinstance)(x.result, Unsatisfiable)  #591 (line in Coconut source)


# The best solutions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSafe)  #587 (line in Coconut source)


class _coconut_union_OptimizeStyle(_coconut.union_base):  #597 (line in Coconut source)
    """
    data OptimizeStyle = Lexicographic | Independent | Pareto (Maybe Int)
    -- each objective as well as possible without making one before it worse; each by itself; or
    --  all solutions in which no objective can be better unless another one is worse, or some of
    --  them
    """  #603 (line in Coconut source)
    __slots__ = ()  #597 (line in Coconut source)
    if TYPE_CHECKING:  #597 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Lexicographic], _coconut.typing.Type[Independent], _coconut.typing.Type[Pareto]], ...]]'  #597 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OptimizeStyle]]'  #597 (line in Coconut source)
    else:  #597 (line in Coconut source)
        _coconut_union_variants = ('Lexicographic', 'Independent', 'Pareto')  #597 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OptimizeStyle = _coconut.class_named(_coconut_py_str('OptimizeStyle'))(_coconut_union_OptimizeStyle)  #597 (line in Coconut source)
class Lexicographic(_coconut_union_OptimizeStyle, _coconut.collections.namedtuple("Lexicographic", ()), _coconut.union_variant):  #604 (line in Coconut source)
    __slots__ = ()  #604 (line in Coconut source)
    _coconut_is_data = True  #604 (line in Coconut source)
    __match_args__ = ()  #604 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #604 (line in Coconut source)
    def __eq__(self, other):  #604 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #604 (line in Coconut source)
    def __hash__(self):  #604 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #604 (line in Coconut source)
    if not TYPE_CHECKING:  #604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #604 (line in Coconut source)

class Independent(_coconut_union_OptimizeStyle, _coconut.collections.namedtuple("Independent", ()), _coconut.union_variant):  #605 (line in Coconut source)
    __slots__ = ()  #605 (line in Coconut source)
    _coconut_is_data = True  #605 (line in Coconut source)
    __match_args__ = ()  #605 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #605 (line in Coconut source)
    def __eq__(self, other):  #605 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #605 (line in Coconut source)
    def __hash__(self):  #605 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #605 (line in Coconut source)
    if not TYPE_CHECKING:  #605 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #605 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #605 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #605 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #605 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #605 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #605 (line in Coconut source)

class Pareto(_coconut_union_OptimizeStyle, _coconut.NamedTuple("Pareto", [("limit", 'Maybe[int]')]), _coconut.union_variant):  #606 (line in Coconut source)
    __slots__ = ()  #606 (line in Coconut source)
    _coconut_is_data = True  #606 (line in Coconut source)
    __match_args__ = ('limit',)  #606 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #606 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #606 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #606 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #606 (line in Coconut source)
    def __eq__(self, other):  #606 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #606 (line in Coconut source)
    def __hash__(self):  #606 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #606 (line in Coconut source)
    if not TYPE_CHECKING:  #606 (line in Coconut source)
        limit: Maybe[int]  #606 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #606 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #606 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #606 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #606 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #606 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #606 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #606 (line in Coconut source)
    def __new__(cls, limit: Maybe[int]=nothing):  #606 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (limit,))  #606 (line in Coconut source)
    if not TYPE_CHECKING:  #606 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #606 (line in Coconut source)
        _field_defaults = {"limit": __new__.__defaults__[0]}  #606 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #606 (line in Coconut source)


if TYPE_CHECKING:  #597 (line in Coconut source)
    OptimizeStyle: _coconut.typing.TypeAlias = Lexicographic | Independent | Pareto  #597 (line in Coconut source)
else:  #597 (line in Coconut source)
    _coconut_union_OptimizeStyle.__union_variants__ = (Lexicographic, Independent, Pareto)  #597 (line in Coconut source)
    _coconut_union_OptimizeStyle.__union__ = _coconut_union_OptimizeStyle  #597 (line in Coconut source)
    OptimizeStyle = _coconut_union_OptimizeStyle  #597 (line in Coconut source)

@_coconut_tco  #609 (line in Coconut source)
def optimizeWith(  #609 (line in Coconut source)
    config: SMTConfig,  #610 (line in Coconut source)
    style: OptimizeStyle,  #611 (line in Coconut source)
    goal: Goal  #612 (line in Coconut source)
    ) -> IO[OptimizeResult]:  #613 (line in Coconut source)
    """
    optimizeWith :: Satisfiable a => SMTConfig -> OptimizeStyle -> a -> IO OptimizeResult
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_optimize, config, style, goal))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optimizeWith)  #609 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def optimize(style: OptimizeStyle, goal: Goal) -> IO[OptimizeResult]:  #620 (line in Coconut source)
    """
    optimize :: Satisfiable a => OptimizeStyle -> a -> IO OptimizeResult
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(optimizeWith)(defaultSMTCfg, style, goal)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optimize)  #620 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def _optimize(config: SMTConfig, style: OptimizeStyle, goal: Goal) -> OptimizeResult:  #627 (line in Coconut source)
    state, wanted = _described(config, goal)  #628 (line in Coconut source)
    state.require(wanted)  #629 (line in Coconut source)
    consume((state.require(x) for _, x in state.named))  #630 (line in Coconut source)
    if not state.objectives:  #631 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #632 (line in Coconut source)
            "optimize: there's nothing to optimize, which minimize and maximize say")  #633 (line in Coconut source)
    return _coconut_tail_call_of(_optimized)(style, state)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optimize)  #627 (line in Coconut source)


if TYPE_CHECKING:  #638 (line in Coconut source)
    @_coconut_tco  #638 (line in Coconut source)
    def _optimized(style: OptimizeStyle, state: State) -> OptimizeResult:  #638 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #638 (line in Coconut source)
            if _coconut.isinstance(style, Lexicographic) or _coconut.isinstance(style, Independent) or _coconut.isinstance(style, Pareto):  #638 (line in Coconut source)
                pass  #638 (line in Coconut source)
            else:  #638 (line in Coconut source)
                _coconut.match_must_be_total(style)  #638 (line in Coconut source)
        if _coconut.isinstance(style, Lexicographic):  #640 (line in Coconut source)
            return LexicographicResult(  #640 (line in Coconut source)
                _or_unknown(_lexicographic, state))  #641 (line in Coconut source)
        if _coconut.isinstance(style, Independent):  #643 (line in Coconut source)
            return IndependentResult(_independent(state))  #643 (line in Coconut source)
        if _coconut.isinstance(style, Pareto):  #644 (line in Coconut source)
            limit = style.limit  #644 (line in Coconut source)
            return _pareto(state, maybe_int(limit))  #644 (line in Coconut source)


        raise _coconut.NotImplementedError  #638 (line in Coconut source)
else:  #638 (line in Coconut source)
    @_coconut_tco  #638 (line in Coconut source)
    @_coconut_match_params('1 style, state', {"style": 'OptimizeStyle', "state": 'State', "return": 'OptimizeResult'})  #638 (line in Coconut source)
    def _optimized(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #638 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #638 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #638 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #638 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #638 (line in Coconut source)
        if not _coconut_match_check_3:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #640 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #640 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Lexicographic):  #640 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Lexicographic and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, Lexicographic, 'Lexicographic', 0)  #640 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_26  #640 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #640 (line in Coconut source)
                        if not _coconut_match_kwargs:  #640 (line in Coconut source)
                            _coconut_match_check_3 = True  #640 (line in Coconut source)
            if _coconut_match_check_3:  #640 (line in Coconut source)
                state = _coconut_match_set_name_state  #640 (line in Coconut source)

                return LexicographicResult(  #640 (line in Coconut source)
                    _or_unknown(_lexicographic, state))  #641 (line in Coconut source)

        if not _coconut_match_check_3:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #643 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #643 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #643 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Independent):  #643 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Independent and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, Independent, 'Independent', 0)  #643 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_29  #643 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #643 (line in Coconut source)
                        if not _coconut_match_kwargs:  #643 (line in Coconut source)
                            _coconut_match_check_3 = True  #643 (line in Coconut source)
            if _coconut_match_check_3:  #643 (line in Coconut source)
                state = _coconut_match_set_name_state  #643 (line in Coconut source)

                return IndependentResult(_independent(state))  #643 (line in Coconut source)

        if not _coconut_match_check_3:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #644 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #644 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Pareto):  #644 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Pareto and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Pareto, 'Pareto', 1)  #644 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_32  #644 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #644 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_33[0]  #644 (line in Coconut source)
                        if not _coconut_match_kwargs:  #644 (line in Coconut source)
                            _coconut_match_check_3 = True  #644 (line in Coconut source)
            if _coconut_match_check_3:  #644 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #644 (line in Coconut source)
                state = _coconut_match_set_name_state  #644 (line in Coconut source)

                return _coconut_tail_call_of(_pareto)(state, maybe_int(limit))  #644 (line in Coconut source)



        if _coconut_match_check_3 is False:  #638 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _optimized', _coconut_match_args, _coconut_match_kwargs)  #638 (line in Coconut source)




if TYPE_CHECKING:  #647 (line in Coconut source)
    def maybe_int(x: Maybe[int]) -> _coconut.typing.Optional[int]:  #647 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #647 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #647 (line in Coconut source)
                pass  #647 (line in Coconut source)
            else:  #647 (line in Coconut source)
                _coconut.match_must_be_total(x)  #647 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #649 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #650 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #649 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #649 (line in Coconut source)
            return n  #649 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #650 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #650 (line in Coconut source)
            return None  #650 (line in Coconut source)


        raise _coconut.NotImplementedError  #647 (line in Coconut source)
else:  #647 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Maybe[int]', "return": '_coconut.typing.Optional[int]'})  #647 (line in Coconut source)
    def maybe_int(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #647 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #647 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #647 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #647 (line in Coconut source)
        if not _coconut_match_check_4:  #649 (line in Coconut source)
            if _coconut_match_args_len == 1:  #649 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #649 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #649 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut_matched_fields  #649 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #649 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_35[0]  #649 (line in Coconut source)
                        if not _coconut_match_kwargs:  #649 (line in Coconut source)
                            _coconut_match_check_4 = True  #649 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #649 (line in Coconut source)
                        _coconut_match_check_4 = None  #649 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, Just, 'Just', 1, ())  #649 (line in Coconut source)
            if _coconut_match_check_4:  #649 (line in Coconut source)
                n = _coconut_match_set_name_n  #649 (line in Coconut source)

                return n  #649 (line in Coconut source)

        if not _coconut_match_check_4:  #650 (line in Coconut source)
            if _coconut_match_args_len == 1:  #650 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #650 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #650 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #650 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #650 (line in Coconut source)
                        if not _coconut_match_kwargs:  #650 (line in Coconut source)
                            _coconut_match_check_4 = True  #650 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #650 (line in Coconut source)
                        _coconut_match_check_4 = None  #650 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_36, Nothing, 'Nothing', 0, ())  #650 (line in Coconut source)
            if _coconut_match_check_4:  #650 (line in Coconut source)

                return None  #650 (line in Coconut source)



        if not _coconut_match_check_4:  #647 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybe_int', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #647 (line in Coconut source)




def _or_unknown(func: _coconut.typing.Callable[[State], SMTResult], state: State) -> SMTResult:  #653 (line in Coconut source)
    try:  #654 (line in Coconut source)
        return func(state)  #655 (line in Coconut source)
    except Undecided as exc:  #656 (line in Coconut source)
        return Unknown(str(exc))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_unknown)  #653 (line in Coconut source)


def _larger_is_better(objective: Objective) -> SBV[T.Any]:  #660 (line in Coconut source)
    """A number that's larger when an objective is better."""  #661 (line in Coconut source)
    _coconut_where_x_0 = metricOf(objective.value)  #667 (line in Coconut source)


    return (  #662 (line in Coconut source)
        _coconut_where_x_0 if not objective.smallest  #663 (line in Coconut source)
        else ~_coconut_where_x_0 if (isinstance)(_coconut_where_x_0.kind, KBounded) else -_coconut_where_x_0)  #664 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_larger_is_better)  #660 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def _best(state: State, objective: Objective) -> _coconut.typing.Optional[Optimum]:  #670 (line in Coconut source)
    """The best that an objective can be."""  #671 (line in Coconut source)
    best = state.started().maximize(_larger_is_better(objective))  #672 (line in Coconut source)
    if (  #673 (line in Coconut source)
        best is None  #674 (line in Coconut source)
        or not objective.smallest  #675 (line in Coconut source)
        or (isinstance)(metricOf(objective.value).kind, KBounded)):  #676 (line in Coconut source)
        if best is None:  #678 (line in Coconut source)
            return best  #678 (line in Coconut source)
        return _coconut_tail_call_of(Optimum)(  #678 (line in Coconut source)
            state.model().value(metricOf(objective.value)) if best.value is not None and not best.beside  #679 (line in Coconut source)
            else best.value,  #680 (line in Coconut source)
            best.infinite,  #681 (line in Coconut source)
            best.beside)  #682 (line in Coconut source)
    return _coconut_tail_call_of(Optimum)(  #684 (line in Coconut source)
        None if best.value is None else -best.value, -best.infinite, -best.beside)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #670 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def _fixed(objective: Objective, best: Optimum) -> SBool:  #689 (line in Coconut source)
    """That an objective is as good as it can be, if there's a best solution."""  #690 (line in Coconut source)
    if best.infinite or best.beside:  #691 (line in Coconut source)
        return TRUE  #691 (line in Coconut source)
    return _coconut_tail_call_of(sameAs)(  #691 (line in Coconut source)
        metricOf(objective.value), literalOf(metricOf(objective.value).kind, best.value))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #689 (line in Coconut source)


def _named_optima(  #696 (line in Coconut source)
    state: State,  #697 (line in Coconut source)
    found: T.List[Optimum],  #698 (line in Coconut source)
    model: _coconut.typing.Optional[Model]  #699 (line in Coconut source)
    ) -> T.Tuple[(_coconut.typing.Tuple[str, Kind, Optimum]), ...]:  #700 (line in Coconut source)
    """Objectives with their values, and for enumerations also with the numbers that they stand for."""  #701 (line in Coconut source)
    return tuple(  #702 (line in Coconut source)
        (line for objective, best in zip(state.objectives, found)  #703 (line in Coconut source)
        for line in ([(  #704 (line in Coconut source)
                    f"{showBaseKind(objective.value.kind)}AsWord8({objective.name})",  #707 (line in Coconut source)
                    metricOf(objective.value).kind,  #708 (line in Coconut source)
                    best), (  #709 (line in Coconut source)
                    objective.name,  #712 (line in Coconut source)
                    objective.value.kind,  #713 (line in Coconut source)
                    Optimum(model.value(objective.value), 0, 0))]  #714 (line in Coconut source)
            if isEnumeration(objective.value.kind) and model is not None  #717 (line in Coconut source)
            else [(objective.name, objective.value.kind, best),])))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named_optima)  #696 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def _with_optima(state: State, found: T.List[Optimum], model: Model) -> SMTResult:  #723 (line in Coconut source)
    """A solution, unless one of the objectives has no best value."""  #724 (line in Coconut source)
    return _coconut_tail_call_of((SatExtField if any((x.infinite or x.beside for x in found)) else Satisfiable))(  #725 (line in Coconut source)
        modelOf(state, model, _named_optima(state, found, model)))  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_optima)  #723 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def _lexicographic(state: State) -> SMTResult:  #730 (line in Coconut source)
    found: T.List[Optimum] = []  #731 (line in Coconut source)

    def improve(objective: Objective) -> bool:  #733 (line in Coconut source)
        best = _best(state, objective)  #734 (line in Coconut source)
        if best is None:  #735 (line in Coconut source)
            return False  #736 (line in Coconut source)
        found.append(best)  # NOQA (only used here)  #737 (line in Coconut source)
        state.require(_fixed(objective, best))  #738 (line in Coconut source)
        return True  #739 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(improve, None, lambda: {"Objective": lambda: Objective, "bool": lambda: bool})  #733 (line in Coconut source)


    if not all(map(improve, state.objectives)):  #741 (line in Coconut source)
        return Unsatisfiable(None)  #742 (line in Coconut source)
    answer = state.check()  #743 (line in Coconut source)
    if answer == "sat":  #744 (line in Coconut source)
        return _coconut_tail_call_of(_with_optima)(state, found, state.model())  #744 (line in Coconut source)
    return _coconut_tail_call_of(resultOf)(state, answer)  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lexicographic)  #730 (line in Coconut source)


def _independent(state: State) -> T.Tuple[(_coconut.typing.Tuple[str, SMTResult]), ...]:  #749 (line in Coconut source)
    """The best of each objective, where each solution is the best for one of them."""  #750 (line in Coconut source)

    def best_alone(objective: Objective) -> (_coconut.typing.Tuple[_coconut.typing.Optional[Optimum], Model]):  #752 (line in Coconut source)
        best = _best(state, objective)  #753 (line in Coconut source)
        return (best, state.model())  #754 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(best_alone, None, lambda: {"Objective": lambda: Objective, "_coconut": lambda: _coconut, "Optimum": lambda: Optimum, "Model": lambda: Model})  #752 (line in Coconut source)


    try:  #756 (line in Coconut source)
        each = [best_alone(x) for x in state.objectives]  #757 (line in Coconut source)
    except Undecided as exc:  #758 (line in Coconut source)
        return tuple(((x.name, Unknown(str(exc))) for x in state.objectives))  #759 (line in Coconut source)
    found = [best for best, _ in each if best is not None]  #760 (line in Coconut source)
    return tuple((  #761 (line in Coconut source)
            (objective.name,  #763 (line in Coconut source)
            Unsatisfiable(None) if best is None else _with_optima(state, found, model))  #764 (line in Coconut source)
        for objective, (best, model) in zip(state.objectives, each)))  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_independent)  #749 (line in Coconut source)


def _pareto(state: State, limit: _coconut.typing.Optional[int]) -> OptimizeResult:  #770 (line in Coconut source)
    """Solutions that aren't worse than any other in every way."""  #771 (line in Coconut source)
    goals = [_larger_is_better(x) for x in state.objectives]  #772 (line in Coconut source)
    results: T.List[SMTResult] = []  #773 (line in Coconut source)

    def better(model: Model, strict: bool) -> SBool:  #775 (line in Coconut source)
        now = [literalOf(x.kind, model.value(x)) for x in goals]  #776 (line in Coconut source)
        more = sOr((x > y for x, y in zip(goals, now)))  #777 (line in Coconut source)
        return more if strict else more & sAnd((x >= y for x, y in zip(goals, now)))  #778 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(better, None, lambda: {"Model": lambda: Model, "bool": lambda: bool, "SBool": lambda: SBool})  #775 (line in Coconut source)


    @_coconut_tco  #780 (line in Coconut source)
    def improved(model: Model) -> Model:  #780 (line in Coconut source)
        while True:  #780 (line in Coconut source)
            state.require(better(model, False))  #781 (line in Coconut source)
            if state.check() == "sat":  #782 (line in Coconut source)
                try:  #782 (line in Coconut source)
                    _coconut_tre_check_0 = improved is _coconut_recursive_func_0  #782 (line in Coconut source)
                except _coconut.NameError:  #782 (line in Coconut source)
                    _coconut_tre_check_0 = False  #782 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #782 (line in Coconut source)
                    (model,) = (state.model(),)  #782 (line in Coconut source)
                    continue  #782 (line in Coconut source)
                else:  #782 (line in Coconut source)
                    return _coconut_tail_call_of(improved)(state.model())  #782 (line in Coconut source)
            return model  #782 (line in Coconut source)
            return None  #780 (line in Coconut source)

    _coconut_recursive_func_0 = improved  #780 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(improved, None, lambda: {"Model": lambda: Model})  #780 (line in Coconut source)


    def add_best(first: Model) -> None:  #784 (line in Coconut source)
        state.push()  #785 (line in Coconut source)
        best = improved(first)  #786 (line in Coconut source)
        state.pop()  # NOQA (a state of the solver)  #787 (line in Coconut source)
        results.append(_with_optima(state, [Optimum(best.value(metricOf(x.value)), 0, 0) for x in state.objectives], best))  # NOQA (only used here)  #788 (line in Coconut source)
        state.require(better(best, True))  #791 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add_best, None, lambda: {"Model": lambda: Model})  #784 (line in Coconut source)


    while (limit is None or len(results) < limit) and state.check() == "sat":  #793 (line in Coconut source)
        add_best(state.model())  #794 (line in Coconut source)
    return ParetoResult(limit is not None and len(results) >= limit, tuple(results))  #795 (line in Coconut source)


# Looking at solutions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pareto)  #770 (line in Coconut source)


if TYPE_CHECKING:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    def _model_in(x: T.Any) -> _coconut.typing.Optional[SMTModel]:  #801 (line in Coconut source)
        """The solution in any kind of result."""  #801 (line in Coconut source)

        if _coconut.isinstance(x, Satisfiable):  #804 (line in Coconut source)
            model = x.model  #804 (line in Coconut source)
            return model  #804 (line in Coconut source)
        _coconut_case_item_0 = x  #805 (line in Coconut source)
        if _coconut.bool():  #806 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #805 (line in Coconut source)
            return (_model_in(_coconut_case_x_0.result))  #806 (line in Coconut source)
        return None  #808 (line in Coconut source)


else:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Optional[SMTModel]'})  #801 (line in Coconut source)
    def _model_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #801 (line in Coconut source)
        """The solution in any kind of result."""  #801 (line in Coconut source)
        while True:  #801 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #801 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #801 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #801 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #801 (line in Coconut source)
            if not _coconut_match_check_5:  #804 (line in Coconut source)
                if _coconut_match_args_len == 1:  #804 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #804 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Satisfiable):  #804 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Satisfiable and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, Satisfiable, 'Satisfiable', 1)  #804 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #804 (line in Coconut source)
                            _coconut_match_set_name_model = _coconut_match_temp_39[0]  #804 (line in Coconut source)
                            if not _coconut_match_kwargs:  #804 (line in Coconut source)
                                _coconut_match_check_5 = True  #804 (line in Coconut source)
                if _coconut_match_check_5:  #804 (line in Coconut source)
                    model = _coconut_match_set_name_model  #804 (line in Coconut source)

                    return model  #804 (line in Coconut source)

            if not _coconut_match_check_5:  #805 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #805 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #805 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #805 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_40, (SatResult, ThmResult, SafeResult, LexicographicResult)):  #805 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40  #805 (line in Coconut source)
                        if not _coconut_match_kwargs:  #805 (line in Coconut source)
                            _coconut_match_check_5 = True  #805 (line in Coconut source)
                if _coconut_match_check_5:  #805 (line in Coconut source)
                    x = _coconut_match_set_name_x  #805 (line in Coconut source)

                    try:  #806 (line in Coconut source)
                        _coconut_tre_check_0 = _model_in is _coconut_recursive_func_1  #806 (line in Coconut source)
                    except _coconut.NameError:  #806 (line in Coconut source)
                        _coconut_tre_check_0 = False  #806 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #806 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #805 (line in Coconut source)
                            x.result,), {}  #806 (line in Coconut source)
                        continue  #805 (line in Coconut source)
                    else:  #806 (line in Coconut source)
                        return _coconut_tail_call_of(_model_in)(x.result)  #806 (line in Coconut source)


            if not _coconut_match_check_5:  #808 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #808 (line in Coconut source)
                if _coconut_match_args_len == 1:  #808 (line in Coconut source)
                    if not _coconut_match_kwargs:  #808 (line in Coconut source)
                        _coconut_match_check_5 = True  #808 (line in Coconut source)
                if _coconut_match_check_5:  #808 (line in Coconut source)

                    return None  #808 (line in Coconut source)



            if _coconut_match_check_5 is False:  #801 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _model_in', _coconut_match_args, _coconut_match_kwargs)  #801 (line in Coconut source)
            return None  #801 (line in Coconut source)

    _coconut_recursive_func_1 = _model_in  #801 (line in Coconut source)



def modelExists(x: T.Any) -> bool:  #811 (line in Coconut source)
    """
    modelExists :: Modelable a => a -> Bool
    """  #814 (line in Coconut source)
    return _model_in(x) is not None  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modelExists)  #811 (line in Coconut source)


@_coconut_tco  #818 (line in Coconut source)
def getModelDictionary(x: T.Any) -> T.Mapping[str, T.Any]:  #818 (line in Coconut source)
    """
    getModelDictionary :: Modelable a => a -> Map String CV
    -- the values of all variables in a solution, by their names
    """  #822 (line in Coconut source)
    _coconut_where_model_0 = _model_in(x)  #828 (line in Coconut source)


    if _coconut_where_model_0 is not None:  #824 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)({name: value for name, _, value in _coconut_where_model_0.assocs})  #824 (line in Coconut source)
    return {}  #824 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModelDictionary)  #818 (line in Coconut source)


@_coconut_tco  #831 (line in Coconut source)
def getModelValue(name: str, x: T.Any) -> Maybe[T.Any]:  #831 (line in Coconut source)
    """
    getModelValue :: (Modelable a, SymVal b) => String -> a -> Maybe b
    """  #834 (line in Coconut source)
    _coconut_where_values_0 = getModelDictionary(x)  #836 (line in Coconut source)


    if name in _coconut_where_values_0:  #835 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_values_0[name])  #835 (line in Coconut source)
    return nothing  #835 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModelValue)  #831 (line in Coconut source)


@_coconut_tco  #839 (line in Coconut source)
def getModelObjectives(x: T.Any) -> T.Mapping[str, Optimum]:  #839 (line in Coconut source)
    """
    getModelObjectives :: Modelable a => a -> Map String GeneralizedCV
    -- the best values of what was optimized
    """  #843 (line in Coconut source)
    _coconut_where_model_1 = x.model if (_coconut.isinstance)(x, SatExtField) else (  #849 (line in Coconut source)
        x.result.model if (_coconut.isinstance)(x, LexicographicResult) and (_coconut.isinstance)(x.result, SatExtField)  #850 (line in Coconut source)
        else _model_in(x))  #851 (line in Coconut source)


    if _coconut_where_model_1 is not None:  #845 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)({name: best for name, _, best in _coconut_where_model_1.objectives})  #845 (line in Coconut source)
    return {}  #845 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModelObjectives)  #839 (line in Coconut source)


@_coconut_tco  #855 (line in Coconut source)
def getModelUIFuns(x: T.Any) -> T.Mapping[str, ArrayModel]:  #855 (line in Coconut source)
    """
    getModelUIFuns :: Modelable a => a -> Map String (Bool, SBVType, Either String ([([CV], CV)], CV))
    -- the functions in a solution, as arrays of tuples of arguments
    """  #859 (line in Coconut source)
    _coconut_where_model_2 = _model_in(x)  #865 (line in Coconut source)


    if _coconut_where_model_2 is not None:  #861 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)({name: table for name, _, table in _coconut_where_model_2.functions})  #861 (line in Coconut source)
    return {}  #861 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModelUIFuns)  #855 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def extractModel(x: T.Any) -> Maybe[T.Any]:  #868 (line in Coconut source)
    """
    extractModel :: (Modelable a, SatModel b) => a -> Maybe b
    -- the values of all variables in a solution, as a tuple if there are several
    """  #872 (line in Coconut source)
    _coconut_where_model_3 = _model_in(x)  #874 (line in Coconut source)
    _coconut_where_values_1 = () if _coconut_where_model_3 is None else tuple((value for _, _, value in _coconut_where_model_3.assocs))  #875 (line in Coconut source)


    if _coconut_where_model_3 is None:  #873 (line in Coconut source)
        return nothing  #873 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_coconut_where_values_1[0] if len(_coconut_where_values_1) == 1 else _coconut_where_values_1)  #873 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractModel)  #868 (line in Coconut source)


def extractModels(x: AllSatResult) -> T.List[T.Any]:  #878 (line in Coconut source)
    """
    extractModels :: SatModel a => AllSatResult -> [a]
    """  #881 (line in Coconut source)
    return [found.x for found in map(extractModel, x.results) if (isinstance)(found, Just)]  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractModels)  #878 (line in Coconut source)


def getModelDictionaries(x: AllSatResult) -> T.List[T.Mapping[str, T.Any]]:  #885 (line in Coconut source)
    """
    getModelDictionaries :: AllSatResult -> [Map String CV]
    """  #888 (line in Coconut source)
    return list(map(getModelDictionary, x.results))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModelDictionaries)  #885 (line in Coconut source)


def getModelValues(name: str, x: AllSatResult) -> T.List[Maybe[T.Any]]:  #892 (line in Coconut source)
    """
    getModelValues :: SymVal b => String -> AllSatResult -> [Maybe b]
    """  #895 (line in Coconut source)
    return list(_coconut.map(_coconut_partial(getModelValue, name), x.results))  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModelValues)  #892 (line in Coconut source)


@_coconut_tco  #899 (line in Coconut source)
def generateSMTBenchmarkSat(goal: Goal) -> IO[str]:  #899 (line in Coconut source)
    """
    generateSMTBenchmarkSat :: Satisfiable a => a -> IO String
    -- a script in SMT-LIB's language that asks a solver for a solution
    """  #903 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _benchmark(goal, False))  #904 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateSMTBenchmarkSat)  #899 (line in Coconut source)


@_coconut_tco  #907 (line in Coconut source)
def generateSMTBenchmarkProof(goal: Goal) -> IO[str]:  #907 (line in Coconut source)
    """
    generateSMTBenchmarkProof :: Provable a => a -> IO String
    -- one that asks for a counter-example
    """  #911 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _benchmark(goal, True))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateSMTBenchmarkProof)  #907 (line in Coconut source)


def _benchmark(goal: Goal, negated: bool) -> str:  #915 (line in Coconut source)
    state, wanted = _described(defaultSMTCfg, goal)  #916 (line in Coconut source)
    solver = ProgramSolver("")  #917 (line in Coconut source)
    consume(map(solver.constrain, [*state.constraints, ~wanted if negated else wanted]))  #918 (line in Coconut source)
    return "\n".join([*solver.script([])[1], "(check-sat)", "(get-model)", ""])  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_benchmark)  #915 (line in Coconut source)


__all__ = [  #922 (line in Coconut source)
    "allSat",  #923 (line in Coconut source)
    "AllSatResult",  #924 (line in Coconut source)
    "allSatWith",  #925 (line in Coconut source)
    "another",  #926 (line in Coconut source)
    "coreOf",  #927 (line in Coconut source)
    "extractModel",  #928 (line in Coconut source)
    "extractModels",  #929 (line in Coconut source)
    "generateSMTBenchmarkProof",  #930 (line in Coconut source)
    "generateSMTBenchmarkSat",  #931 (line in Coconut source)
    "getModelDictionaries",  #932 (line in Coconut source)
    "getModelDictionary",  #933 (line in Coconut source)
    "getModelObjectives",  #934 (line in Coconut source)
    "getModelUIFuns",  #935 (line in Coconut source)
    "getModelValue",  #936 (line in Coconut source)
    "getModelValues",  #937 (line in Coconut source)
    "Independent",  #938 (line in Coconut source)
    "IndependentResult",  #939 (line in Coconut source)
    "isSafe",  #940 (line in Coconut source)
    "isSatisfiable",  #941 (line in Coconut source)
    "isSatisfiableWith",  #942 (line in Coconut source)
    "isTheorem",  #943 (line in Coconut source)
    "isTheoremWith",  #944 (line in Coconut source)
    "isVacuousProof",  #945 (line in Coconut source)
    "isVacuousProofWith",  #946 (line in Coconut source)
    "Lexicographic",  #947 (line in Coconut source)
    "LexicographicResult",  #948 (line in Coconut source)
    "maybe_int",  #949 (line in Coconut source)
    "modelExists",  #950 (line in Coconut source)
    "modelOf",  #951 (line in Coconut source)
    "optimize",  #952 (line in Coconut source)
    "OptimizeResult",  #953 (line in Coconut source)
    "OptimizeStyle",  #954 (line in Coconut source)
    "optimizeWith",  #955 (line in Coconut source)
    "Pareto",  #956 (line in Coconut source)
    "ParetoResult",  #957 (line in Coconut source)
    "prove",  #958 (line in Coconut source)
    "proveWith",  #959 (line in Coconut source)
    "reached",  #960 (line in Coconut source)
    "resultOf",  #961 (line in Coconut source)
    "safe",  #962 (line in Coconut source)
    "SafeResult",  #963 (line in Coconut source)
    "safeWith",  #964 (line in Coconut source)
    "sat",  #965 (line in Coconut source)
    "SatExtField",  #966 (line in Coconut source)
    "Satisfiable",  #967 (line in Coconut source)
    "SatResult",  #968 (line in Coconut source)
    "satWith",  #969 (line in Coconut source)
    "showModel",  #970 (line in Coconut source)
    "SMTModel",  #971 (line in Coconut source)
    "SMTResult",  #972 (line in Coconut source)
    "ThmResult",  #973 (line in Coconut source)
    "Unknown",  #974 (line in Coconut source)
    "Unsatisfiable"]  #975 (line in Coconut source)
