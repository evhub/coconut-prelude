#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x86e59521

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Prometheus/Metric/Counter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prometheus.Metric.Counter (from the prometheus-client package): numbers that
only go up.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.Control.Monad.Catch import onException  #13 (line in Coconut source)
from prelude.Data.IORef import IORef  #14 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Prometheus.Info import Info  #15 (line in Coconut source)
from prelude.Prometheus.Info import checkInfo  #15 (line in Coconut source)
from prelude.Prometheus.Metric import CounterType  #16 (line in Coconut source)
from prelude.Prometheus.Metric import Metric  #16 (line in Coconut source)
from prelude.Prometheus.Metric import Sample  #16 (line in Coconut source)
from prelude.Prometheus.Metric import SampleGroup  #16 (line in Coconut source)
from prelude.Prometheus.Metric import SampleType  #16 (line in Coconut source)
from prelude.Prometheus.Metric.Observer import _timed  #23 (line in Coconut source)
from prelude.Prometheus.MonadMonitor import doIO  #24 (line in Coconut source)


class Counter(_coconut.NamedTuple("Counter", [("counterValue", 'IORef[float]')])):  #27 (line in Coconut source)
    """
    newtype Counter
    """  #30 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('counterValue',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        counterValue: IORef[float]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (counterValue,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __show__(self) -> str:  #32 (line in Coconut source)
        return "<Counter>"  #32 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('counterValue',))  #32 (line in Coconut source)

@_coconut_tco  #35 (line in Coconut source)
def _change(ref: IORef[float], func: _coconut.typing.Callable[[float], float]) -> T.Any:  #35 (line in Coconut source)
    return _coconut_tail_call_of(doIO)(atomicModifyIORef(ref, lambda x: (func(x), ())))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #35 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #39 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def _number(  #39 (line in Coconut source)
    wrap: _coconut.typing.Callable[[IORef[float]], _coconut_typevar_M_0],  #40 (line in Coconut source)
    tp: SampleType,  #41 (line in Coconut source)
    info: Info  #42 (line in Coconut source)
    ) -> Metric[_coconut_typevar_M_0]:  #43 (line in Coconut source)
    """A metric that's one number."""  #44 (line in Coconut source)

    @do  #46 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "_coconut_typevar_M_0": lambda: not TYPE_CHECKING and _coconut_typevar_M_0, "SampleGroup": lambda: not TYPE_CHECKING and SampleGroup})  #47 (line in Coconut source)
    async def made() -> IO[(_coconut.typing.Tuple[_coconut_typevar_M_0, IO[_coconut.typing.Sequence[SampleGroup]]])]:  #47 (line in Coconut source)
        ref = await newIORef(0.0)  #48 (line in Coconut source)
        return pure((wrap(ref), fmap(  #49 (line in Coconut source)
            lambda value: [  #50 (line in Coconut source)
                SampleGroup(  #51 (line in Coconut source)
                    info, tp, [Sample(info.metricName, [], show(value).encode()),]),],  #52 (line in Coconut source)
            readIORef(ref))))  #55 (line in Coconut source)


    return _coconut_tail_call_of(checkInfo)(info, Metric(made()))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #39 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def counter(info: Info) -> Metric[Counter]:  #61 (line in Coconut source)
    """
    counter :: Info -> Metric Counter
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_number)(Counter, CounterType(), info)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counter)  #61 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def incCounter(c: Counter) -> T.Any:  #68 (line in Coconut source)
    """
    incCounter :: MonadMonitor m => Counter -> m ()
    -- adds 1
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_change)(c.counterValue, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incCounter)  #68 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def addCounter(c: Counter, x: float) -> T.Any:  #76 (line in Coconut source)
        """
    addCounter :: MonadMonitor m => Counter -> Double -> m Bool
    -- adds a number, unless it's negative, which gives False
    """  #76 (line in Coconut source)

        if x < 0:  #82 (line in Coconut source)
            return pure(False)  #82 (line in Coconut source)
        return fmap(const(True), _change(c.counterValue, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #83 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('0 c, x', {"c": 'Counter', "x": 'float', "return": 'T.Any'})  #76 (line in Coconut source)
    def addCounter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    addCounter :: MonadMonitor m => Counter -> Double -> m Bool
    -- adds a number, unless it's negative, which gives False
    """  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                if x < 0:  #82 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(False)  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_0 = False  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                c = _coconut_match_set_name_c  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(const(True), _change(c.counterValue, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #83 (line in Coconut source)



        if _coconut_match_check_0 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addCounter', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def unsafeAddCounter(c: Counter, x: float) -> T.Any:  #86 (line in Coconut source)
        """
    unsafeAddCounter :: MonadMonitor m => Counter -> Double -> m ()
    -- adds a number, which is an error if it's negative
    """  #86 (line in Coconut source)

        if x < 0:  #92 (line in Coconut source)
            return error(f"Tried to add negative value to counter: {show(x)}")  #93 (line in Coconut source)
        return _change(c.counterValue, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #94 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 c, x', {"c": 'Counter', "x": 'float', "return": 'T.Any'})  #86 (line in Coconut source)
    def unsafeAddCounter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    unsafeAddCounter :: MonadMonitor m => Counter -> Double -> m ()
    -- adds a number, which is an error if it's negative
    """  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)
                if x < 0:  #92 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"Tried to add negative value to counter: {show(x)}")  #93 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut_match_check_1 = False  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #94 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_4  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                c = _coconut_match_set_name_c  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)

                return _coconut_tail_call_of(_change)(c.counterValue, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #94 (line in Coconut source)



        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unsafeAddCounter', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def addDurationToCounter(c: Counter, action: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #97 (line in Coconut source)
    """
    addDurationToCounter :: (MonadIO m, MonadMonitor m) => Counter -> m a -> m a
    -- adds how many seconds an action takes
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_timed)(action, _coconut_partial(addCounter, c))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDurationToCounter)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def getCounter(c: Counter) -> IO[float]:  #105 (line in Coconut source)
    """
    getCounter :: MonadIO m => Counter -> m Double
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(readIORef)(c.counterValue)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCounter)  #105 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def countExceptions(c: Counter, action: _coconut_typevar_M_2) -> _coconut_typevar_M_2:  #112 (line in Coconut source)
    """
    countExceptions :: (MonadCatch m, MonadMonitor m) => Counter -> m a -> m a
    -- adds 1 if an action throws an exception, which goes on
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(onException)(action, incCounter(c))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countExceptions)  #112 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "Counter",  #121 (line in Coconut source)
    "counter",  #122 (line in Coconut source)
    "incCounter",  #123 (line in Coconut source)
    "addCounter",  #124 (line in Coconut source)
    "unsafeAddCounter",  #125 (line in Coconut source)
    "addDurationToCounter",  #126 (line in Coconut source)
    "getCounter",  #127 (line in Coconut source)
    "countExceptions"]  #128 (line in Coconut source)
