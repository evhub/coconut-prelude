#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf6f5444

# Compiled with Coconut version 3.4.0-post_dev24
# This file was compiled from ../../../prelude-source/Statistics/Resampling/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Resampling.Internal: what Statistics.Resampling is made of, apart from
it so that its type Bootstrap can be imported from there, rather than the module
of the same name.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev24', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.foldable import mapM  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.Control.Concurrent import getNumCapabilities  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import forConcurrently  #14 (line in Coconut source)
from prelude.Control.Monad import replicateM  #15 (line in Coconut source)
from prelude.Data.Vector import Vector  #16 (line in Coconut source)
from prelude.Numeric.Sum import add  #17 (line in Coconut source)
from prelude.Numeric.Sum import kbn  #17 (line in Coconut source)
from prelude.Numeric.Sum import KBNSum  #17 (line in Coconut source)
from prelude.Statistics.Sample import mean  #18 (line in Coconut source)
from prelude.Statistics.Sample import stdDev  #18 (line in Coconut source)
from prelude.Statistics.Sample import variance  #18 (line in Coconut source)
from prelude.Statistics.Sample import varianceUnbiased  #18 (line in Coconut source)
from prelude.System.Random.MWC import Gen  #19 (line in Coconut source)
from prelude.System.Random.MWC import initialize  #19 (line in Coconut source)
from prelude.System.Random.MWC import uniformVector  #19 (line in Coconut source)
from prelude.System.Random.Stateful import uniformListRM  #20 (line in Coconut source)
from prelude.Data.Word import Word32  #21 (line in Coconut source)


class Resample(_coconut.typing.NamedTuple("Resample", [("fromResample", 'Vector[float]')])):  #24 (line in Coconut source)
    """
    newtype Resample = Resample {fromResample :: Vector Double}
    """  #27 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('fromResample',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        fromResample: Vector[float]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromResample,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromResample',))  #24 (line in Coconut source)

_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Bootstrap(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('fullSample', 'resamples')  #30 (line in Coconut source)
        def __new__(cls, fullSample: '_coconut_typevar_A_0', resamples: '_coconut_typevar_V_0'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def fullSample(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def resamples(self) -> '_coconut_typevar_V_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Bootstrap(_coconut.typing.NamedTuple("Bootstrap", [("fullSample", '_coconut_typevar_A_0'), ("resamples", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Bootstrap(_coconut_data_fields_Bootstrap[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
    """
    data Bootstrap v a = Bootstrap {fullSample :: a, resamples :: v a}
    -- a statistic of a sample, and of each one that was taken from it, from the
    --  least to the greatest. (V is their whole type here, as in
    --  Bootstrap[Vector[float], float].)
    """  #36 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('fullSample', 'resamples')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        fullSample: _coconut_typevar_A_0  #30 (line in Coconut source)
        resamples: _coconut_typevar_V_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fullSample, resamples,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fullSample', 'resamples'))  #30 (line in Coconut source)

class _coconut_union_Estimator(_coconut.union_base):  #39 (line in Coconut source)
    """
    data Estimator = Mean | Variance | VarianceUnbiased | StdDev | Function (Sample -> Double)
    -- a statistic
    """  #43 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Mean], _coconut.typing.Type[Variance], _coconut.typing.Type[VarianceUnbiased], _coconut.typing.Type[StdDev], _coconut.typing.Type[Function]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Estimator]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('Mean', 'Variance', 'VarianceUnbiased', 'StdDev', 'Function')  #39 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Estimator'))(_coconut_union_Estimator)  #39 (line in Coconut source)
class Mean(_coconut_union_Estimator, _coconut.collections.namedtuple("Mean", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Variance(_coconut_union_Estimator, _coconut.collections.namedtuple("Variance", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class VarianceUnbiased(_coconut_union_Estimator, _coconut.collections.namedtuple("VarianceUnbiased", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class StdDev(_coconut_union_Estimator, _coconut.collections.namedtuple("StdDev", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class Function(_coconut_union_Estimator, _coconut.typing.NamedTuple("Function", [("func", '_coconut.typing.Callable[[_coconut.typing.Sequence[float]], float]')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('func',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut.typing.Sequence[float]], float]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #48 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    Estimator = Mean | Variance | VarianceUnbiased | StdDev | Function  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_Estimator.__union_variants__ = (Mean, Variance, VarianceUnbiased, StdDev, Function)  #39 (line in Coconut source)
    _coconut_union_Estimator.__union__ = _coconut_union_Estimator  #39 (line in Coconut source)
    Estimator = _coconut_union_Estimator  #39 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def estimate(e: Estimator, xs: _coconut.typing.Sequence[float]) -> float:  #51 (line in Coconut source)
        """
    estimate :: Estimator -> Sample -> Double
    """  #51 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #51 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(e: Estimator, xs: _coconut.typing.Sequence[float]) -> None:  #51 (line in Coconut source)
        if _coconut.isinstance(e, Mean) or _coconut.isinstance(e, Variance) or _coconut.isinstance(e, VarianceUnbiased) or _coconut.isinstance(e, StdDev) or _coconut.isinstance(e, Function):  #51 (line in Coconut source)
            pass  #51 (line in Coconut source)
        else:  #51 (line in Coconut source)
            _coconut.match_must_be_total(e)  #51 (line in Coconut source)

else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('1 e, xs', {"e": 'Estimator', "xs": '_coconut.typing.Sequence[float]', "return": 'float'})  #54 (line in Coconut source)
    def estimate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    estimate :: Estimator -> Sample -> Double
    """  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #51 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #56 (line in Coconut source)
                xs = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Mean):  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Mean and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Mean, 'Mean', 0)  #56 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #56 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #56 (line in Coconut source)

                return _coconut_tail_call_of(mean)(xs)  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #57 (line in Coconut source)
                xs = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #57 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Variance):  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Variance and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Variance, 'Variance', 0)  #57 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #57 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #57 (line in Coconut source)

                return _coconut_tail_call_of(variance)(xs)  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #58 (line in Coconut source)
                xs = _coconut_sentinel  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, VarianceUnbiased):  #58 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is VarianceUnbiased and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, VarianceUnbiased, 'VarianceUnbiased', 0)  #58 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #58 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #58 (line in Coconut source)

                return _coconut_tail_call_of(varianceUnbiased)(xs)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #59 (line in Coconut source)
                xs = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #59 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, StdDev):  #59 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is StdDev and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, StdDev, 'StdDev', 0)  #59 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #59 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #59 (line in Coconut source)

                return _coconut_tail_call_of(stdDev)(xs)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #60 (line in Coconut source)
                func = _coconut_sentinel  #60 (line in Coconut source)
                xs = _coconut_sentinel  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Function):  #60 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Function and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Function, 'Function', 1)  #60 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_13  #60 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                func = _coconut_match_set_name_func  #60 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #60 (line in Coconut source)

                return _coconut_tail_call_of(func)(xs)  #60 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def estimate:', _coconut_match_args)  #51 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)

def resampleVector(gen: T.Any, xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.Any:  #63 (line in Coconut source)
    """
    resampleVector :: (PrimMonad m, Vector v a) => Gen (PrimState m) -> v a -> m (v a)
    -- as many as there are, each of which is any of them
    """  #67 (line in Coconut source)
    def _coconut_lambda_0(ks: _coconut.typing.Sequence[int]) -> Vector[_coconut_typevar_A_1]:  #68 (line in Coconut source)
        return tuple((xs[k] for k in ks))  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"_coconut": lambda: _coconut, "int": lambda: int, "Vector": lambda: Vector, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #68 (line in Coconut source)



    return (fmap)(_coconut_lambda_0, uniformListRM(len(xs), (0, len(xs) - 1), gen))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resampleVector)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _estimates(gen: T.Any, ests: _coconut.typing.Sequence[Estimator], n: int, xs: _coconut.typing.Sequence[float]) -> T.Any:  #71 (line in Coconut source)
    """Of each of n samples, what every estimator gives."""  #72 (line in Coconut source)
    return _coconut_tail_call_of(replicateM)(n, (fmap)(lambda ys: [estimate(e, ys) for e in ests], resampleVector(gen, xs)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimates)  #71 (line in Coconut source)


def _bootstraps(ests: _coconut.typing.Sequence[Estimator], xs: _coconut.typing.Sequence[float], rows: _coconut.typing.Sequence[_coconut.typing.Sequence[float]]) -> T.List[Bootstrap[Vector[float], float]]:  #76 (line in Coconut source)
    return [Bootstrap(estimate(e, xs), tuple(sorted((row[i] for row in rows)))) for i, e in enumerate(ests)]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bootstraps)  #76 (line in Coconut source)


def resampleST(gen: T.Any, ests: _coconut.typing.Sequence[Estimator], n: int, xs: _coconut.typing.Sequence[float]) -> T.Any:  #80 (line in Coconut source)
    """
    resampleST :: PrimMonad m => Gen (PrimState m) -> [Estimator] -> Int -> Vector Double -> m [Bootstrap Vector Double]
    -- in any monad, one after another
    """  #84 (line in Coconut source)
    return (fmap)(_coconut_partial(_bootstraps, ests, xs), _estimates(gen, ests, n, xs))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resampleST)  #80 (line in Coconut source)


def resample(  #88 (line in Coconut source)
    gen: Gen, ests: _coconut.typing.Sequence[Estimator], n: int, xs: _coconut.typing.Sequence[float]  #89 (line in Coconut source)
    ) -> IO[T.List[(_coconut.typing.Tuple[Estimator, Bootstrap[Vector[float], float]])]]:  #90 (line in Coconut source)
    """
    resample :: GenIO -> [Estimator] -> Int -> Vector Double -> IO [(Estimator, Bootstrap Vector Double)]
    -- the statistics of n samples, on as many threads as there are
    --  capabilities, each with its own generator
    """  #95 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            gens = _coconut.typing.cast(_coconut.typing.Any, None)  #96 (line in Coconut source)
        else:  #96 (line in Coconut source)
            try: gens = _coconut_lambda_locals_0['gens'] if 'gens' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #96 (line in Coconut source)
            except _coconut.NameError: pass  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_estimates(g, ests, m, xs)) for [g, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #100 (line in Coconut source)
        else:  #96 (line in Coconut source)
            @_coconut_tco  #96 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #96 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
                _coconut_match_check_1 = False  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #96 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #96 (line in Coconut source)
                    g = _coconut_sentinel  #96 (line in Coconut source)
                    m = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #96 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_15[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_15[1]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    g = _coconut_match_set_name_g  #96 (line in Coconut source)
                    m = _coconut_match_set_name_m  #96 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #96 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'list(zip(gens, _balance(len(gens), n))), (def ((g, m)) => _estimates(g, ests, m, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
                if _coconut_match_check_1 is False:  #96 (line in Coconut source)
                    raise _coconut_FunctionMatchError('list(zip(gens, _balance(len(gens), n))), (def ((g, m)) => _estimates(g, ests, m, xs))', _coconut_match_args)  #96 (line in Coconut source)
                return _coconut_tail_call_of(_estimates)(g, ests, m, xs)  #100 (line in Coconut source)

        return _coconut_lambda_1  #96 (line in Coconut source)
    return (  #96 (line in Coconut source)
        (fmap)(lambda rows: list(zip(ests, _bootstraps(ests, xs, (list)((flatten)(rows))))),  #102 (line in Coconut source)
        (bind)(  #99 (line in Coconut source)
        (bind)(getNumCapabilities, (lambda k: splitGen(k, gen))),  #98 (line in Coconut source)
        (lambda gens: forConcurrently(  #99 (line in Coconut source)
            list(zip(gens, _balance(len(gens), n))), (((lambda _coconut_lambda_arg_0: ([(_estimates(g, ests, m, xs)) for [g, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: gens, ))))))))))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resample)  #88 (line in Coconut source)


def _balance(slices: int, n: int) -> T.List[int]:  #106 (line in Coconut source)
    """n, as the sum of numbers that are as near to each other as they can be."""  #107 (line in Coconut source)
    return [n // slices + (1 if i < n % slices else 0) for i in range(slices)]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_balance)  #106 (line in Coconut source)


def splitGen(n: int, gen: Gen) -> IO[T.List[Gen]]:  #111 (line in Coconut source)
    """
    splitGen :: Int -> GenIO -> IO [GenIO]
    -- n generators, of which gen is the first, and the others start from it
    """  #115 (line in Coconut source)
    return (fmap)(lambda gens: [gen, *gens][:n], mapM(lambda _: (bind)(uniformVector(gen, 256, Word32), initialize), range(n - 1)))  #116 (line in Coconut source)


# The jackknife, a statistic of a sample without each of its elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitGen)  #111 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def jackknife(e: Estimator, xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #122 (line in Coconut source)
        """
    jackknife :: Estimator -> Sample -> Vector Double
    """  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('1 e, xs', {"e": 'Estimator', "xs": '_coconut.typing.Sequence[float]', "return": 'Vector[float]'})  #125 (line in Coconut source)
    def jackknife(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    jackknife :: Estimator -> Sample -> Vector Double
    """  #122 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #122 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_2:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #127 (line in Coconut source)
                xs = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Mean):  #127 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Mean and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, Mean, 'Mean', 0)  #127 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_17  #127 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #127 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeMean)(xs)  #127 (line in Coconut source)

        if not _coconut_match_check_2:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #128 (line in Coconut source)
                xs = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Variance):  #128 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Variance and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Variance, 'Variance', 0)  #128 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_20  #128 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_2 = True  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #128 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeVariance)(xs)  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #129 (line in Coconut source)
                xs = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, VarianceUnbiased):  #129 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is VarianceUnbiased and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, VarianceUnbiased, 'VarianceUnbiased', 0)  #129 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_23  #129 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #129 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeVarianceUnb)(xs)  #129 (line in Coconut source)

        if not _coconut_match_check_2:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #130 (line in Coconut source)
                xs = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, StdDev):  #130 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is StdDev and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, StdDev, 'StdDev', 0)  #130 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_26  #130 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #130 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeStdDev)(xs)  #130 (line in Coconut source)

        if not _coconut_match_check_2:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #131 (line in Coconut source)
                func = _coconut_sentinel  #131 (line in Coconut source)
                xs = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Function):  #131 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Function and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Function, 'Function', 1)  #131 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_29  #131 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_30[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_2 = True  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                func = _coconut_match_set_name_func  #131 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #131 (line in Coconut source)
                if len(xs) > 1:  #131 (line in Coconut source)

                    return tuple((func([*xs[:i], *xs[i + 1:]]) for i in range(len(xs))))  #131 (line in Coconut source)
                else:  #131 (line in Coconut source)
                    _coconut_match_check_2 = False  #131 (line in Coconut source)

        if not _coconut_match_check_2:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
            if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)

                return _coconut_tail_call_of(error)("jackknife: not enough elements in sample")  #132 (line in Coconut source)



        if _coconut_match_check_2 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def jackknife:', _coconut_match_args)  #122 (line in Coconut source)




def _sums_without(xs: _coconut.typing.Sequence[float]) -> T.List[float]:  #135 (line in Coconut source)
    """The sum of xs without each of its elements."""  #136 (line in Coconut source)
    _coconut_where_before_0 = scan(add, xs, KBNSum())  #138 (line in Coconut source)
    _coconut_where_after_0 = [*scan(add, xs[::-1], KBNSum()),][-2::-1]  #139 (line in Coconut source)


    return [kbn(add(add(left, right.total), right.lost)) for left, right in zip(_coconut_where_before_0, _coconut_where_after_0)]  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sums_without)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def jackknifeMean(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #142 (line in Coconut source)
    """
    jackknifeMean :: Sample -> Vector Double
    """  #145 (line in Coconut source)
    if len(xs) > 1:  #147 (line in Coconut source)
        return tuple((s / (len(xs) - 1) for s in _sums_without(xs)))  #147 (line in Coconut source)
    return _coconut_tail_call_of(error)("jackknifeMean: not enough elements in sample")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeMean)  #142 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _jackknife_variance(xs: _coconut.typing.Sequence[float], fewer: int) -> Vector[float]:  #152 (line in Coconut source)
    n = len(xs) - 1  #153 (line in Coconut source)
    if n <= fewer:  #154 (line in Coconut source)
        return _coconut_tail_call_of(error)("jackknifeVariance: not enough elements in sample")  #155 (line in Coconut source)
    m = mean(xs)  #156 (line in Coconut source)
    centered = [x - m for x in xs]  #157 (line in Coconut source)
    sums, squares = _sums_without(centered), _sums_without([x * x for x in centered])  #158 (line in Coconut source)
    return tuple(((a - b * b / n) / (n - fewer) for a, b in zip(squares, sums)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jackknife_variance)  #152 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def jackknifeVariance(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #162 (line in Coconut source)
    """
    jackknifeVariance :: Sample -> Vector Double
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_jackknife_variance)(xs, 0)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeVariance)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def jackknifeVarianceUnb(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #169 (line in Coconut source)
    """
    jackknifeVarianceUnb :: Sample -> Vector Double
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_jackknife_variance)(xs, 1)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeVarianceUnb)  #169 (line in Coconut source)


def jackknifeStdDev(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #176 (line in Coconut source)
    """
    jackknifeStdDev :: Sample -> Vector Double
    """  #179 (line in Coconut source)
    return tuple((max(0.0, v)**0.5 for v in jackknifeVarianceUnb(xs)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeStdDev)  #176 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "Resample",  #184 (line in Coconut source)
    "Bootstrap",  #185 (line in Coconut source)
    "Estimator",  #186 (line in Coconut source)
    "estimate",  #187 (line in Coconut source)
    "resampleVector",  #188 (line in Coconut source)
    "resampleST",  #189 (line in Coconut source)
    "resample",  #190 (line in Coconut source)
    "splitGen",  #191 (line in Coconut source)
    "jackknife",  #192 (line in Coconut source)
    "jackknifeMean",  #193 (line in Coconut source)
    "jackknifeVariance",  #194 (line in Coconut source)
    "jackknifeVarianceUnb",  #195 (line in Coconut source)
    "jackknifeStdDev",  #196 (line in Coconut source)
    "Mean",  #197 (line in Coconut source)
    "Variance",  #198 (line in Coconut source)
    "VarianceUnbiased",  #199 (line in Coconut source)
    "StdDev",  #200 (line in Coconut source)
    "Function"]  #201 (line in Coconut source)
