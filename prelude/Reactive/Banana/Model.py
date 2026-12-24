#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbede7f59

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Reactive/Banana/Model.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Reactive.Banana.Model: what events and behaviors mean, as sequences with an
entry for each moment. It's for understanding (and testing) the real ones.

An Event is a function from a time (0, 1, ...) to Maybe a value, a Behavior
one from a time to a value, and a Moment one from the time that it's done at.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)


#: type Time = Int
if TYPE_CHECKING:  #16 (line in Coconut source)
    Time = _coconut.TypeAliasType("Time", 'int')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Time = _coconut_type_alias('Time', 'int', _coconut.globals())  #16 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.typing.Tuple['_coconut.typing.Callable[[Time], Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __match_args__ = ('unE',)  #19 (line in Coconut source)
        def __new__(cls, unE: '_coconut.typing.Callable[[Time], Maybe[_coconut_typevar_A_0]]'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def unE(self) -> '_coconut.typing.Callable[[Time], Maybe[_coconut_typevar_A_0]]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.typing.NamedTuple("Event", [("unE", '_coconut.typing.Callable[[Time], Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Event(_coconut_data_fields_Event[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
    """
    newtype Event a = E {unE :: [Maybe a]}
    """  #22 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('unE',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        unE: _coconut.typing.Callable[[Time], Maybe[_coconut_typevar_A_0]]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unE,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Event[_coconut_typevar_B_0]:  #23 (line in Coconut source)
        return Event(lambda time: self.unE(time).__fmap__(func))  #23 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unE',))  #23 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Behavior(_coconut.typing.Tuple['_coconut.typing.Callable[[Time], _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #26 (line in Coconut source)
        __match_args__ = ('unB',)  #26 (line in Coconut source)
        def __new__(cls, unB: '_coconut.typing.Callable[[Time], _coconut_typevar_A_1]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def unB(self) -> '_coconut.typing.Callable[[Time], _coconut_typevar_A_1]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_Behavior(_coconut.typing.NamedTuple("Behavior", [("unB", '_coconut.typing.Callable[[Time], _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class Behavior(_coconut_data_fields_Behavior[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #26 (line in Coconut source)
    """
    newtype Behavior a = B {unB :: [a]}
    """  #29 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('unB',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        unB: _coconut.typing.Callable[[Time], _coconut_typevar_A_1]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unB,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @staticmethod  #30 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Behavior[_coconut_typevar_B_1]:  #31 (line in Coconut source)
        return Behavior(const(x))  #31 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> Behavior[_coconut_typevar_B_2]:  #33 (line in Coconut source)
        return Behavior(_coconut_base_compose(self.unB, (func, 0, False)))  #33 (line in Coconut source)


    def __ap__(self, other: Behavior[T.Any]) -> Behavior[T.Any]:  #35 (line in Coconut source)
        return Behavior(  #35 (line in Coconut source)
            lambda time: T.cast(T.Any, self.unB(time))(other.unB(time)))  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unB',))  #35 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Moment(_coconut.typing.Tuple['_coconut.typing.Callable[[Time], _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #40 (line in Coconut source)
        __match_args__ = ('unM',)  #40 (line in Coconut source)
        def __new__(cls, unM: '_coconut.typing.Callable[[Time], _coconut_typevar_A_2]'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def unM(self) -> '_coconut.typing.Callable[[Time], _coconut_typevar_A_2]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Moment(_coconut.typing.NamedTuple("Moment", [("unM", '_coconut.typing.Callable[[Time], _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Moment(_coconut_data_fields_Moment[_coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #40 (line in Coconut source)
    """
    newtype Moment a = M {unM :: Time -> a}
    """  #43 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('unM',)  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        unM: _coconut.typing.Callable[[Time], _coconut_typevar_A_2]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unM,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    @staticmethod  #44 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> Moment[_coconut_typevar_B_3]:  #45 (line in Coconut source)
        return Moment(const(x))  #45 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_4]) -> Moment[_coconut_typevar_B_4]:  #47 (line in Coconut source)
        return Moment(_coconut_base_compose(self.unM, (func, 0, False)))  #47 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], Moment[_coconut_typevar_B_5]]) -> Moment[_coconut_typevar_B_5]:  #49 (line in Coconut source)
        return Moment(  #49 (line in Coconut source)
            lambda time: ((asTypeOf)(func(self.unM(time)), _nullMoment)).unM(time))  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unM',))  #49 (line in Coconut source)

_nullMoment: Moment[T.Any] = Moment(const(None))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #57 (line in Coconut source)

def interpret(func: _coconut.typing.Callable[[Event[_coconut_typevar_A_3]], Moment[Event[_coconut_typevar_B_6]]], inputs: _coconut.typing.Sequence[Maybe[_coconut_typevar_A_3]]) -> T.List[Maybe[_coconut_typevar_B_6]]:  #57 (line in Coconut source)
    """
    interpret :: (Event a -> Moment (Event b)) -> [Maybe a] -> [Maybe b]
    """  #60 (line in Coconut source)
    _coconut_where_incoming_0 = Event(lambda time: inputs[time] if time < len(inputs) else nothing)  #62 (line in Coconut source)


#: never :: Event a
    return list(map(((asTypeOf)(func(_coconut_where_incoming_0), _nullMoment)).unM(0).unE, range(len(inputs))))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpret)  #57 (line in Coconut source)


never: Event[T.Any] = Event(const(nothing))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def unionWith(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], one: Event[_coconut_typevar_A_4], other: Event[_coconut_typevar_A_4]) -> Event[_coconut_typevar_A_4]:  #69 (line in Coconut source)
    """
    unionWith :: (a -> a -> a) -> Event a -> Event a -> Event a
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(mergeWith)(ident, ident, func, one, other)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #69 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #76 (line in Coconut source)

def mergeWith(  #76 (line in Coconut source)
    this: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], that: _coconut.typing.Callable[[_coconut_typevar_B_7], _coconut_typevar_C_0], these: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_7], _coconut_typevar_C_0], one: Event[_coconut_typevar_A_5], other: Event[_coconut_typevar_B_7],  #77 (line in Coconut source)
    ) -> Event[_coconut_typevar_C_0]:  #78 (line in Coconut source)
    """
    mergeWith :: (a -> c) -> (b -> c) -> (a -> b -> c) -> Event a -> Event b -> Event c
    """  #81 (line in Coconut source)
    return Event(lambda time: _merging(this, that, these, one.unE(time), other.unE(time)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeWith)  #76 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #85 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #85 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _merging(this: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_C_1], that: _coconut.typing.Callable[[_coconut_typevar_B_8], _coconut_typevar_C_1], these: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_8], _coconut_typevar_C_1], x: Maybe[_coconut_typevar_A_6], y: Maybe[_coconut_typevar_B_8]) -> Maybe[_coconut_typevar_C_1]:  #85 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #87 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Just)(x)[0]  #87 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(y)[0]  #87 (line in Coconut source)
            return Just(these(_coconut_case_x_0, _coconut_case_y_0))  #87 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #88 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(Just)(x)[0]  #88 (line in Coconut source)
            return Just(this(_coconut_case_x_1))  #88 (line in Coconut source)
        if _coconut.isinstance(y, Just):  #89 (line in Coconut source)
            _coconut_case_y_1 = _coconut.fields_of(Just)(y)[0]  #89 (line in Coconut source)
            return Just(that(_coconut_case_y_1))  #89 (line in Coconut source)
        return nothing  #90 (line in Coconut source)


else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('5 this, that, these, x, y')  #86 (line in Coconut source)
    def _merging(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("these" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_these = _coconut_match_args[2]  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #87 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[4]  #87 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                these = _coconut_match_set_name_these  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)

                return _coconut_tail_call_of(Just)(these(x, y))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("this" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_this = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #88 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                this = _coconut_match_set_name_this  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)

                return _coconut_tail_call_of(Just)(this(x))  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("that" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                _coconut_match_set_name_that = _coconut_match_args[1]  #89 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #89 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                that = _coconut_match_set_name_that  #89 (line in Coconut source)
                y = _coconut_match_set_name_y  #89 (line in Coconut source)

                return _coconut_tail_call_of(Just)(that(y))  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 5:  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)

                return nothing  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merging[A, B, C]:', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #93 (line in Coconut source)

def filterJust(event: Event[Maybe[_coconut_typevar_A_7]]) -> Event[_coconut_typevar_A_7]:  #93 (line in Coconut source)
    """
    filterJust :: Event (Maybe a) -> Event a
    """  #96 (line in Coconut source)
    return Event(lambda time: event.unE(time).__bind__(ident))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterJust)  #93 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #100 (line in Coconut source)

def apply(behavior: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_9]], event: Event[_coconut_typevar_A_8]) -> Event[_coconut_typevar_B_9]:  #100 (line in Coconut source)
    """
    apply :: Behavior (a -> b) -> Event a -> Event b
    """  #103 (line in Coconut source)
    return Event(lambda time: event.unE(time).__fmap__(behavior.unB(time)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #100 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #107 (line in Coconut source)

def stepper(initial: _coconut_typevar_A_9, event: Event[_coconut_typevar_A_9]) -> Moment[Behavior[_coconut_typevar_A_9]]:  #107 (line in Coconut source)
    """
    stepper :: a -> Event a -> Moment (Behavior a)
    -- the last value from before a time, but not from before the stepper was made
    """  #111 (line in Coconut source)
    return Moment(lambda start: Behavior(lambda time: next(  #112 (line in Coconut source)
        (x.x for x in map(event.unE, reversed(range(start, time))) if (isinstance)(x, Just)), initial)))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepper)  #107 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #117 (line in Coconut source)

def accumE(initial: _coconut_typevar_A_10, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_A_10]]) -> Moment[Event[_coconut_typevar_A_10]]:  #117 (line in Coconut source)
    """
    accumE :: a -> Event (a -> a) -> Moment (Event a)
    """  #120 (line in Coconut source)
    return Moment(lambda start: Event(lambda time: (  #121 (line in Coconut source)
        event.unE(time).__fmap__(lambda func: func(  #122 (line in Coconut source)
            reduce(lambda x, now: _applied(event.unE(now), x), range(start, time), initial)  #123 (line in Coconut source)
        )) if time >= start else nothing)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumE)  #117 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def _applied(change: Maybe[_coconut.typing.Callable[[T.Any], T.Any]], x: T.Any) -> T.Any:  #128 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        if _coconut.isinstance(change, Just):  #130 (line in Coconut source)
            func = _coconut.fields_of(Just)(change)[0]  #130 (line in Coconut source)
            return func(x)  #130 (line in Coconut source)
        return x  #131 (line in Coconut source)


else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('1 change, x', {"change": 'Maybe[_coconut.typing.Callable[[T.Any], T.Any]]', "x": 'T.Any', "return": 'T.Any'})  #129 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #130 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #130 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                func = _coconut_match_set_name_func  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return x  #131 (line in Coconut source)



        if _coconut_match_check_1 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied:', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #134 (line in Coconut source)

def valueB(behavior: Behavior[_coconut_typevar_A_11]) -> Moment[_coconut_typevar_A_11]:  #134 (line in Coconut source)
    """
    valueB :: Behavior a -> Moment a
    """  #137 (line in Coconut source)
    return Moment(behavior.unB)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueB)  #134 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #141 (line in Coconut source)

def observeE(event: Event[Moment[_coconut_typevar_A_12]]) -> Event[_coconut_typevar_A_12]:  #141 (line in Coconut source)
    """
    observeE :: Event (Moment a) -> Event a
    """  #144 (line in Coconut source)
    return Event(lambda time: event.unE(time).__fmap__(lambda m: m.unM(time)))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeE)  #141 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def switchE(event: Event[_coconut_typevar_A_13], events: Event[Event[_coconut_typevar_A_13]]) -> Moment[Event[_coconut_typevar_A_13]]:  #148 (line in Coconut source)
    """
    switchE :: Event a -> Event (Event a) -> Moment (Event a)
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(stepper(event, events).__fmap__)(lambda current: Event(lambda time: current.unB(time).unE(time)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switchE)  #148 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def switchB(behavior: Behavior[_coconut_typevar_A_14], event: Event[Behavior[_coconut_typevar_A_14]]) -> Moment[Behavior[_coconut_typevar_A_14]]:  #155 (line in Coconut source)
    """
    switchB :: Behavior a -> Event (Behavior a) -> Moment (Behavior a)
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(stepper(behavior, event).__fmap__)(lambda current: Behavior(lambda time: current.unB(time).unB(time)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switchB)  #155 (line in Coconut source)


__all__ = [  #162 (line in Coconut source)
    "Time",  #163 (line in Coconut source)
    "Event",  #164 (line in Coconut source)
    "Behavior",  #165 (line in Coconut source)
    "Moment",  #166 (line in Coconut source)
    "interpret",  #167 (line in Coconut source)
    "never",  #168 (line in Coconut source)
    "unionWith",  #169 (line in Coconut source)
    "mergeWith",  #170 (line in Coconut source)
    "filterJust",  #171 (line in Coconut source)
    "apply",  #172 (line in Coconut source)
    "stepper",  #173 (line in Coconut source)
    "accumE",  #174 (line in Coconut source)
    "valueB",  #175 (line in Coconut source)
    "observeE",  #176 (line in Coconut source)
    "switchE",  #177 (line in Coconut source)
    "switchB"]  #178 (line in Coconut source)
