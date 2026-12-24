#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb386586

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #37 (line in Coconut source)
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
    class _coconut_data_fields_Store(_coconut.typing.NamedTuple("Store", [("accessor", '_coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]'), ("position", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        accessor: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_0]  #22 (line in Coconut source)
        position: _coconut_typevar_S_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accessor, position,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __fmap__(  #27 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Store[_coconut_typevar_S_0, _coconut_typevar_B_0]:  #28 (line in Coconut source)
        return Store(  #27 (line in Coconut source)
            _coconut_forward_compose(self.accessor, func), self.position)  #28 (line in Coconut source)


    @_coconut_tco  #31 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_A_0:  #31 (line in Coconut source)
        return _coconut_tail_call_of(self.accessor)(self.position)  #31 (line in Coconut source)


    def __duplicate__(self) -> Store[_coconut_typevar_S_0, Store[_coconut_typevar_S_0, _coconut_typevar_A_0]]:  #33 (line in Coconut source)
        return Store(  #33 (line in Coconut source)
            lambda s: Store(self.accessor, s), self.position)  #34 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Store[_coconut_typevar_S_0, _coconut_typevar_A_0]], _coconut_typevar_B_1]) -> Store[_coconut_typevar_S_0, _coconut_typevar_B_1]:  #37 (line in Coconut source)
        return Store(lambda s: func(Store(self.accessor, s)), self.position)  #38 (line in Coconut source)


    def __capply__(self, other: Store[_coconut_typevar_S_0, T.Any]) -> Store[_coconut_typevar_S_0, T.Any]:  #40 (line in Coconut source)
        return Store(  #41 (line in Coconut source)
            lambda s: T.cast(T.Any, self.accessor(s))(other.accessor(s)),  #42 (line in Coconut source)
            mappend(self.position, other.position))  #43 (line in Coconut source)


    def __repr__(self) -> str:  #46 (line in Coconut source)
        return f"Store(<function>, {self.position!r})"  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accessor', 'position'))  #46 (line in Coconut source)

class StoreT(_coconut.collections.namedtuple("StoreT", ('accessors', 'position'))):  #49 (line in Coconut source)
    """
    data StoreT s w a = StoreT (w (s -> a)) s
    -- the store comonad transformer (the functions below work on it too)
    """  #53 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('accessors', 'position')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accessors, position,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @property  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def accessor(self) -> _coconut.typing.Callable[[T.Any], T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(extract)(self.accessors)  #55 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> StoreT:  #57 (line in Coconut source)
        return StoreT(  #57 (line in Coconut source)
            fmap(lambda get: _coconut_base_compose(get, (func, 0, False)), self.accessors), self.position)  #58 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __extract__(self) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call_of(self.accessor)(self.position)  #61 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> StoreT:  #63 (line in Coconut source)
        return StoreT(  #64 (line in Coconut source)
            extend(lambda accessors: (lambda s: func(StoreT(accessors, s))), self.accessors),  #65 (line in Coconut source)
            self.position)  #66 (line in Coconut source)


    def __capply__(self, other: StoreT) -> StoreT:  #69 (line in Coconut source)
        return StoreT(  #70 (line in Coconut source)
            liftW2(lambda f, x: (lambda s: f(s)(x(s))), self.accessors, other.accessors),  #71 (line in Coconut source)
            mappend(self.position, other.position))  #72 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __lower__(self) -> T.Any:  #75 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(lambda get: get(self.position), self.accessors)  #75 (line in Coconut source)


    def __cohoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> StoreT:  #77 (line in Coconut source)
        return StoreT(  #77 (line in Coconut source)
            nat(self.accessors), self.position)  #78 (line in Coconut source)


    def __repr__(self) -> str:  #81 (line in Coconut source)
        return f"StoreT(<...>, {self.position!r})"  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accessors', 'position'))  #81 (line in Coconut source)

def runStoreT(w: StoreT) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #84 (line in Coconut source)
    """
    runStoreT :: StoreT s w a -> (w (s -> a), s)
    """  #87 (line in Coconut source)
    return (w.accessors, w.position)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStoreT)  #84 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #91 (line in Coconut source)
if TYPE_CHECKING:  #91 (line in Coconut source)
    AnyStore = _coconut.TypeAliasType("AnyStore", '_coconut.typing.Union[Store[_coconut_typevar_S_1, _coconut_typevar_A_1], StoreT]', type_params=(_coconut_typevar_S_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    AnyStore = _coconut_type_alias('AnyStore', '_coconut.typing.Union[Store[_coconut_typevar_S_1, _coconut_typevar_A_1], StoreT]', _coconut.globals(), None, None, (_coconut_typevar_S_1, _coconut_typevar_A_1,))  #91 (line in Coconut source)



_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)

def store(accessor: _coconut.typing.Callable[[_coconut_typevar_S_2], _coconut_typevar_A_2], position: _coconut_typevar_S_2) -> Store[_coconut_typevar_S_2, _coconut_typevar_A_2]:  #94 (line in Coconut source)
    """
    store :: (s -> a) -> s -> Store s a
    """  #97 (line in Coconut source)
    return Store(accessor, position)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store)  #94 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #101 (line in Coconut source)

def runStore(w: Store[_coconut_typevar_S_3, _coconut_typevar_A_3]) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[_coconut_typevar_S_3], _coconut_typevar_A_3], _coconut_typevar_S_3]):  #101 (line in Coconut source)
    """
    runStore :: Store s a -> (s -> a, s)
    """  #104 (line in Coconut source)
    return (w.accessor, w.position)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStore)  #101 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    _coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #108 (line in Coconut source)
    @_coconut.typing.overload  #108 (line in Coconut source)
    def pos(w: Store[_coconut_typevar_S_4, T.Any]) -> _coconut_typevar_S_4:  #108 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #108 (line in Coconut source)

        return _inside("accessor", w).position  #116 (line in Coconut source)


    @_coconut.typing.overload  #108 (line in Coconut source)
    def pos(w: T.Any) -> T.Any:  #108 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #108 (line in Coconut source)

        return _inside("accessor", w).position  #116 (line in Coconut source)


    def pos(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #108 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    @_coconut_match_params('0 w')  #108 (line in Coconut source)
    def pos(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    pos :: ComonadStore s w => w a -> s
    -- the position in focus of a Store, or of one inside other comonad
    --  transformers
    """  #108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #116 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                w = _coconut_match_set_name_w  #116 (line in Coconut source)

                return _inside("accessor", w).position  #116 (line in Coconut source)



        if _coconut_match_check_0 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pos[S]', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    _coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #119 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #119 (line in Coconut source)
    @_coconut.typing.overload  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def peek(s: _coconut_typevar_S_5, w: Store[_coconut_typevar_S_5, _coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #119 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #119 (line in Coconut source)

        return _inside("accessor", w).accessor(s)  #126 (line in Coconut source)


    @_coconut.typing.overload  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def peek(s: T.Any, w: T.Any) -> T.Any:  #119 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #119 (line in Coconut source)

        return _inside("accessor", w).accessor(s)  #126 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def peek(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #119 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('0 s, w')  #119 (line in Coconut source)
    def peek(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    peek :: ComonadStore s w => s -> w a -> a
    -- the value at position s
    """  #119 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #126 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #126 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #126 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_2  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                s = _coconut_match_set_name_s  #126 (line in Coconut source)
                w = _coconut_match_set_name_w  #126 (line in Coconut source)

                return _coconut_tail_call_of(_inside("accessor", w).accessor)(s)  #126 (line in Coconut source)



        if _coconut_match_check_1 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def peek[S, A]', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




@_coconut_tco  #129 (line in Coconut source)
def peeks(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    peeks :: ComonadStore s w => (s -> s) -> w a -> a
    -- the value at func(position), relative to the focus
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(peek)(func(pos(w)), w)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peeks)  #129 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", bound='_coconut.typing.Union[Store[T.Any, T.Any], StoreT]', infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def seek(s: T.Any, w: _coconut_typevar_W_0) -> _coconut_typevar_W_0:  #137 (line in Coconut source)
    """
    seek :: s -> Store s a -> Store s a
    -- moves the focus to s
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(w._replace)(position=s)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seek)  #137 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", bound='_coconut.typing.Union[Store[T.Any, T.Any], StoreT]', infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def seeks(func: _coconut.typing.Callable[[T.Any], T.Any], w: _coconut_typevar_W_1) -> _coconut_typevar_W_1:  #145 (line in Coconut source)
    """
    seeks :: (s -> s) -> Store s a -> Store s a
    -- moves the focus to func(position)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(w._replace)(position=func(w.position))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seeks)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def experiment(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    experiment :: (Functor f, ComonadStore s w) => (s -> f s) -> w a -> f a
    -- the values at the positions func gives (relative to the focus)
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(peek, {1: w}, 2, ()), func(pos(w)))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(experiment)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def lowerPos(w: T.Any) -> T.Any:  #161 (line in Coconut source)
    """
    lowerPos :: (ComonadTrans t, ComonadStore s w) => t w a -> s
    -- pos, of the comonad inside a transformer
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(pos)(lower(w))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerPos)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def lowerPeek(s: T.Any, w: T.Any) -> T.Any:  #169 (line in Coconut source)
    """
    lowerPeek :: (ComonadTrans t, ComonadStore s w) => s -> t w a -> a
    -- peek, of the comonad inside a transformer
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(peek)(s, lower(w))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerPeek)  #169 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "Store",  #178 (line in Coconut source)
    "store",  #179 (line in Coconut source)
    "runStore",  #180 (line in Coconut source)
    "pos",  #181 (line in Coconut source)
    "peek",  #182 (line in Coconut source)
    "peeks",  #183 (line in Coconut source)
    "seek",  #184 (line in Coconut source)
    "seeks",  #185 (line in Coconut source)
    "experiment",  #186 (line in Coconut source)
    "lowerPos",  #187 (line in Coconut source)
    "lowerPeek",  #188 (line in Coconut source)
    "StoreT",  #189 (line in Coconut source)
    "runStoreT"]  #190 (line in Coconut source)
