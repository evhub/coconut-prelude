#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf26a2c0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Comonad/Store/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad.Store: the store comonad, a function from positions to
values together with a position in focus (a "pointed array", or a cursor
into a space). extend runs a function at every position, which is how
cellular automata are written:

    rule = w => peeks(.-1, w) != peeks(.+1, w)
    step = extend$(rule)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.Control.Comonad import extract  #14 (line in Coconut source)
from prelude.Control.Comonad import extend  #14 (line in Coconut source)
from prelude.Control.Comonad import liftW2  #14 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import _inside  #15 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import lower  #15 (line in Coconut source)

S = T.TypeVar("S")  #17 (line in Coconut source)
A = T.TypeVar("A")  #18 (line in Coconut source)
B = T.TypeVar("B")  #19 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Store(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('accessor', 'position')  #22 (line in Coconut source)
        def __new__(cls, accessor: '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]', position: '_coconut_typevar_S_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def accessor(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def position(self) -> '_coconut_typevar_S_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Store(_coconut.NamedTuple("Store", [("accessor", '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]'), ("position", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Store(_coconut_data_fields_Store[_coconut_typevar_S_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data Store s a = Store (s -> a) s
    -- the value at each position (accessor), and the position in focus
    """  #26 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('accessor', 'position')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        accessor: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]  #22 (line in Coconut source)
        position: _coconut_typevar_S_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accessor, position,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __fmap__(  #28 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Store[_coconut_typevar_S_0, _coconut_typevar_B_0]:  #29 (line in Coconut source)
        return Store(  #28 (line in Coconut source)
            _coconut_forward_compose(self.accessor, func), self.position)  #29 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_A_0:  #32 (line in Coconut source)
        return _coconut_tail_call_of(self.accessor)(self.position)  #32 (line in Coconut source)


    def __duplicate__(self) -> Store[_coconut_typevar_S_0, Store[_coconut_typevar_S_0, _coconut_typevar_A_0]]:  #34 (line in Coconut source)
        return Store(  #34 (line in Coconut source)
            lambda s: Store(self.accessor, s), self.position)  #35 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Store[_coconut_typevar_S_0, _coconut_typevar_A_0]], _coconut_typevar_B_1]) -> Store[_coconut_typevar_S_0, _coconut_typevar_B_1]:  #38 (line in Coconut source)
        return Store(lambda s: func(Store(self.accessor, s)), self.position)  #39 (line in Coconut source)


    def __capply__(self, other: Store[_coconut_typevar_S_0, T.Any]) -> Store[_coconut_typevar_S_0, T.Any]:  #41 (line in Coconut source)
        return Store(  #42 (line in Coconut source)
            lambda s: T.cast(T.Any, self.accessor(s))(other.accessor(s)),  #43 (line in Coconut source)
            mappend(self.position, other.position))  #44 (line in Coconut source)


    def __repr__(self) -> str:  #47 (line in Coconut source)
        return f"Store(<function>, {self.position!r})"  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accessor', 'position'))  #47 (line in Coconut source)

class StoreT(_coconut.collections.namedtuple("StoreT", ('accessors', 'position'))):  #50 (line in Coconut source)
    """
    data StoreT s w a = StoreT (w (s -> a)) s
    -- the store comonad transformer (the functions below work on it too)
    """  #54 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('accessors', 'position')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accessors, position,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    @property  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def accessor(self) -> _coconut.typing.Callable[[T.Any], T.Any]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(extract)(self.accessors)  #56 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> StoreT:  #58 (line in Coconut source)
        return StoreT(  #58 (line in Coconut source)
            fmap(lambda get: _coconut_base_compose(get, (func, 0, False)), self.accessors), self.position)  #59 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __extract__(self) -> T.Any:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.accessor)(self.position)  #62 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> StoreT:  #64 (line in Coconut source)
        return StoreT(  #65 (line in Coconut source)
            extend(lambda accessors: (lambda s: func(StoreT(accessors, s))), self.accessors),  #66 (line in Coconut source)
            self.position)  #67 (line in Coconut source)


    def __capply__(self, other: StoreT) -> StoreT:  #70 (line in Coconut source)
        return StoreT(  #71 (line in Coconut source)
            liftW2(lambda f, x: (lambda s: f(s)(x(s))), self.accessors, other.accessors),  #72 (line in Coconut source)
            mappend(self.position, other.position))  #73 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __lower__(self) -> T.Any:  #76 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(lambda get: get(self.position), self.accessors)  #76 (line in Coconut source)


    def __cohoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> StoreT:  #78 (line in Coconut source)
        return StoreT(  #78 (line in Coconut source)
            nat(self.accessors), self.position)  #79 (line in Coconut source)


    def __repr__(self) -> str:  #82 (line in Coconut source)
        return f"StoreT(<...>, {self.position!r})"  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accessors', 'position'))  #82 (line in Coconut source)

def runStoreT(w: StoreT) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #85 (line in Coconut source)
    """
    runStoreT :: StoreT s w a -> (w (s -> a), s)
    """  #88 (line in Coconut source)
    return (w.accessors, w.position)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStoreT)  #85 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #92 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    AnyStore = _coconut.TypeAliasType("AnyStore", '_coconut.typing.Union[Store[_coconut_typevar_S_1, _coconut_typevar_A_1], StoreT]', type_params=(_coconut_typevar_S_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    AnyStore = _coconut_type_alias('AnyStore', '_coconut.typing.Union[Store[_coconut_typevar_S_1, _coconut_typevar_A_1], StoreT]', _coconut.globals(), None, None, (_coconut_typevar_S_1, _coconut_typevar_A_1,))  #92 (line in Coconut source)



_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)

def store(accessor: _coconut.typing.Callable[[_coconut_typevar_S_2], _coconut_typevar_A_2], position: _coconut_typevar_S_2) -> Store[_coconut_typevar_S_2, _coconut_typevar_A_2]:  #95 (line in Coconut source)
    """
    store :: (s -> a) -> s -> Store s a
    """  #98 (line in Coconut source)
    return Store(accessor, position)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store)  #95 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #102 (line in Coconut source)

def runStore(w: Store[_coconut_typevar_S_3, _coconut_typevar_A_3]) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_3], _coconut_typevar_A_3], _coconut_typevar_S_3]):  #102 (line in Coconut source)
    """
    runStore :: Store s a -> (s -> a, s)
    """  #105 (line in Coconut source)
    return (w.accessor, w.position)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStore)  #102 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    _coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #109 (line in Coconut source)
    @_coconut.typing.overload  #109 (line in Coconut source)
    def pos(w: Store[_coconut_typevar_S_4, T.Any]) -> _coconut_typevar_S_4:  #109 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #109 (line in Coconut source)

        return _inside("accessor", w).position  #117 (line in Coconut source)


    @_coconut.typing.overload  #109 (line in Coconut source)
    def pos(w: T.Any) -> T.Any:  #109 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #109 (line in Coconut source)

        return _inside("accessor", w).position  #117 (line in Coconut source)


    def pos(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_match_params('0 w')  #109 (line in Coconut source)
    def pos(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #109 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #117 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                w = _coconut_match_set_name_w  #117 (line in Coconut source)

                return _inside("accessor", w).position  #117 (line in Coconut source)



        if _coconut_match_check_0 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pos[S]', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




if TYPE_CHECKING:  #120 (line in Coconut source)
    _coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #120 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #120 (line in Coconut source)
    @_coconut.typing.overload  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def peek(s: _coconut_typevar_S_5, w: Store[_coconut_typevar_S_5, _coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #120 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #120 (line in Coconut source)

        return _inside("accessor", w).accessor(s)  #127 (line in Coconut source)


    @_coconut.typing.overload  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def peek(s: T.Any, w: T.Any) -> T.Any:  #120 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #120 (line in Coconut source)

        return _inside("accessor", w).accessor(s)  #127 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def peek(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #120 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 s, w')  #120 (line in Coconut source)
    def peek(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #120 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_1:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #127 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #127 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #127 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_2  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                s = _coconut_match_set_name_s  #127 (line in Coconut source)
                w = _coconut_match_set_name_w  #127 (line in Coconut source)

                return _coconut_tail_call_of(_inside("accessor", w).accessor)(s)  #127 (line in Coconut source)



        if _coconut_match_check_1 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def peek[S, A]', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




@_coconut_tco  #130 (line in Coconut source)
def peeks(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    peeks :: ComonadStore s w => (s -> s) -> w a -> a
    -- the value at func(position), relative to the focus
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(peek)(func(pos(w)), w)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peeks)  #130 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", bound='_coconut.typing.Union[Store[T.Any, T.Any], StoreT]', infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def seek(s: T.Any, w: _coconut_typevar_W_0) -> _coconut_typevar_W_0:  #138 (line in Coconut source)
    """
    seek :: s -> Store s a -> Store s a
    -- moves the focus to s
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(w._replace)(position=s)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seek)  #138 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", bound='_coconut.typing.Union[Store[T.Any, T.Any], StoreT]', infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def seeks(func: _coconut.typing.Callable[[T.Any], T.Any], w: _coconut_typevar_W_1) -> _coconut_typevar_W_1:  #146 (line in Coconut source)
    """
    seeks :: (s -> s) -> Store s a -> Store s a
    -- moves the focus to func(position)
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(w._replace)(position=func(w.position))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seeks)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def experiment(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #154 (line in Coconut source)
    """
    experiment :: (Functor f, ComonadStore s w) => (s -> f s) -> w a -> f a
    -- the values at the positions func gives (relative to the focus)
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(peek, {1: w}, 2, ()), func(pos(w)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(experiment)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def lowerPos(w: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    lowerPos :: (ComonadTrans t, ComonadStore s w) => t w a -> s
    -- pos, of the comonad inside a transformer
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(pos)(lower(w))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerPos)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def lowerPeek(s: T.Any, w: T.Any) -> T.Any:  #170 (line in Coconut source)
    """
    lowerPeek :: (ComonadTrans t, ComonadStore s w) => s -> t w a -> a
    -- peek, of the comonad inside a transformer
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(peek)(s, lower(w))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerPeek)  #170 (line in Coconut source)


__all__ = [  #178 (line in Coconut source)
    "Store",  #179 (line in Coconut source)
    "store",  #180 (line in Coconut source)
    "runStore",  #181 (line in Coconut source)
    "pos",  #182 (line in Coconut source)
    "peek",  #183 (line in Coconut source)
    "peeks",  #184 (line in Coconut source)
    "seek",  #185 (line in Coconut source)
    "seeks",  #186 (line in Coconut source)
    "experiment",  #187 (line in Coconut source)
    "lowerPos",  #188 (line in Coconut source)
    "lowerPeek",  #189 (line in Coconut source)
    "StoreT",  #190 (line in Coconut source)
    "runStoreT"]  #191 (line in Coconut source)
