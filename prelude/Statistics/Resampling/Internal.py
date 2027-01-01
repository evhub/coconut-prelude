#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb1db796

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
from prelude.System.Random.MWC import _int_in  #19 (line in Coconut source)
from prelude.System.Random.MWC import initialize  #19 (line in Coconut source)
from prelude.System.Random.MWC import uniformVector  #19 (line in Coconut source)
from prelude.System.Random.Stateful import uniformListRM  #20 (line in Coconut source)
from prelude.Data.Word import Word32  #21 (line in Coconut source)


class Resample(_coconut.NamedTuple("Resample", [("fromResample", 'Vector[float]')])):  #24 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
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
    class _coconut_data_fields_Bootstrap(_coconut.NamedTuple("Bootstrap", [("fullSample", '_coconut_typevar_A_0'), ("resamples", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        fullSample: _coconut_typevar_A_0  #30 (line in Coconut source)
        resamples: _coconut_typevar_V_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_Estimator = _coconut.class_named(_coconut_py_str('Estimator'))(_coconut_union_Estimator)  #39 (line in Coconut source)
class Mean(_coconut_union_Estimator, _coconut.collections.namedtuple("Mean", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class Function(_coconut_union_Estimator, _coconut.NamedTuple("Function", [("func", '_coconut.typing.Callable[[_coconut.typing.Sequence[float]], float]')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('func',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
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
    Estimator: _coconut.typing.TypeAlias = Mean | Variance | VarianceUnbiased | StdDev | Function  #39 (line in Coconut source)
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

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #51 (line in Coconut source)
            if _coconut.isinstance(e, Mean) or _coconut.isinstance(e, Variance) or _coconut.isinstance(e, VarianceUnbiased) or _coconut.isinstance(e, StdDev) or _coconut.isinstance(e, Function):  #51 (line in Coconut source)
                pass  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(e)  #51 (line in Coconut source)
        if _coconut.isinstance(e, Mean):  #56 (line in Coconut source)
            return mean(xs)  #56 (line in Coconut source)
        if _coconut.isinstance(e, Variance):  #57 (line in Coconut source)
            return variance(xs)  #57 (line in Coconut source)
        if _coconut.isinstance(e, VarianceUnbiased):  #58 (line in Coconut source)
            return varianceUnbiased(xs)  #58 (line in Coconut source)
        if _coconut.isinstance(e, StdDev):  #59 (line in Coconut source)
            return stdDev(xs)  #59 (line in Coconut source)
        if _coconut.isinstance(e, Function):  #60 (line in Coconut source)
            func = e.func  #60 (line in Coconut source)
            return func(xs)  #60 (line in Coconut source)


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('1 e, xs', {"e": 'Estimator', "xs": '_coconut.typing.Sequence[float]', "return": 'float'})  #51 (line in Coconut source)
    def estimate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    estimate :: Estimator -> Sample -> Double
    """  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def estimate', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)

def resampleVector(gen: T.Any, xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.Any:  #63 (line in Coconut source)
    """
    resampleVector :: (PrimMonad m, Vector v a) => Gen (PrimState m) -> v a -> m (v a)
    -- as many as there are, each of which is any of them
    """  #67 (line in Coconut source)
    def _coconut_lambda_0(ks: _coconut.typing.Sequence[int]) -> Vector[_coconut_typevar_A_1]:  #69 (line in Coconut source)
        return tuple((xs[k] for k in ks))  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #68 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "Vector": lambda: Vector, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #69 (line in Coconut source)



    return (fmap)(_coconut_lambda_0, _indices(gen, len(xs)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resampleVector)  #63 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def _indices(gen: T.Any, n: int) -> T.Any:  #73 (line in Coconut source)
        """n numbers below n."""  #73 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Gen, _coconut.typing.cast(Gen, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(gen, _coconut_case_instance_0):  #77 (line in Coconut source)
            _coconut_case_gen_0 = gen  #77 (line in Coconut source)
            return IO(lambda: [_int_in(_coconut_case_gen_0, 0, n, 32) for _ in range(n)])  #77 (line in Coconut source)
        return uniformListRM(n, (0, n - 1), gen)  #78 (line in Coconut source)


else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('0 gen, n', {"gen": 'T.Any', "n": 'int', "return": 'T.Any'})  #73 (line in Coconut source)
    def _indices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """n numbers below n."""  #73 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        # (this is the same as below, but several times faster)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #77 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #77 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, Gen):  #77 (line in Coconut source)
                    _coconut_match_set_name_gen = _coconut_match_temp_15  #77 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_16  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #77 (line in Coconut source)
                n = _coconut_match_set_name_n  #77 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: [_int_in(gen, 0, n, 32) for _ in range(n)])  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("gen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gen")  #78 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #78 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_17  #78 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_18  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #78 (line in Coconut source)
                n = _coconut_match_set_name_n  #78 (line in Coconut source)

                return _coconut_tail_call_of(uniformListRM)(n, (0, n - 1), gen)  #78 (line in Coconut source)



        if _coconut_match_check_1 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _indices', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




@_coconut_tco  #81 (line in Coconut source)
def _estimates(gen: T.Any, ests: _coconut.typing.Sequence[Estimator], n: int, xs: _coconut.typing.Sequence[float]) -> T.Any:  #81 (line in Coconut source)
    """Of each of n samples, what every estimator gives."""  #82 (line in Coconut source)
    return _coconut_tail_call_of(replicateM)(  #83 (line in Coconut source)
        n, (fmap)(lambda ys: [estimate(e, ys) for e in ests], resampleVector(gen, xs)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimates)  #81 (line in Coconut source)


def _bootstraps(  #88 (line in Coconut source)
    ests: _coconut.typing.Sequence[Estimator],  #89 (line in Coconut source)
    xs: _coconut.typing.Sequence[float],  #90 (line in Coconut source)
    rows: _coconut.typing.Sequence[_coconut.typing.Sequence[float]]  #91 (line in Coconut source)
    ) -> T.List[Bootstrap[Vector[float], float]]:  #92 (line in Coconut source)
    return [  #93 (line in Coconut source)
        Bootstrap(estimate(e, xs), tuple(sorted((row[i] for row in rows))))  #94 (line in Coconut source)
        for i, e in enumerate(ests)]  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bootstraps)  #88 (line in Coconut source)


def resampleST(gen: T.Any, ests: _coconut.typing.Sequence[Estimator], n: int, xs: _coconut.typing.Sequence[float]) -> T.Any:  #99 (line in Coconut source)
    """
    resampleST :: PrimMonad m => Gen (PrimState m) -> [Estimator] -> Int -> Vector Double -> m [Bootstrap Vector Double]
    -- in any monad, one after another
    """  #103 (line in Coconut source)
    return (fmap)(_coconut_partial(_bootstraps, ests, xs), _estimates(gen, ests, n, xs))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resampleST)  #99 (line in Coconut source)


def resample(  #107 (line in Coconut source)
    gen: Gen,  #108 (line in Coconut source)
    ests: _coconut.typing.Sequence[Estimator],  #109 (line in Coconut source)
    n: int,  #110 (line in Coconut source)
    xs: _coconut.typing.Sequence[float]  #111 (line in Coconut source)
    ) -> IO[T.List[(_coconut.typing.Tuple[Estimator, Bootstrap[Vector[float], float]])]]:  #112 (line in Coconut source)
    """
    resample :: GenIO -> [Estimator] -> Int -> Vector Double -> IO [(Estimator, Bootstrap Vector Double)]
    -- the statistics of n samples, on as many threads as there are
    --  capabilities, each with its own generator
    """  #117 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            gens = _coconut.typing.cast(_coconut.typing.Any, None)  #118 (line in Coconut source)
        else:  #118 (line in Coconut source)
            try: gens = _coconut_lambda_locals_0['gens'] if 'gens' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #118 (line in Coconut source)
            except _coconut.NameError: pass  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_estimates(g, ests, m, xs)) for [g, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #123 (line in Coconut source)
        else:  #118 (line in Coconut source)
            @_coconut_tco  #118 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #118 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut.unmatched  #118 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut.unmatched  #118 (line in Coconut source)
                    g = _coconut.unmatched  #123 (line in Coconut source)
                    m = _coconut.unmatched  #123 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #118 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((g, m))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #118 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #118 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((g, m))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_19[0]  #118 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_19[1]  #118 (line in Coconut source)
                if _coconut_match_kwargs:  #118 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((g, m))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
                g = _coconut_match_set_name_g  #118 (line in Coconut source)
                m = _coconut_match_set_name_m  #118 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #118 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((g, m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
                return _coconut_tail_call_of(_estimates)(g, ests, m, xs)  #123 (line in Coconut source)

        return _coconut_lambda_1  #118 (line in Coconut source)
    return (  #118 (line in Coconut source)
        (fmap)(lambda rows: list(zip(ests, _bootstraps(ests, xs, (list)((flatten)(rows))))),  #125 (line in Coconut source)
        (bind)(  #121 (line in Coconut source)
        (bind)(getNumCapabilities, (lambda k: splitGen(k, gen))),  #120 (line in Coconut source)
        (lambda gens: forConcurrently(  #121 (line in Coconut source)
            list(zip(gens, _balance(len(gens), n))),  #122 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(_estimates(g, ests, m, xs)) for [g, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: gens, ))))))))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resample)  #107 (line in Coconut source)


def _balance(slices: int, n: int) -> T.List[int]:  #129 (line in Coconut source)
    """n, as the sum of numbers that are as near to each other as they can be."""  #130 (line in Coconut source)
    return [n // slices + (1 if i < n % slices else 0) for i in range(slices)]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_balance)  #129 (line in Coconut source)


def splitGen(n: int, gen: Gen) -> IO[T.List[Gen]]:  #134 (line in Coconut source)
    """
    splitGen :: Int -> GenIO -> IO [GenIO]
    -- n generators, of which gen is the first, and the others start from it
    """  #138 (line in Coconut source)
    return (fmap)(  #139 (line in Coconut source)
        lambda gens: [gen, *gens][:n],  #140 (line in Coconut source)
        mapM(lambda _: (bind)(uniformVector(gen, 256, Word32), initialize), range(n - 1)))  #139 (line in Coconut source)


# The jackknife, a statistic of a sample without each of its elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitGen)  #134 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def jackknife(e: Estimator, xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #147 (line in Coconut source)
        """
    jackknife :: Estimator -> Sample -> Vector Double
    """  #147 (line in Coconut source)

        if _coconut.isinstance(e, Mean):  #152 (line in Coconut source)
            return jackknifeMean(xs)  #152 (line in Coconut source)
        if _coconut.isinstance(e, Variance):  #153 (line in Coconut source)
            return jackknifeVariance(xs)  #153 (line in Coconut source)
        if _coconut.isinstance(e, VarianceUnbiased):  #154 (line in Coconut source)
            return jackknifeVarianceUnb(xs)  #154 (line in Coconut source)
        if _coconut.isinstance(e, StdDev):  #155 (line in Coconut source)
            return jackknifeStdDev(xs)  #155 (line in Coconut source)
        if _coconut.isinstance(e, Function):  #156 (line in Coconut source)
            func = e.func  #156 (line in Coconut source)
            if len(xs) > 1:  #156 (line in Coconut source)
                return tuple(  #156 (line in Coconut source)
                    (func([*xs[:i], *xs[i + 1:]]) for i in range(len(xs))))  #157 (line in Coconut source)
        return error("jackknife: not enough elements in sample")  #159 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('1 e, xs', {"e": 'Estimator', "xs": '_coconut.typing.Sequence[float]', "return": 'Vector[float]'})  #147 (line in Coconut source)
    def jackknife(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """
    jackknife :: Estimator -> Sample -> Vector Double
    """  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Mean):  #152 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Mean and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, Mean, 'Mean', 0)  #152 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_21  #152 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #152 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeMean)(xs)  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #153 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Variance):  #153 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Variance and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, Variance, 'Variance', 0)  #153 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_24  #153 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #153 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeVariance)(xs)  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, VarianceUnbiased):  #154 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is VarianceUnbiased and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, VarianceUnbiased, 'VarianceUnbiased', 0)  #154 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_27  #154 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #154 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeVarianceUnb)(xs)  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, StdDev):  #155 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is StdDev and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, StdDev, 'StdDev', 0)  #155 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_30  #155 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #155 (line in Coconut source)

                return _coconut_tail_call_of(jackknifeStdDev)(xs)  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #156 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Function):  #156 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Function and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Function, 'Function', 1)  #156 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_33  #156 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_34[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                func = _coconut_match_set_name_func  #156 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #156 (line in Coconut source)
                if len(xs) > 1:  #156 (line in Coconut source)

                    return tuple(  #156 (line in Coconut source)
                        (func([*xs[:i], *xs[i + 1:]]) for i in range(len(xs))))  #157 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_2 = False  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)

                return _coconut_tail_call_of(error)("jackknife: not enough elements in sample")  #159 (line in Coconut source)



        if _coconut_match_check_2 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def jackknife', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




def _sums_without(xs: _coconut.typing.Sequence[float]) -> T.List[float]:  #162 (line in Coconut source)
    """The sum of xs without each of its elements."""  #163 (line in Coconut source)
    _coconut_where_before_0 = scan(add, xs, KBNSum())  #168 (line in Coconut source)
    _coconut_where_after_0 = [*scan(add, xs[::-1], KBNSum()),][-2::-1]  #169 (line in Coconut source)


    return [  #164 (line in Coconut source)
        kbn(add(add(left, right.total), right.lost))  #165 (line in Coconut source)
        for left, right in zip(_coconut_where_before_0, _coconut_where_after_0)]  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sums_without)  #162 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def jackknifeMean(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #172 (line in Coconut source)
    """
    jackknifeMean :: Sample -> Vector Double
    """  #175 (line in Coconut source)
    if len(xs) > 1:  #177 (line in Coconut source)
        return tuple((s / (len(xs) - 1) for s in _sums_without(xs)))  #177 (line in Coconut source)
    return _coconut_tail_call_of(error)("jackknifeMean: not enough elements in sample")  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeMean)  #172 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _jackknife_variance(xs: _coconut.typing.Sequence[float], fewer: int) -> Vector[float]:  #182 (line in Coconut source)
    n = len(xs) - 1  #183 (line in Coconut source)
    if n <= fewer:  #184 (line in Coconut source)
        return _coconut_tail_call_of(error)("jackknifeVariance: not enough elements in sample")  #185 (line in Coconut source)
    m = mean(xs)  #186 (line in Coconut source)
    centered = [x - m for x in xs]  #187 (line in Coconut source)
    sums, squares = _sums_without(centered), _sums_without([x * x for x in centered])  #188 (line in Coconut source)
    return tuple(((a - b * b / n) / (n - fewer) for a, b in zip(squares, sums)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jackknife_variance)  #182 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def jackknifeVariance(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #192 (line in Coconut source)
    """
    jackknifeVariance :: Sample -> Vector Double
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(_jackknife_variance)(xs, 0)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeVariance)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def jackknifeVarianceUnb(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #199 (line in Coconut source)
    """
    jackknifeVarianceUnb :: Sample -> Vector Double
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(_jackknife_variance)(xs, 1)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeVarianceUnb)  #199 (line in Coconut source)


def jackknifeStdDev(xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #206 (line in Coconut source)
    """
    jackknifeStdDev :: Sample -> Vector Double
    """  #209 (line in Coconut source)
    return tuple((max(0.0, v)**0.5 for v in jackknifeVarianceUnb(xs)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jackknifeStdDev)  #206 (line in Coconut source)


__all__ = [  #213 (line in Coconut source)
    "Resample",  #214 (line in Coconut source)
    "Bootstrap",  #215 (line in Coconut source)
    "Estimator",  #216 (line in Coconut source)
    "estimate",  #217 (line in Coconut source)
    "resampleVector",  #218 (line in Coconut source)
    "resampleST",  #219 (line in Coconut source)
    "resample",  #220 (line in Coconut source)
    "splitGen",  #221 (line in Coconut source)
    "jackknife",  #222 (line in Coconut source)
    "jackknifeMean",  #223 (line in Coconut source)
    "jackknifeVariance",  #224 (line in Coconut source)
    "jackknifeVarianceUnb",  #225 (line in Coconut source)
    "jackknifeStdDev",  #226 (line in Coconut source)
    "Mean",  #227 (line in Coconut source)
    "Variance",  #228 (line in Coconut source)
    "VarianceUnbiased",  #229 (line in Coconut source)
    "StdDev",  #230 (line in Coconut source)
    "Function"]  #231 (line in Coconut source)
