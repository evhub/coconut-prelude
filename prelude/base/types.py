#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13d117c2

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's basic data types (Bool, Maybe, Either, Ordering, tuples),
the Eq and Ord type classes, and basic combinators.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import bot  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.util import deriving  #14 (line in Coconut source)


# Bool:

Bool = bool  #19 (line in Coconut source)


def not_(x: bool) -> bool:  #22 (line in Coconut source)
    """
    not_ :: Bool -> Bool
    not_ = not
    """  #26 (line in Coconut source)
    return not x  #27 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #: otherwise :: Bool  #30 (line in Coconut source)

otherwise: bool = True  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


# Eq and Ord:


class Eq(T.Protocol):  #37 (line in Coconut source)
    """
    class Eq a where
        (==), (/=) :: a -> a -> Bool
    -- Eq is just Python's __eq__ and __ne__
    """  #42 (line in Coconut source)
    def __eq__(self, other: T.Any, /) -> bool:  #43 (line in Coconut source)
        return bot  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)
class Ord(Eq, T.Protocol):  #46 (line in Coconut source)
    """
    class Eq a => Ord a where
        compare :: a -> a -> Ordering
        (<), (<=), (>), (>=) :: a -> a -> Bool
        max, min :: a -> a -> a
    -- Ord is just Python's __lt__, __le__, __gt__, and __ge__
    """  #53 (line in Coconut source)
    def __lt__(self, other: T.Any, /) -> bool:  #54 (line in Coconut source)
        return bot  #54 (line in Coconut source)

    def __le__(self, other: T.Any, /) -> bool:  #55 (line in Coconut source)
        return bot  #55 (line in Coconut source)

    def __gt__(self, other: T.Any, /) -> bool:  #56 (line in Coconut source)
        return bot  #56 (line in Coconut source)

    def __ge__(self, other: T.Any, /) -> bool:  #57 (line in Coconut source)
        return bot  #57 (line in Coconut source)


# Ordering:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)
class _coconut_case_data_Ordering(_coconut.case_data):  #63 (line in Coconut source)
    """
    data Ordering = LT | EQ | GT
        deriving (Eq, Ord, Enum, Bounded, Show, Read)
    -- the canonical instances are lt, eq, and gt
    """  #68 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)

    @staticmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __mempty__() -> Ordering:  #76 (line in Coconut source)
        return _coconut_tail_call(EQ)  #76 (line in Coconut source)



    def __mappend__(self, other: Ordering) -> Ordering:  #78 (line in Coconut source)
        return other if (isinstance)(self, EQ) else self  # type: ignore  #79 (line in Coconut source)



_coconut_case_data_Ordering.__name__ = _coconut_case_data_Ordering.__qualname__ = _coconut_py_str('Ordering')  #63 (line in Coconut source)
class LT(_coconut.collections.namedtuple("LT", ()), _coconut_case_data_Ordering, _coconut.case_data_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)

    def __bool__(self) -> bool:  #70 (line in Coconut source)
        return True  #70 (line in Coconut source)

class EQ(_coconut.collections.namedtuple("EQ", ()), _coconut_case_data_Ordering, _coconut.case_data_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)

class GT(_coconut.collections.namedtuple("GT", ()), _coconut_case_data_Ordering, _coconut.case_data_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)

    def __bool__(self) -> bool:  #73 (line in Coconut source)
        return True  #73 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    Ordering = LT | EQ | GT  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    Ordering = _coconut_case_data_Ordering  #63 (line in Coconut source)

deriving(Ord, "Enum", "Bounded", "Read")(Ordering)  #82 (line in Coconut source)

lt: Ordering = LT()  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
eq: Ordering = EQ()  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
gt: Ordering = GT()  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='Ord', infer_variance=True)  #89 (line in Coconut source)
    def compare(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> Ordering:  #89 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #89 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    @_coconut_mark_as_match  #89 (line in Coconut source)
    def compare(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #89 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #89 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #89 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #89 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #94 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #94 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                x = _coconut_sentinel  #94 (line in Coconut source)
                y = _coconut_sentinel  #94 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "y" in _coconut_match_kwargs)) == 1):  #94 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #94 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #94 (line in Coconut source)
                    y = _coconut_match_set_name_y  #94 (line in Coconut source)
            if _coconut_match_check_0 and not (x == y):  #94 (line in Coconut source)
                _coconut_match_check_0 = False  #94 (line in Coconut source)

            if _coconut_match_check_0:  #94 (line in Coconut source)

                    return eq  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #95 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                x = _coconut_sentinel  #95 (line in Coconut source)
                y = _coconut_sentinel  #95 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "x" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "y" in _coconut_match_kwargs)) == 1):  #95 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #95 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #95 (line in Coconut source)
                    y = _coconut_match_set_name_y  #95 (line in Coconut source)
            if _coconut_match_check_0 and not (x < y):  #95 (line in Coconut source)
                _coconut_match_check_0 = False  #95 (line in Coconut source)

            if _coconut_match_check_0:  #95 (line in Coconut source)

                    return lt  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #96 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_0 = True  #96 (line in Coconut source)

            if _coconut_match_check_0:  #96 (line in Coconut source)

                    return gt  #96 (line in Coconut source)



        if _coconut_match_check_0 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compare[A <: Ord]:', _coconut_match_args)  #89 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", bound='Ord', infer_variance=True)  #99 (line in Coconut source)

def max(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #99 (line in Coconut source)
    """
    max :: Ord a => a -> a -> a
    -- unlike Python's max, max takes exactly two arguments
    --  (see maximum for the maximum of a Foldable)
    """  #104 (line in Coconut source)
    return y if x <= y else x  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max)  #107 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='Ord', infer_variance=True)  #108 (line in Coconut source)

def min(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #108 (line in Coconut source)
    """
    min :: Ord a => a -> a -> a
    -- unlike Python's min, min takes exactly two arguments
    --  (see minimum for the minimum of a Foldable)
    """  #113 (line in Coconut source)
    return x if x <= y else y  #114 (line in Coconut source)


# Maybe:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min)  #119 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #120 (line in Coconut source)
class _coconut_case_data_Maybe(_coconut.case_data, _coconut.typing.Generic[_coconut_typevar_A_3]):  #120 (line in Coconut source)
    """
    data Maybe a = Nothing | Just a
        deriving (Eq, Ord, Show, Read)
    -- the canonical instance of Nothing is nothing
    """  #125 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)

    @staticmethod  #129 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def __pure__(x: T.Any) -> Maybe[T.Any]:  #130 (line in Coconut source)
        return _coconut_tail_call(Just, x)  #130 (line in Coconut source)



    @staticmethod  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def __fail__(msg: str) -> Maybe[T.Any]:  #133 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #133 (line in Coconut source)



    @staticmethod  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def __mempty__() -> Maybe[T.Any]:  #136 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #136 (line in Coconut source)



    @staticmethod  #138 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def __empty__() -> Maybe[T.Any]:  #139 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #139 (line in Coconut source)



    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #141 (line in Coconut source)

    @_coconut_tco  #141 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> Maybe[_coconut_typevar_B_0]:  #141 (line in Coconut source)
        _coconut_case_match_to_0 = self  #141 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            x = _coconut_sentinel  #142 (line in Coconut source)
        _coconut_match_temp_5 = Just  #142 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_5, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_5)  #142 (line in Coconut source)
        _coconut_case_match_check_0 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_0:  #142 (line in Coconut source)
            _coconut_case_match_check_0 = False  #142 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #142 (line in Coconut source)
                if (_coconut_match_temp_4) and (_coconut.isinstance(_coconut_case_match_to_0, Just)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #142 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #142 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #142 (line in Coconut source)
                    if _coconut_match_temp_6:  #142 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_case_match_check_0:  #142 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #142 (line in Coconut source)
                        x = _coconut_match_set_name_x  #142 (line in Coconut source)

            if not _coconut_case_match_check_0:  #142 (line in Coconut source)
                if (not _coconut_match_temp_4) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #142 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_case_match_check_0:  #142 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #142 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #142 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #142 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_0  #142 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                        if _coconut_case_match_check_0:  #142 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #142 (line in Coconut source)
                                x = _coconut_match_set_name_x  #142 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #142 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #142 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #142 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #142 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #142 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_7) < 1:  #142 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #142 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_7[0], _coconut_sentinel)  #142 (line in Coconut source)
                            if _coconut_match_temp_8 is not _coconut_sentinel:  #142 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_8  #142 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                        if _coconut_case_match_check_0:  #142 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #142 (line in Coconut source)
                                x = _coconut_match_set_name_x  #142 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
            return _coconut_tail_call(Just, func(x))  #142 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
                return _coconut_tail_call(Nothing)  #143 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut.match_already_handled()  #141 (line in Coconut source)

        raise _coconut_MatchError('def __fmap__[B](self, func: A -> B) -> Maybe[B] = match self:', _coconut_case_match_to_0)  #141 (line in Coconut source)



    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #145 (line in Coconut source)

    @_coconut_tco  #145 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> Maybe[_coconut_typevar_B_1]:  #145 (line in Coconut source)
        _coconut_case_match_to_1 = self  #145 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            x = _coconut_sentinel  #146 (line in Coconut source)
        _coconut_match_temp_10 = Just  #146 (line in Coconut source)
        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_10, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_10)  #146 (line in Coconut source)
        _coconut_case_match_check_1 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_1:  #146 (line in Coconut source)
            _coconut_case_match_check_1 = False  #146 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
                if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_1, Just)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_1[0]  #146 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #146 (line in Coconut source)
                    if _coconut_match_temp_11:  #146 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #146 (line in Coconut source)
                if _coconut_case_match_check_1:  #146 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #146 (line in Coconut source)
                        x = _coconut_match_set_name_x  #146 (line in Coconut source)

            if not _coconut_case_match_check_1:  #146 (line in Coconut source)
                if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_1, Just)):  #146 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #146 (line in Coconut source)
                if _coconut_case_match_check_1:  #146 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #146 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #146 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #146 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_1  #146 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #146 (line in Coconut source)
                        if _coconut_case_match_check_1:  #146 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #146 (line in Coconut source)
                                x = _coconut_match_set_name_x  #146 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #146 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #146 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #146 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #146 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #146 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) < 1:  #146 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #146 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_12[0], _coconut_sentinel)  #146 (line in Coconut source)
                            if _coconut_match_temp_13 is not _coconut_sentinel:  #146 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_13  #146 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #146 (line in Coconut source)
                        if _coconut_case_match_check_1:  #146 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #146 (line in Coconut source)
                                x = _coconut_match_set_name_x  #146 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #146 (line in Coconut source)
            return _coconut_tail_call(func, x)  #146 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #147 (line in Coconut source)
            _coconut_case_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
                return _coconut_tail_call(Nothing)  #147 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut.match_already_handled()  #145 (line in Coconut source)

        raise _coconut_MatchError('def __bind__[B](self, func: A -> Maybe[B]) -> Maybe[B] = match self:', _coconut_case_match_to_1)  #145 (line in Coconut source)



    @_coconut_tco  #149 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> Maybe[_coconut_typevar_A_3]:  #149 (line in Coconut source)
        _coconut_case_match_to_2 = (self, other)  #149 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_match_temp_14 = False  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            x = _coconut_sentinel  #150 (line in Coconut source)
            y = _coconut_sentinel  #150 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence)) and (_coconut.len(_coconut_case_match_to_2) == 2):  #150 (line in Coconut source)
            _coconut_match_temp_14 = _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)  #150 (line in Coconut source)
            _coconut_match_temp_16 = Just  #150 (line in Coconut source)
            _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #150 (line in Coconut source)
            _coconut_match_temp_21 = Just  #150 (line in Coconut source)
            _coconut_match_temp_20 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #150 (line in Coconut source)
            _coconut_case_match_check_2 = True  #150 (line in Coconut source)
        if _coconut_case_match_check_2:  #150 (line in Coconut source)
            _coconut_case_match_check_2 = False  #150 (line in Coconut source)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #150 (line in Coconut source)
                if (_coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_2[0], Just)) and (_coconut.len(_coconut_case_match_to_2[0]) >= 1):  #150 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_2[0][0]  #150 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut.len(_coconut_case_match_to_2[0]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2[0], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2[0], "_coconut_data_defaults", {}) and _coconut_case_match_to_2[0][i] == _coconut.getattr(_coconut_case_match_to_2[0], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2[0], "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2[0], "__match_args__") else _coconut.len(_coconut_case_match_to_2[0]) == 1  #150 (line in Coconut source)
                    if _coconut_match_temp_17:  #150 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                if _coconut_case_match_check_2:  #150 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #150 (line in Coconut source)
                        x = _coconut_match_set_name_x  #150 (line in Coconut source)

            if not _coconut_case_match_check_2:  #150 (line in Coconut source)
                if (not _coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_2[0], Just)):  #150 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                if _coconut_case_match_check_2:  #150 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #150 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #150 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #150 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2[0]) in _coconut_self_match_types:  #150 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_2[0]  #150 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                        if _coconut_case_match_check_2:  #150 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #150 (line in Coconut source)
                                x = _coconut_match_set_name_x  #150 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #150 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #150 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2[0]) in _coconut_self_match_types:  #150 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #150 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_18, _coconut.tuple):  #150 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #150 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_18) < 1:  #150 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_18),))  #150 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.getattr(_coconut_case_match_to_2[0], _coconut_match_temp_18[0], _coconut_sentinel)  #150 (line in Coconut source)
                            if _coconut_match_temp_19 is not _coconut_sentinel:  #150 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_19  #150 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                        if _coconut_case_match_check_2:  #150 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #150 (line in Coconut source)
                                x = _coconut_match_set_name_x  #150 (line in Coconut source)




        if _coconut_case_match_check_2:  #150 (line in Coconut source)
            _coconut_case_match_check_2 = False  #150 (line in Coconut source)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #150 (line in Coconut source)
                if (_coconut_match_temp_20) and (_coconut.isinstance(_coconut_case_match_to_2[1], Just)) and (_coconut.len(_coconut_case_match_to_2[1]) >= 1):  #150 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_2[1][0]  #150 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut.len(_coconut_case_match_to_2[1]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2[1], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2[1], "_coconut_data_defaults", {}) and _coconut_case_match_to_2[1][i] == _coconut.getattr(_coconut_case_match_to_2[1], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2[1], "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2[1], "__match_args__") else _coconut.len(_coconut_case_match_to_2[1]) == 1  #150 (line in Coconut source)
                    if _coconut_match_temp_22:  #150 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                if _coconut_case_match_check_2:  #150 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #150 (line in Coconut source)
                        y = _coconut_match_set_name_y  #150 (line in Coconut source)

            if not _coconut_case_match_check_2:  #150 (line in Coconut source)
                if (not _coconut_match_temp_20) and (_coconut.isinstance(_coconut_case_match_to_2[1], Just)):  #150 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                if _coconut_case_match_check_2:  #150 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #150 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #150 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #150 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2[1]) in _coconut_self_match_types:  #150 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_case_match_to_2[1]  #150 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                        if _coconut_case_match_check_2:  #150 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #150 (line in Coconut source)
                                y = _coconut_match_set_name_y  #150 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #150 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #150 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2[1]) in _coconut_self_match_types:  #150 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #150 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple):  #150 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #150 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_23) < 1:  #150 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_23),))  #150 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut.getattr(_coconut_case_match_to_2[1], _coconut_match_temp_23[0], _coconut_sentinel)  #150 (line in Coconut source)
                            if _coconut_match_temp_24 is not _coconut_sentinel:  #150 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_24  #150 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #150 (line in Coconut source)
                        if _coconut_case_match_check_2:  #150 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #150 (line in Coconut source)
                                y = _coconut_match_set_name_y  #150 (line in Coconut source)




        if _coconut_case_match_check_2 and (_coconut_match_temp_14):  #150 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(x), Just(y)): Just(mappend(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #150 (line in Coconut source)
            return _coconut_tail_call(Just, mappend(x, y))  #150 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  # type: ignore  #151 (line in Coconut source)
            _coconut_match_temp_25 = False  # type: ignore  #151 (line in Coconut source)
            if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence)) and (_coconut.len(_coconut_case_match_to_2) == 2):  # type: ignore  #151 (line in Coconut source)
                _coconut_match_temp_25 = _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)  # type: ignore  #151 (line in Coconut source)
                _coconut_match_temp_27 = Just  # type: ignore  #151 (line in Coconut source)
                _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_27, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_27)  # type: ignore  #151 (line in Coconut source)
                _coconut_case_match_check_2 = True  # type: ignore  #151 (line in Coconut source)
            if _coconut_case_match_check_2:  # type: ignore  #151 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: ignore  #151 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  # type: ignore  #151 (line in Coconut source)
                    if (_coconut_match_temp_26) and (_coconut.isinstance(_coconut_case_match_to_2[0], Just)) and (_coconut.len(_coconut_case_match_to_2[0]) >= 1):  # type: ignore  #151 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut.len(_coconut_case_match_to_2[0]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2[0], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2[0], "_coconut_data_defaults", {}) and _coconut_case_match_to_2[0][i] == _coconut.getattr(_coconut_case_match_to_2[0], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2[0], "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2[0], "__match_args__") else _coconut.len(_coconut_case_match_to_2[0]) == 1  # type: ignore  #151 (line in Coconut source)
                        if _coconut_match_temp_28:  # type: ignore  #151 (line in Coconut source)
                            _coconut_case_match_check_2 = True  # type: ignore  #151 (line in Coconut source)

                if not _coconut_case_match_check_2:  # type: ignore  #151 (line in Coconut source)
                    if (not _coconut_match_temp_26) and (_coconut.isinstance(_coconut_case_match_to_2[0], Just)):  # type: ignore  #151 (line in Coconut source)
                        _coconut_case_match_check_2 = True  # type: ignore  #151 (line in Coconut source)
                    if _coconut_case_match_check_2:  # type: ignore  #151 (line in Coconut source)
                        _coconut_case_match_check_2 = False  # type: ignore  #151 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  # type: ignore  #151 (line in Coconut source)
                            if _coconut_type(_coconut_case_match_to_2[0]) in _coconut_self_match_types:  # type: ignore  #151 (line in Coconut source)
                                _coconut_case_match_check_2 = True  # type: ignore  #151 (line in Coconut source)

                        if not _coconut_case_match_check_2:  # type: ignore  #151 (line in Coconut source)
                            if not _coconut_type(_coconut_case_match_to_2[0]) in _coconut_self_match_types:  # type: ignore  #151 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  # type: ignore  #151 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple):  # type: ignore  #151 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  # type: ignore  #151 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_29) < 1:  # type: ignore  #151 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_29),))  # type: ignore  #151 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut.getattr(_coconut_case_match_to_2[0], _coconut_match_temp_29[0], _coconut_sentinel)  # type: ignore  #151 (line in Coconut source)
                                if _coconut_match_temp_30 is not _coconut_sentinel:  # type: ignore  #151 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  # type: ignore  #151 (line in Coconut source)




            if _coconut_case_match_check_2 and (_coconut_match_temp_25):  # type: ignore  #151 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(_), _): self  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #151 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  # type: ignore  #151 (line in Coconut source)
                return self  # type: ignore  #151 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #152 (line in Coconut source)
            _coconut_case_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #152 (line in Coconut source)
                return other  #152 (line in Coconut source)

        raise _coconut_MatchError('def __mappend__(self, other: T.Any) -> Maybe[A] = match (self, other):', _coconut_case_match_to_2)  #149 (line in Coconut source)



    def __alt__(self, other: T.Any) -> Maybe[_coconut_typevar_A_3]:  #154 (line in Coconut source)
        return self if (isinstance)(self, Just) else other  # type: ignore  #155 (line in Coconut source)



    @_coconut_tco  #157 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #157 (line in Coconut source)
        _coconut_case_match_to_3 = self  #157 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            x = _coconut_sentinel  #158 (line in Coconut source)
        _coconut_match_temp_32 = Just  #158 (line in Coconut source)
        _coconut_match_temp_31 = _coconut.getattr(_coconut_match_temp_32, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_32)  #158 (line in Coconut source)
        _coconut_case_match_check_3 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_3:  #158 (line in Coconut source)
            _coconut_case_match_check_3 = False  #158 (line in Coconut source)
            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
                if (_coconut_match_temp_31) and (_coconut.isinstance(_coconut_case_match_to_3, Just)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_3[0]  #158 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #158 (line in Coconut source)
                    if _coconut_match_temp_33:  #158 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #158 (line in Coconut source)
                if _coconut_case_match_check_3:  #158 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #158 (line in Coconut source)
                        x = _coconut_match_set_name_x  #158 (line in Coconut source)

            if not _coconut_case_match_check_3:  #158 (line in Coconut source)
                if (not _coconut_match_temp_31) and (_coconut.isinstance(_coconut_case_match_to_3, Just)):  #158 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #158 (line in Coconut source)
                if _coconut_case_match_check_3:  #158 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #158 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #158 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #158 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_3  #158 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #158 (line in Coconut source)
                        if _coconut_case_match_check_3:  #158 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #158 (line in Coconut source)
                                x = _coconut_match_set_name_x  #158 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #158 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #158 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #158 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_34, _coconut.tuple):  #158 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #158 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_34) < 1:  #158 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_34),))  #158 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_34[0], _coconut_sentinel)  #158 (line in Coconut source)
                            if _coconut_match_temp_35 is not _coconut_sentinel:  #158 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_35  #158 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #158 (line in Coconut source)
                        if _coconut_case_match_check_3:  #158 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #158 (line in Coconut source)
                                x = _coconut_match_set_name_x  #158 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #158 (line in Coconut source)
            return _coconut_tail_call(fmap, Just, func(x))  #158 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #159 (line in Coconut source)
            _coconut_case_match_check_3 = True  #159 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #159 (line in Coconut source)
                return _coconut_tail_call(pure, self)  #159 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut.match_already_handled()  #157 (line in Coconut source)

        raise _coconut_MatchError('def __traverse__(self, func: T.Any) -> T.Any = match self:', _coconut_case_match_to_3)  #157 (line in Coconut source)


_coconut_case_data_Maybe.__name__ = _coconut_case_data_Maybe.__qualname__ = _coconut_py_str('Maybe')  #120 (line in Coconut source)
class Nothing(_coconut.collections.namedtuple("Nothing", ()), _coconut_case_data_Maybe[_coconut_typevar_A_3], _coconut.case_data_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ()  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)

if TYPE_CHECKING:  #127 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.NamedTuple, _coconut.typing.Generic[_coconut_typevar_A_3]):  #128 (line in Coconut source)
        x: '_coconut_typevar_A_3'  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.NamedTuple("Just", [("x", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class Just(_coconut_data_fields_Just[_coconut_typevar_A_3], _coconut_case_data_Maybe[_coconut_typevar_A_3], _coconut.case_data_variant):  #128 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('x',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    Maybe = _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    Maybe = _coconut_case_data_Maybe  #120 (line in Coconut source)

deriving(Ord, "Read")(Maybe)  #162 (line in Coconut source)

nothing: Maybe[T.Any] = Nothing()  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #167 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def maybe(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> _coconut_typevar_B_2:  #167 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #167 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #167 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> None:  #167 (line in Coconut source)
        if _coconut.isinstance(m, Nothing):  #167 (line in Coconut source)
            pass  #167 (line in Coconut source)
        elif _coconut.isinstance(m, Just):  #167 (line in Coconut source)
            pass  #167 (line in Coconut source)
        else:  #167 (line in Coconut source)
            _coconut.match_must_be_total(m)  #167 (line in Coconut source)

else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_mark_as_match  #170 (line in Coconut source)
    def maybe(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #167 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #167 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #167 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_1:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #172 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                default = _coconut_sentinel  #172 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("default" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("default")  #172 (line in Coconut source)
                _coconut_match_temp_38 = Nothing  #172 (line in Coconut source)
                _coconut_match_temp_37 = _coconut.getattr(_coconut_match_temp_38, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_38)  #172 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_36  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                _coconut_match_check_1 = False  #172 (line in Coconut source)
                if not _coconut_match_check_1:  #172 (line in Coconut source)
                    if (_coconut_match_temp_37) and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #172 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 0  #172 (line in Coconut source)
                        if _coconut_match_temp_39:  #172 (line in Coconut source)
                            _coconut_match_check_1 = True  #172 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #172 (line in Coconut source)
                    if (not _coconut_match_temp_37) and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #172 (line in Coconut source)
                        _coconut_match_check_1 = True  #172 (line in Coconut source)
                    if _coconut_match_check_1:  #172 (line in Coconut source)
                        _coconut_match_check_1 = False  #172 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #172 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #172 (line in Coconut source)
                                _coconut_match_check_1 = True  #172 (line in Coconut source)

                        if not _coconut_match_check_1:  #172 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #172 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut.getattr(Nothing, '__match_args__', ())  # type: _coconut.typing.Any  #172 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_40, _coconut.tuple):  #172 (line in Coconut source)
                                    raise _coconut.TypeError("Nothing.__match_args__ must be a tuple")  #172 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_40) < 0:  #172 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nothing' only supports %s)" % (_coconut.len(_coconut_match_temp_40),))  #172 (line in Coconut source)
                                _coconut_match_check_1 = True  #172 (line in Coconut source)




            if _coconut_match_check_1:  #172 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #172 (line in Coconut source)
                    default = _coconut_match_set_name_default  #172 (line in Coconut source)

            if _coconut_match_check_1:  #172 (line in Coconut source)

                    return default  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #173 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                func = _coconut_sentinel  #173 (line in Coconut source)
                x = _coconut_sentinel  #173 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("func" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #173 (line in Coconut source)
                _coconut_match_temp_43 = Just  #173 (line in Coconut source)
                _coconut_match_temp_42 = _coconut.getattr(_coconut_match_temp_43, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_43)  #173 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_41  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                _coconut_match_check_1 = False  #173 (line in Coconut source)
                if not _coconut_match_check_1:  #173 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #173 (line in Coconut source)
                    if (_coconut_match_temp_42) and (_coconut.isinstance(_coconut_match_args[2], Just)) and (_coconut.len(_coconut_match_args[2]) >= 1):  #173 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[2][0]  #173 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 1  #173 (line in Coconut source)
                        if _coconut_match_temp_44:  #173 (line in Coconut source)
                            _coconut_match_check_1 = True  #173 (line in Coconut source)
                    if _coconut_match_check_1:  #173 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #173 (line in Coconut source)
                            x = _coconut_match_set_name_x  #173 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #173 (line in Coconut source)
                    if (not _coconut_match_temp_42) and (_coconut.isinstance(_coconut_match_args[2], Just)):  #173 (line in Coconut source)
                        _coconut_match_check_1 = True  #173 (line in Coconut source)
                    if _coconut_match_check_1:  #173 (line in Coconut source)
                        _coconut_match_check_1 = False  #173 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #173 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #173 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #173 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_args[2]  #173 (line in Coconut source)
                                _coconut_match_check_1 = True  #173 (line in Coconut source)
                            if _coconut_match_check_1:  #173 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #173 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #173 (line in Coconut source)

                        if not _coconut_match_check_1:  #173 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #173 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #173 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #173 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple):  #173 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #173 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_45) < 1:  #173 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_45),))  #173 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut.getattr(_coconut_match_args[2], _coconut_match_temp_45[0], _coconut_sentinel)  #173 (line in Coconut source)
                                if _coconut_match_temp_46 is not _coconut_sentinel:  #173 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_46  #173 (line in Coconut source)
                                    _coconut_match_check_1 = True  #173 (line in Coconut source)
                            if _coconut_match_check_1:  #173 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #173 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #173 (line in Coconut source)




            if _coconut_match_check_1:  #173 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #173 (line in Coconut source)
                    func = _coconut_match_set_name_func  #173 (line in Coconut source)

            if _coconut_match_check_1:  #173 (line in Coconut source)

                    return _coconut_tail_call(func, x)  #173 (line in Coconut source)


# Either:



        if _coconut_match_check_1 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybe[A, B]:', _coconut_match_args)  #167 (line in Coconut source)




_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #179 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #179 (line in Coconut source)
class _coconut_case_data_Either(_coconut.case_data, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #179 (line in Coconut source)
    """
    data Either a b = Left a | Right b
        deriving (Eq, Ord, Show, Read)
    """  #183 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)

    @staticmethod  #191 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def __pure__(x: T.Any) -> Either[T.Any, T.Any]:  #192 (line in Coconut source)
        return _coconut_tail_call(Right, x)  #192 (line in Coconut source)



    @staticmethod  #194 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def __fail__(msg: str) -> Either[T.Any, T.Any]:  #195 (line in Coconut source)
        return _coconut_tail_call(Left, msg)  #195 (line in Coconut source)



    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #197 (line in Coconut source)

    @_coconut_tco  #197 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_3]:  #197 (line in Coconut source)
        _coconut_case_match_to_4 = self  #197 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            x = _coconut_sentinel  #198 (line in Coconut source)
        _coconut_match_temp_48 = Right  #198 (line in Coconut source)
        _coconut_match_temp_47 = _coconut.getattr(_coconut_match_temp_48, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_48)  #198 (line in Coconut source)
        _coconut_case_match_check_4 = True  #198 (line in Coconut source)
        if _coconut_case_match_check_4:  #198 (line in Coconut source)
            _coconut_case_match_check_4 = False  #198 (line in Coconut source)
            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #198 (line in Coconut source)
                if (_coconut_match_temp_47) and (_coconut.isinstance(_coconut_case_match_to_4, Right)) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #198 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_4[0]  #198 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 1  #198 (line in Coconut source)
                    if _coconut_match_temp_49:  #198 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #198 (line in Coconut source)
                if _coconut_case_match_check_4:  #198 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #198 (line in Coconut source)
                        x = _coconut_match_set_name_x  #198 (line in Coconut source)

            if not _coconut_case_match_check_4:  #198 (line in Coconut source)
                if (not _coconut_match_temp_47) and (_coconut.isinstance(_coconut_case_match_to_4, Right)):  #198 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #198 (line in Coconut source)
                if _coconut_case_match_check_4:  #198 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #198 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #198 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #198 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #198 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_4  #198 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #198 (line in Coconut source)
                        if _coconut_case_match_check_4:  #198 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #198 (line in Coconut source)
                                x = _coconut_match_set_name_x  #198 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #198 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #198 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #198 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #198 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple):  #198 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #198 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_50) < 1:  #198 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_50),))  #198 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_50[0], _coconut_sentinel)  #198 (line in Coconut source)
                            if _coconut_match_temp_51 is not _coconut_sentinel:  #198 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_51  #198 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #198 (line in Coconut source)
                        if _coconut_case_match_check_4:  #198 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #198 (line in Coconut source)
                                x = _coconut_match_set_name_x  #198 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #198 (line in Coconut source)
            return _coconut_tail_call(Right, func(x))  #198 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  # type: ignore  #199 (line in Coconut source)
            _coconut_case_match_check_4 = True  # type: ignore  #199 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  # type: ignore  #199 (line in Coconut source)
                return self  # type: ignore  #199 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut.match_already_handled()  #197 (line in Coconut source)

        raise _coconut_MatchError('def __fmap__[B](self, func: R -> B) -> Either[L, B] = match self:', _coconut_case_match_to_4)  #197 (line in Coconut source)



    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #201 (line in Coconut source)

    @_coconut_tco  #201 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_4]:  #201 (line in Coconut source)
        _coconut_case_match_to_5 = self  #201 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            x = _coconut_sentinel  #202 (line in Coconut source)
        _coconut_match_temp_53 = Right  #202 (line in Coconut source)
        _coconut_match_temp_52 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #202 (line in Coconut source)
        _coconut_case_match_check_5 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_5:  #202 (line in Coconut source)
            _coconut_case_match_check_5 = False  #202 (line in Coconut source)
            if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #202 (line in Coconut source)
                if (_coconut_match_temp_52) and (_coconut.isinstance(_coconut_case_match_to_5, Right)) and (_coconut.len(_coconut_case_match_to_5) >= 1):  #202 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_5[0]  #202 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut.len(_coconut_case_match_to_5) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_case_match_to_5[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_case_match_to_5) == 1  #202 (line in Coconut source)
                    if _coconut_match_temp_54:  #202 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #202 (line in Coconut source)
                if _coconut_case_match_check_5:  #202 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #202 (line in Coconut source)
                        x = _coconut_match_set_name_x  #202 (line in Coconut source)

            if not _coconut_case_match_check_5:  #202 (line in Coconut source)
                if (not _coconut_match_temp_52) and (_coconut.isinstance(_coconut_case_match_to_5, Right)):  #202 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #202 (line in Coconut source)
                if _coconut_case_match_check_5:  #202 (line in Coconut source)
                    _coconut_case_match_check_5 = False  #202 (line in Coconut source)
                    if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #202 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #202 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_5) in _coconut_self_match_types:  #202 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_5  #202 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #202 (line in Coconut source)
                        if _coconut_case_match_check_5:  #202 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #202 (line in Coconut source)
                                x = _coconut_match_set_name_x  #202 (line in Coconut source)

                    if not _coconut_case_match_check_5:  #202 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #202 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_5) in _coconut_self_match_types:  #202 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #202 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_55, _coconut.tuple):  #202 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #202 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_55) < 1:  #202 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_55),))  #202 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_55[0], _coconut_sentinel)  #202 (line in Coconut source)
                            if _coconut_match_temp_56 is not _coconut_sentinel:  #202 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_56  #202 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #202 (line in Coconut source)
                        if _coconut_case_match_check_5:  #202 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #202 (line in Coconut source)
                                x = _coconut_match_set_name_x  #202 (line in Coconut source)




        if _coconut_case_match_check_5 is True:  #202 (line in Coconut source)
            return _coconut_tail_call(func, x)  #202 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  # type: ignore  #203 (line in Coconut source)
            _coconut_case_match_check_5 = True  # type: ignore  #203 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  # type: ignore  #203 (line in Coconut source)
                return self  # type: ignore  #203 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut.match_already_handled()  #201 (line in Coconut source)

        raise _coconut_MatchError('def __bind__[B](self, func: R -> Either[L, B]) -> Either[L, B] = match self:', _coconut_case_match_to_5)  #201 (line in Coconut source)



    def __mappend__(self, other: T.Any) -> Either[_coconut_typevar_L_0, _coconut_typevar_R_0]:  #205 (line in Coconut source)
        return other if (isinstance)(self, Left) else self  # type: ignore  #206 (line in Coconut source)


    __alt__ = __mappend__  #208 (line in Coconut source)


    @_coconut_tco  #210 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #210 (line in Coconut source)
        _coconut_case_match_to_6 = self  #210 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            x = _coconut_sentinel  #211 (line in Coconut source)
        _coconut_match_temp_58 = Right  #211 (line in Coconut source)
        _coconut_match_temp_57 = _coconut.getattr(_coconut_match_temp_58, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_58)  #211 (line in Coconut source)
        _coconut_case_match_check_6 = True  #211 (line in Coconut source)
        if _coconut_case_match_check_6:  #211 (line in Coconut source)
            _coconut_case_match_check_6 = False  #211 (line in Coconut source)
            if not _coconut_case_match_check_6 and not TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #211 (line in Coconut source)
                if (_coconut_match_temp_57) and (_coconut.isinstance(_coconut_case_match_to_6, Right)) and (_coconut.len(_coconut_case_match_to_6) >= 1):  #211 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_6[0]  #211 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut.len(_coconut_case_match_to_6) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_6, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_6, "_coconut_data_defaults", {}) and _coconut_case_match_to_6[i] == _coconut.getattr(_coconut_case_match_to_6, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_6, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_6, "__match_args__") else _coconut.len(_coconut_case_match_to_6) == 1  #211 (line in Coconut source)
                    if _coconut_match_temp_59:  #211 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #211 (line in Coconut source)
                if _coconut_case_match_check_6:  #211 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #211 (line in Coconut source)
                        x = _coconut_match_set_name_x  #211 (line in Coconut source)

            if not _coconut_case_match_check_6:  #211 (line in Coconut source)
                if (not _coconut_match_temp_57) and (_coconut.isinstance(_coconut_case_match_to_6, Right)):  #211 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #211 (line in Coconut source)
                if _coconut_case_match_check_6:  #211 (line in Coconut source)
                    _coconut_case_match_check_6 = False  #211 (line in Coconut source)
                    if not _coconut_case_match_check_6 and not TYPE_CHECKING:  #211 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #211 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_6) in _coconut_self_match_types:  #211 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_6  #211 (line in Coconut source)
                            _coconut_case_match_check_6 = True  #211 (line in Coconut source)
                        if _coconut_case_match_check_6:  #211 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #211 (line in Coconut source)
                                x = _coconut_match_set_name_x  #211 (line in Coconut source)

                    if not _coconut_case_match_check_6:  #211 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #211 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_6) in _coconut_self_match_types:  #211 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #211 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_60, _coconut.tuple):  #211 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #211 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_60) < 1:  #211 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_60),))  #211 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut.getattr(_coconut_case_match_to_6, _coconut_match_temp_60[0], _coconut_sentinel)  #211 (line in Coconut source)
                            if _coconut_match_temp_61 is not _coconut_sentinel:  #211 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_61  #211 (line in Coconut source)
                                _coconut_case_match_check_6 = True  #211 (line in Coconut source)
                        if _coconut_case_match_check_6:  #211 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #211 (line in Coconut source)
                                x = _coconut_match_set_name_x  #211 (line in Coconut source)




        if _coconut_case_match_check_6 is True:  #211 (line in Coconut source)
            return _coconut_tail_call(fmap, Right, func(x))  #211 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #212 (line in Coconut source)
            _coconut_case_match_check_6 = True  #212 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #212 (line in Coconut source)
                return _coconut_tail_call(pure, self)  #212 (line in Coconut source)


        if _coconut_case_match_check_6 is False:  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut.match_already_handled()  #210 (line in Coconut source)

        raise _coconut_MatchError('def __traverse__(self, func: T.Any) -> T.Any = match self:', _coconut_case_match_to_6)  #210 (line in Coconut source)


_coconut_case_data_Either.__name__ = _coconut_case_data_Either.__qualname__ = _coconut_py_str('Either')  #179 (line in Coconut source)
if TYPE_CHECKING:  #184 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.NamedTuple, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #185 (line in Coconut source)
        x: '_coconut_typevar_L_0'  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.NamedTuple("Left", [("x", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #185 (line in Coconut source)
        __slots__ = ()  #185 (line in Coconut source)
class Left(_coconut_data_fields_Left[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_case_data_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.case_data_variant):  #185 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('x',)  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)

    def __bool__(self) -> bool:  #185 (line in Coconut source)
        return False  #185 (line in Coconut source)


    def __toList__(self) -> T.Tuple[()]:  #187 (line in Coconut source)
        return ()  #187 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.NamedTuple, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #190 (line in Coconut source)
        x: '_coconut_typevar_R_0'  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.NamedTuple("Right", [("x", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #190 (line in Coconut source)
        __slots__ = ()  #190 (line in Coconut source)
class Right(_coconut_data_fields_Right[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_case_data_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.case_data_variant):  #190 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('x',)  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #189 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    Either = _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]]  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    Either = _coconut_case_data_Either  #179 (line in Coconut source)

deriving(Ord, "Read")(Either)  #215 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #218 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #218 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def either(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> _coconut_typevar_C_0:  #218 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #218 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #218 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> None:  #218 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #218 (line in Coconut source)
            pass  #218 (line in Coconut source)
        elif _coconut.isinstance(e, Right):  #218 (line in Coconut source)
            pass  #218 (line in Coconut source)
        else:  #218 (line in Coconut source)
            _coconut.match_must_be_total(e)  #218 (line in Coconut source)

else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_mark_as_match  #221 (line in Coconut source)
    def either(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #218 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #218 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #218 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #218 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #218 (line in Coconut source)
        if not _coconut_match_check_2:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #223 (line in Coconut source)
            _coconut_match_set_name_left_func = _coconut_sentinel  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                left_func = _coconut_sentinel  #223 (line in Coconut source)
                x = _coconut_sentinel  #223 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("left_func" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("left_func")  #223 (line in Coconut source)
                _coconut_match_temp_64 = Left  #223 (line in Coconut source)
                _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_64, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_64)  #223 (line in Coconut source)
                _coconut_match_set_name_left_func = _coconut_match_temp_62  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)
                _coconut_match_check_2 = False  #223 (line in Coconut source)
                if not _coconut_match_check_2:  #223 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #223 (line in Coconut source)
                    if (_coconut_match_temp_63) and (_coconut.isinstance(_coconut_match_args[2], Left)) and (_coconut.len(_coconut_match_args[2]) >= 1):  #223 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[2][0]  #223 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 1  #223 (line in Coconut source)
                        if _coconut_match_temp_65:  #223 (line in Coconut source)
                            _coconut_match_check_2 = True  #223 (line in Coconut source)
                    if _coconut_match_check_2:  #223 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #223 (line in Coconut source)
                            x = _coconut_match_set_name_x  #223 (line in Coconut source)

                if not _coconut_match_check_2 and not TYPE_CHECKING:  #223 (line in Coconut source)
                    if (not _coconut_match_temp_63) and (_coconut.isinstance(_coconut_match_args[2], Left)):  #223 (line in Coconut source)
                        _coconut_match_check_2 = True  #223 (line in Coconut source)
                    if _coconut_match_check_2:  #223 (line in Coconut source)
                        _coconut_match_check_2 = False  #223 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #223 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #223 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_args[2]  #223 (line in Coconut source)
                                _coconut_match_check_2 = True  #223 (line in Coconut source)
                            if _coconut_match_check_2:  #223 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #223 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #223 (line in Coconut source)

                        if not _coconut_match_check_2:  #223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #223 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #223 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #223 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple):  #223 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #223 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_66) < 1:  #223 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_66),))  #223 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut.getattr(_coconut_match_args[2], _coconut_match_temp_66[0], _coconut_sentinel)  #223 (line in Coconut source)
                                if _coconut_match_temp_67 is not _coconut_sentinel:  #223 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_67  #223 (line in Coconut source)
                                    _coconut_match_check_2 = True  #223 (line in Coconut source)
                            if _coconut_match_check_2:  #223 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #223 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #223 (line in Coconut source)




            if _coconut_match_check_2:  #223 (line in Coconut source)
                if _coconut_match_set_name_left_func is not _coconut_sentinel:  #223 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #223 (line in Coconut source)

            if _coconut_match_check_2:  #223 (line in Coconut source)

                    return _coconut_tail_call(left_func, x)  #223 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #224 (line in Coconut source)
            _coconut_match_set_name_right_func = _coconut_sentinel  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                right_func = _coconut_sentinel  #224 (line in Coconut source)
                x = _coconut_sentinel  #224 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("right_func" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("right_func")  #224 (line in Coconut source)
                _coconut_match_temp_70 = Right  #224 (line in Coconut source)
                _coconut_match_temp_69 = _coconut.getattr(_coconut_match_temp_70, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_70)  #224 (line in Coconut source)
                _coconut_match_set_name_right_func = _coconut_match_temp_68  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                _coconut_match_check_2 = False  #224 (line in Coconut source)
                if not _coconut_match_check_2:  #224 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                    if (_coconut_match_temp_69) and (_coconut.isinstance(_coconut_match_args[2], Right)) and (_coconut.len(_coconut_match_args[2]) >= 1):  #224 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[2][0]  #224 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut.len(_coconut_match_args[2]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {}) and _coconut_match_args[2][i] == _coconut.getattr(_coconut_match_args[2], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_args[2], "__match_args__")))) if _coconut.hasattr(_coconut_match_args[2], "__match_args__") else _coconut.len(_coconut_match_args[2]) == 1  #224 (line in Coconut source)
                        if _coconut_match_temp_71:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
                    if _coconut_match_check_2:  #224 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #224 (line in Coconut source)
                            x = _coconut_match_set_name_x  #224 (line in Coconut source)

                if not _coconut_match_check_2 and not TYPE_CHECKING:  #224 (line in Coconut source)
                    if (not _coconut_match_temp_69) and (_coconut.isinstance(_coconut_match_args[2], Right)):  #224 (line in Coconut source)
                        _coconut_match_check_2 = True  #224 (line in Coconut source)
                    if _coconut_match_check_2:  #224 (line in Coconut source)
                        _coconut_match_check_2 = False  #224 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #224 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                            if _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #224 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_args[2]  #224 (line in Coconut source)
                                _coconut_match_check_2 = True  #224 (line in Coconut source)
                            if _coconut_match_check_2:  #224 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #224 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #224 (line in Coconut source)

                        if not _coconut_match_check_2:  #224 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                            if not _coconut_type(_coconut_match_args[2]) in _coconut_self_match_types:  #224 (line in Coconut source)
                                _coconut_match_temp_72 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #224 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_72, _coconut.tuple):  #224 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #224 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_72) < 1:  #224 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_72),))  #224 (line in Coconut source)
                                _coconut_match_temp_73 = _coconut.getattr(_coconut_match_args[2], _coconut_match_temp_72[0], _coconut_sentinel)  #224 (line in Coconut source)
                                if _coconut_match_temp_73 is not _coconut_sentinel:  #224 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_73  #224 (line in Coconut source)
                                    _coconut_match_check_2 = True  #224 (line in Coconut source)
                            if _coconut_match_check_2:  #224 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #224 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #224 (line in Coconut source)




            if _coconut_match_check_2:  #224 (line in Coconut source)
                if _coconut_match_set_name_right_func is not _coconut_sentinel:  #224 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #224 (line in Coconut source)

            if _coconut_match_check_2:  #224 (line in Coconut source)

                    return _coconut_tail_call(right_func, x)  #224 (line in Coconut source)


# Char and String:


        if _coconut_match_check_2 is False:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def either[A, B, C]:', _coconut_match_args)  #218 (line in Coconut source)




Char = str  #229 (line in Coconut source)
String = str  #230 (line in Coconut source)


# Tuples:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #236 (line in Coconut source)

def fst(pair: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])) -> _coconut_typevar_A_6:  #236 (line in Coconut source)
    """
    fst :: (a, b) -> a
    """  #239 (line in Coconut source)
    return pair[0]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst)  #242 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #243 (line in Coconut source)

def snd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7])) -> _coconut_typevar_B_7:  #243 (line in Coconut source)
    """
    snd :: (a, b) -> b
    """  #246 (line in Coconut source)
    return pair[1]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd)  #249 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #250 (line in Coconut source)

def curry(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])], _coconut_typevar_C_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_8], _coconut_typevar_C_1]:  #250 (line in Coconut source)
    """
    curry :: ((a, b) -> c) -> a -> b -> c
    -- curry a function of a pair into a function of two arguments
    --  (see also curried to curry a Python function Haskell-style)
    """  #255 (line in Coconut source)
    return lambda x, y: func((x, y))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry)  #258 (line in Coconut source)

_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #259 (line in Coconut source)

def uncurry(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_9], _coconut_typevar_C_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], _coconut_typevar_C_2]:  #259 (line in Coconut source)
    """
    uncurry :: (a -> b -> c) -> (a, b) -> c
    -- uncurry a function of two arguments into a function of a pair
    --  (see also uncurried to uncurry a Haskell-style function)
    """  #264 (line in Coconut source)
    return lambda pair: func(*pair)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry)  #267 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #268 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #268 (line in Coconut source)

def swap(pair: (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_10])) -> (_coconut.typing.Tuple[_coconut_typevar_B_10, _coconut_typevar_A_10]):  #268 (line in Coconut source)
    """
    import Data.Tuple
    swap :: (a, b) -> (b, a)
    """  #272 (line in Coconut source)
    return (pair[1], pair[0])  #273 (line in Coconut source)


# Miscellaneous functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #278 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #279 (line in Coconut source)

def id(x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #279 (line in Coconut source)
    """
    id :: a -> a
    """  #282 (line in Coconut source)
    return x  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(id)  #285 (line in Coconut source)

_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #286 (line in Coconut source)

def dot(f: _coconut.typing.Callable[[_coconut_typevar_B_11], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_B_11]) -> _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_C_3]:  #286 (line in Coconut source)
    """
    dot :: (b -> c) -> (a -> b) -> a -> c
    dot = (.)
    """  #290 (line in Coconut source)
    return lambda x: f(g(x))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #293 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #294 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def apply(func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_12], arg: _coconut_typevar_A_13) -> _coconut_typevar_B_12:  #294 (line in Coconut source)
    """
    apply :: (a -> b) -> a -> b
    apply = ($)
    -- see of for application that curries like Haskell's
    """  #299 (line in Coconut source)
    return _coconut_tail_call(func, arg)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #302 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def until(cond: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_A_14], x: _coconut_typevar_A_14) -> _coconut_typevar_A_14:  #303 (line in Coconut source)
    """
    until :: (a -> Bool) -> (a -> a) -> a -> a
    """  #306 (line in Coconut source)
    while True:  #307 (line in Coconut source)
        if cond(x):  #307 (line in Coconut source)
            return x  #308 (line in Coconut source)
        try:  #309 (line in Coconut source)
            _coconut_tre_check_0 = until is _coconut_recursive_func_14  #309 (line in Coconut source)
        except _coconut.NameError:  #309 (line in Coconut source)
            _coconut_tre_check_0 = False  #309 (line in Coconut source)
        if _coconut_tre_check_0:  #309 (line in Coconut source)
            (cond, func, x,) = (cond, func, func(x),)  #309 (line in Coconut source)
            continue  #309 (line in Coconut source)
        else:  #309 (line in Coconut source)
            return _coconut_tail_call(until, cond, func, func(x))  #309 (line in Coconut source)
        return None  #310 (line in Coconut source)


_coconut_recursive_func_14 = until  #310 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #311 (line in Coconut source)

class ErrorCall(Exception):  #312 (line in Coconut source)
    """
    The exception raised by error and undefined.
    """  #315 (line in Coconut source)


def error(msg: str) -> T.NoReturn:  #318 (line in Coconut source)
    """
    error :: [Char] -> a
    """  #321 (line in Coconut source)
    raise ErrorCall(msg)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #324 (line in Coconut source)

def errorWithoutStackTrace(msg: str) -> T.NoReturn:  #325 (line in Coconut source)
    """
    errorWithoutStackTrace :: [Char] -> a
    """  #328 (line in Coconut source)
    raise ErrorCall(msg) from None  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithoutStackTrace)  #331 (line in Coconut source)

class _Undefined():  #332 (line in Coconut source)
    """
    undefined :: a
    -- undefined raises ErrorCall whenever it is used
    """  #336 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)

    def __repr__(self) -> str:  #339 (line in Coconut source)
        return "undefined"  #339 (line in Coconut source)


    def _raise(self, *args: T.Any, **kwargs: T.Any) -> T.NoReturn:  #341 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #342 (line in Coconut source)


    __call__ = __bool__ = __eq__ = __hash__ = __iter__ = __len__ = __getitem__ = _raise  #344 (line in Coconut source)

    def __getattr__(self, name: str) -> T.NoReturn:  #346 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #347 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #349 (line in Coconut source)
undefined: T.Any = _Undefined()  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)


_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #353 (line in Coconut source)

def seq(x: object, y: _coconut_typevar_B_13) -> _coconut_typevar_B_13:  #353 (line in Coconut source)
    """
    seq :: a -> b -> b
    -- seq doesn't need to do anything, since Python is already strict
    """  #357 (line in Coconut source)
    return y  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #360 (line in Coconut source)

_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def cbv(func: _coconut.typing.Callable[[_coconut_typevar_A_15], _coconut_typevar_B_14], arg: _coconut_typevar_A_15) -> _coconut_typevar_B_14:  #361 (line in Coconut source)
    """
    cbv :: (a -> b) -> a -> b
    cbv = ($!)
    """  #365 (line in Coconut source)
    return _coconut_tail_call(func, arg)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbv)  #368 (line in Coconut source)

__all__ = ["Bool", "not_", "otherwise", "Eq", "Ord", "Ordering", "LT", "EQ", "GT", "lt", "eq", "gt", "compare", "max", "min", "Maybe", "Nothing", "Just", "nothing", "maybe", "Either", "Left", "Right", "either", "Char", "String", "fst", "snd", "curry", "uncurry", "swap", "id", "dot", "apply", "until", "ErrorCall", "error", "errorWithoutStackTrace", "undefined", "seq", "cbv"]  #369 (line in Coconut source)
