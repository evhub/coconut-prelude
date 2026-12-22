#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb8c9db3

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../../prelude-source/Data/List/NonEmpty/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.NonEmpty: non-empty lists.

NonEmpty(head, tail) is Haskell's head :| tail (Coconut operators can't
contain ':'), and is shown and read as "x :| [y,z]". Its tail is a list,
so the infinite NonEmptys of Haskell's iterate, repeat, and cycle aren't
available (Data.List's lazy versions are).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)
import builtins as _builtins  #11 (line in Coconut source)

import prelude.Data.List as _L  #13 (line in Coconut source)

from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.show import showsPrec  #17 (line in Coconut source)
from prelude.util import readable_infix_constructors  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #22 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_0', tail: 'T.List[_coconut_typevar_A_0]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def tail(self) -> 'T.List[_coconut_typevar_A_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.typing.NamedTuple("NonEmpty", [("head", '_coconut_typevar_A_0'), ("tail", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
@derive_data_methods  #21 (line in Coconut source)
class NonEmpty(_coconut_data_fields_NonEmpty[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data NonEmpty a = a :| [a]
    -- NonEmpty(x, xs) is a two-field data type (so list(ne) is (head,
    --  tail)); use toList(ne) or the Foldable functions to get the elements
    """  #27 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        head: _coconut_typevar_A_0  #22 (line in Coconut source)
        tail: T.List[_coconut_typevar_A_0]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __new__(cls, head: _coconut_typevar_A_0, tail: _coconut.typing.Iterable[_coconut_typevar_A_0]=()) -> NonEmpty[_coconut_typevar_A_0]:  #29 (line in Coconut source)
        return makedata(cls, head, list(tail))  # type: ignore  #30 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #32 (line in Coconut source)
        return [self.head,] + self.tail  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NonEmpty[_coconut_typevar_B_0]:  #34 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(func(self.head), [func(x) for x in self.tail])  #34 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #36 (line in Coconut source)
        return self.head  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __duplicate__(self) -> NonEmpty[NonEmpty[_coconut_typevar_A_0]]:  #38 (line in Coconut source)
        """The nonempty suffixes (the Comonad instance)."""  #39 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(self, [NonEmpty(x, self.tail[i + 1:]) for i, x in enumerate(self.tail)])  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __pure__(x: T.Any) -> NonEmpty[T.Any]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(x)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], NonEmpty[_coconut_typevar_B_1]]) -> NonEmpty[_coconut_typevar_B_1]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(fromList)([y for x in toList(self) for y in toList(func(x))])  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __mappend__(self, other: NonEmpty[_coconut_typevar_A_0]) -> NonEmpty[_coconut_typevar_A_0]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(self.head, self.tail + toList(other))  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #50 (line in Coconut source)
        from prelude.base.foldable import traverse  #51 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(fromList, traverse(func, toList(self)))  #52 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #54 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :| " + showsPrec(6, self.tail)(""))  #56 (line in Coconut source)

        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 5 else _coconut_where_inner_0) + s  #55 (line in Coconut source)


    def __lt__(self, other: NonEmpty[_coconut_typevar_A_0]) -> bool:  # type: ignore  #58 (line in Coconut source)
        return toList(self) < toList(other)  # type: ignore  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  # type: ignore  #58 (line in Coconut source)

readable_infix_constructors[":|"] = (5, NonEmpty)  # NOQA (registering the constructor with read)  #61 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def nonEmpty(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Maybe[NonEmpty[_coconut_typevar_A_1]]:  #64 (line in Coconut source)
    """
    nonEmpty :: [a] -> Maybe (NonEmpty a)
    """  #67 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #69 (line in Coconut source)


    if _coconut_where_items_0:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonEmpty(_coconut_where_items_0[0], _coconut_where_items_0[1:]))  #68 (line in Coconut source)
    return nothing  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #64 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #72 (line in Coconut source)
    """
    fromList :: [a] -> NonEmpty a
    -- raises ErrorCall on an empty list
    """  #76 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #78 (line in Coconut source)


    if _coconut_where_items_1:  #77 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(_coconut_where_items_1[0], _coconut_where_items_1[1:])  #77 (line in Coconut source)
    return _coconut_tail_call_of(error)("NonEmpty.fromList: empty list")  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #72 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #81 (line in Coconut source)

def toList(ne: NonEmpty[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #81 (line in Coconut source)
    """
    toList :: NonEmpty a -> [a]
    """  #84 (line in Coconut source)
    return [ne.head,] + ne.tail  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #81 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #88 (line in Coconut source)

def head(ne: NonEmpty[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #88 (line in Coconut source)
    """
    head :: NonEmpty a -> a
    """  #91 (line in Coconut source)
    return ne.head  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #88 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #95 (line in Coconut source)

def tail(ne: NonEmpty[_coconut_typevar_A_5]) -> T.List[_coconut_typevar_A_5]:  #95 (line in Coconut source)
    """
    tail :: NonEmpty a -> [a]
    """  #98 (line in Coconut source)
    return ne.tail  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #95 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #102 (line in Coconut source)

def last(ne: NonEmpty[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #102 (line in Coconut source)
    """
    last :: NonEmpty a -> a
    """  #105 (line in Coconut source)
    return ne.tail[-1] if ne.tail else ne.head  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #102 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #109 (line in Coconut source)

def init(ne: NonEmpty[_coconut_typevar_A_7]) -> T.List[_coconut_typevar_A_7]:  #109 (line in Coconut source)
    """
    init :: NonEmpty a -> [a]
    """  #112 (line in Coconut source)
    return toList(ne)[:-1]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #109 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def cons(x: _coconut_typevar_A_8, ne: NonEmpty[_coconut_typevar_A_8]) -> NonEmpty[_coconut_typevar_A_8]:  #116 (line in Coconut source)
    """
    (<|) :: a -> NonEmpty a -> NonEmpty a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x, toList(ne))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #116 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #123 (line in Coconut source)

def uncons(ne: NonEmpty[_coconut_typevar_A_9]) -> (_coconut.typing.Tuple[_coconut_typevar_A_9, Maybe[NonEmpty[_coconut_typevar_A_9]]]):  #123 (line in Coconut source)
    """
    uncons :: NonEmpty a -> (a, Maybe (NonEmpty a))
    """  #126 (line in Coconut source)
    return (ne.head, nonEmpty(ne.tail))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #123 (line in Coconut source)


def length(ne: NonEmpty[T.Any]) -> int:  #130 (line in Coconut source)
    """
    length :: NonEmpty a -> Int
    """  #133 (line in Coconut source)
    return 1 + len(ne.tail)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #130 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_2], ne: NonEmpty[_coconut_typevar_A_10]) -> NonEmpty[_coconut_typevar_B_2]:  #137 (line in Coconut source)
    """
    map :: (a -> b) -> NonEmpty a -> NonEmpty b
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(ne.__fmap__)(func)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #137 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def reverse(ne: NonEmpty[_coconut_typevar_A_11]) -> NonEmpty[_coconut_typevar_A_11]:  #144 (line in Coconut source)
    """
    reverse :: NonEmpty a -> NonEmpty a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(toList(ne)[::-1])  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #144 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def sort(ne: NonEmpty[_coconut_typevar_A_12]) -> NonEmpty[_coconut_typevar_A_12]:  #151 (line in Coconut source)
    """
    sort :: Ord a => NonEmpty a -> NonEmpty a
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne)))  # type: ignore  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #151 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_A_13], T.Any], ne: NonEmpty[_coconut_typevar_A_13]) -> NonEmpty[_coconut_typevar_A_13]:  #158 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> NonEmpty a -> NonEmpty a
    """  #161 (line in Coconut source)
    from prelude.Data.List import sortBy as list_sortBy  #162 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list_sortBy(cmp, toList(ne)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #158 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def sortWith(key: _coconut.typing.Callable[[_coconut_typevar_A_14], T.Any], ne: NonEmpty[_coconut_typevar_A_14]) -> NonEmpty[_coconut_typevar_A_14]:  #166 (line in Coconut source)
    """
    sortWith :: Ord o => (a -> o) -> NonEmpty a -> NonEmpty a
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne), key=key))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortWith)  #166 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #173 (line in Coconut source)

def groupBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_15]) -> T.List[NonEmpty[_coconut_typevar_A_15]]:  #173 (line in Coconut source)
    """
    groupBy :: Foldable f => (a -> a -> Bool) -> f a -> [NonEmpty a]
    """  #176 (line in Coconut source)
    from prelude.Data.List import groupBy as list_groupBy  #177 (line in Coconut source)
    return [fromList(g) for g in list_groupBy(eq, list(xs))]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #173 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> T.List[NonEmpty[_coconut_typevar_A_16]]:  #181 (line in Coconut source)
    """
    group :: (Foldable f, Eq a) => f a -> [NonEmpty a]
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #181 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def groupWith(key: _coconut.typing.Callable[[_coconut_typevar_A_17], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> T.List[NonEmpty[_coconut_typevar_A_17]]:  #188 (line in Coconut source)
    """
    groupWith :: (Foldable f, Eq b) => (a -> b) -> f a -> [NonEmpty a]
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)(lambda x, y: key(x) == key(y), xs)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith)  #188 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #195 (line in Coconut source)

def groupAllWith(key: _coconut.typing.Callable[[_coconut_typevar_A_18], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.List[NonEmpty[_coconut_typevar_A_18]]:  #195 (line in Coconut source)
    """
    groupAllWith :: Ord b => (a -> b) -> [a] -> [NonEmpty a]
    -- Coconut's collectby, in key order
    """  #199 (line in Coconut source)
    return [fromList(members) for _, members in sorted(collectby(key, xs).items(), key=_coconut.operator.itemgetter((0)))]  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith)  #195 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def zip(ne1: NonEmpty[_coconut_typevar_A_19], ne2: NonEmpty[_coconut_typevar_B_3]) -> NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_19, _coconut_typevar_B_3])]:  #203 (line in Coconut source)
    """
    zip :: NonEmpty a -> NonEmpty b -> NonEmpty (a, b)
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list(_builtins.zip(toList(ne1), toList(ne2))))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #203 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_B_4], _coconut_typevar_C_0], ne1: NonEmpty[_coconut_typevar_A_20], ne2: NonEmpty[_coconut_typevar_B_4]) -> NonEmpty[_coconut_typevar_C_0]:  #210 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> NonEmpty a -> NonEmpty b -> NonEmpty c
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([func(x, y) for x, y in _builtins.zip(toList(ne1), toList(ne2))])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #210 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #217 (line in Coconut source)

def unzip(ne: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut_typevar_B_5])]) -> (_coconut.typing.Tuple[NonEmpty[_coconut_typevar_A_21], NonEmpty[_coconut_typevar_B_5]]):  #217 (line in Coconut source)
    """
    unzip :: Functor f => f (a, b) -> (f a, f b)
    """  #220 (line in Coconut source)
    return (NonEmpty(ne.head[0], [x for x, _ in ne.tail]), NonEmpty(ne.head[1], [y for _, y in ne.tail]))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #217 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def singleton(x: _coconut_typevar_A_22) -> NonEmpty[_coconut_typevar_A_22]:  #224 (line in Coconut source)
    """
    singleton :: a -> NonEmpty a
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #224 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def at(ne: NonEmpty[_coconut_typevar_A_23], n: int) -> _coconut_typevar_A_23:  #231 (line in Coconut source)
    """
    (!!) :: HasCallStack => NonEmpty a -> Int -> a
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_L.at)(toList(ne), n)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #231 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def append(ne1: NonEmpty[_coconut_typevar_A_24], ne2: NonEmpty[_coconut_typevar_A_24]) -> NonEmpty[_coconut_typevar_A_24]:  #238 (line in Coconut source)
    """
    append :: NonEmpty a -> NonEmpty a -> NonEmpty a
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne1.head, ne1.tail + toList(ne2))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #238 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def appendList(ne: NonEmpty[_coconut_typevar_A_25], xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> NonEmpty[_coconut_typevar_A_25]:  #245 (line in Coconut source)
    """
    appendList :: NonEmpty a -> [a] -> NonEmpty a
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne.head, ne.tail + list(xs))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendList)  #245 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def prependList(xs: _coconut.typing.Iterable[_coconut_typevar_A_26], ne: NonEmpty[_coconut_typevar_A_26]) -> NonEmpty[_coconut_typevar_A_26]:  #252 (line in Coconut source)
    """
    prependList :: [a] -> NonEmpty a -> NonEmpty a
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list(xs) + toList(ne))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependList)  #252 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_6], (_coconut.typing.Tuple[_coconut_typevar_A_27, Maybe[_coconut_typevar_B_6]])], seed: _coconut_typevar_B_6) -> NonEmpty[_coconut_typevar_A_27]:  #259 (line in Coconut source)
    """
    unfoldr :: (a -> (b, Maybe a)) -> a -> NonEmpty b
    -- func gives an element and maybe the next seed
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.unfoldr(_coconut_partial(fmap, func), Just(seed)))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #259 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_28, ne: NonEmpty[_coconut_typevar_A_28]) -> NonEmpty[_coconut_typevar_A_28]:  #267 (line in Coconut source)
    """
    intersperse :: a -> NonEmpty a -> NonEmpty a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.intersperse(sep, toList(ne)))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #267 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_7, _coconut_typevar_A_29], _coconut_typevar_B_7], init: _coconut_typevar_B_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> NonEmpty[_coconut_typevar_B_7]:  #274 (line in Coconut source)
    """
    scanl :: Foldable f => (b -> a -> b) -> b -> f a -> NonEmpty b
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl(func, init, list(xs)))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #274 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #281 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_30, _coconut_typevar_B_8], _coconut_typevar_B_8], init: _coconut_typevar_B_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> NonEmpty[_coconut_typevar_B_8]:  #281 (line in Coconut source)
    """
    scanr :: Foldable f => (a -> b -> b) -> b -> f a -> NonEmpty b
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr(func, init, list(xs)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #281 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_A_31], _coconut_typevar_A_31], ne: NonEmpty[_coconut_typevar_A_31]) -> NonEmpty[_coconut_typevar_A_31]:  #288 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl1(func, toList(ne)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #288 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_32, _coconut_typevar_A_32], _coconut_typevar_A_32], ne: NonEmpty[_coconut_typevar_A_32]) -> NonEmpty[_coconut_typevar_A_32]:  #295 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr1(func, toList(ne)))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #295 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def transpose(nes: NonEmpty[NonEmpty[_coconut_typevar_A_33]]) -> NonEmpty[NonEmpty[_coconut_typevar_A_33]]:  #302 (line in Coconut source)
    """
    transpose :: NonEmpty (NonEmpty a) -> NonEmpty (NonEmpty a)
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(row) for row in _L.transpose([toList(ne) for ne in toList(nes)])])  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #302 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_34]]:  #309 (line in Coconut source)
    """
    inits :: Foldable f => f a -> NonEmpty [a]
    -- starts with []
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.inits(list(xs)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #309 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_35]]:  #317 (line in Coconut source)
    """
    tails :: Foldable f => f a -> NonEmpty [a]
    -- ends with []
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.tails(list(xs)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #317 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def inits1(ne: NonEmpty[_coconut_typevar_A_36]) -> NonEmpty[NonEmpty[_coconut_typevar_A_36]]:  #325 (line in Coconut source)
    """
    inits1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.inits(toList(ne))[1:]])  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #325 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def tails1(ne: NonEmpty[_coconut_typevar_A_37]) -> NonEmpty[NonEmpty[_coconut_typevar_A_37]]:  #332 (line in Coconut source)
    """
    tails1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.tails(toList(ne))[:-1]])  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #332 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def insert(x: _coconut_typevar_A_38, xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> NonEmpty[_coconut_typevar_A_38]:  #339 (line in Coconut source)
    """
    insert :: (Foldable f, Ord a) => a -> f a -> NonEmpty a
    -- inserts x before the first element that's greater than it
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.insert(x, list(xs)))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #339 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #347 (line in Coconut source)

def take(n: int, ne: NonEmpty[_coconut_typevar_A_39]) -> T.List[_coconut_typevar_A_39]:  #347 (line in Coconut source)
    """
    take :: Int -> NonEmpty a -> [a]
    """  #350 (line in Coconut source)
    return toList(ne)[:max(n, 0)]  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #347 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #354 (line in Coconut source)

def drop(n: int, ne: NonEmpty[_coconut_typevar_A_40]) -> T.List[_coconut_typevar_A_40]:  #354 (line in Coconut source)
    """
    drop :: Int -> NonEmpty a -> [a]
    """  #357 (line in Coconut source)
    return toList(ne)[max(n, 0):]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #354 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #361 (line in Coconut source)

def splitAt(n: int, ne: NonEmpty[_coconut_typevar_A_41]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_41], T.List[_coconut_typevar_A_41]]):  #361 (line in Coconut source)
    """
    splitAt :: Int -> NonEmpty a -> ([a], [a])
    """  #364 (line in Coconut source)
    return (take(n, ne), drop(n, ne))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #361 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #368 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_42], bool], ne: NonEmpty[_coconut_typevar_A_42]) -> T.List[_coconut_typevar_A_42]:  #368 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #371 (line in Coconut source)
    return (list)(_L.takeWhile(pred, toList(ne)))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #368 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #375 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_43], bool], ne: NonEmpty[_coconut_typevar_A_43]) -> T.List[_coconut_typevar_A_43]:  #375 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #378 (line in Coconut source)
    return (list)(_L.dropWhile(pred, toList(ne)))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #375 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_44], bool], ne: NonEmpty[_coconut_typevar_A_44]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_44], _coconut.typing.Sequence[_coconut_typevar_A_44]]):  #382 (line in Coconut source)
    """
    span :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(_L.span)(pred, toList(ne))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #382 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_45], bool], ne: NonEmpty[_coconut_typevar_A_45]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_45], _coconut.typing.Sequence[_coconut_typevar_A_45]]):  #389 (line in Coconut source)
    """
    break :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), ne)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #389 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #396 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_46], bool], ne: NonEmpty[_coconut_typevar_A_46]) -> T.List[_coconut_typevar_A_46]:  #396 (line in Coconut source)
    """
    filter :: (a -> Bool) -> NonEmpty a -> [a]
    """  #399 (line in Coconut source)
    return [x for x in toList(ne) if pred(x)]  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #396 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], ne: NonEmpty[_coconut_typevar_A_47]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_47], _coconut.typing.Sequence[_coconut_typevar_A_47]]):  #403 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(_L.partition)(pred, toList(ne))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #403 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #410 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def isPrefixOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_48], ne: NonEmpty[_coconut_typevar_A_48]) -> bool:  #410 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> NonEmpty a -> Bool
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_L.isPrefixOf)(list(xs), toList(ne))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #410 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def nubBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_49, _coconut_typevar_A_49], bool], ne: NonEmpty[_coconut_typevar_A_49]) -> NonEmpty[_coconut_typevar_A_49]:  #417 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty a
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.nubBy(eq, toList(ne)))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #417 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def nub(ne: NonEmpty[_coconut_typevar_A_50]) -> NonEmpty[_coconut_typevar_A_50]:  #424 (line in Coconut source)
    """
    nub :: Eq a => NonEmpty a -> NonEmpty a
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), ne)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #424 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #431 (line in Coconut source)

@_coconut_tco  #431 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_51], T.Any], ne: NonEmpty[_coconut_typevar_A_51]) -> NonEmpty[_coconut_typevar_A_51]:  #431 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty a
    -- (key is called once per element)
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.sortOn(key, toList(ne)))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #431 (line in Coconut source)


_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def groupBy1(eq: _coconut.typing.Callable[[_coconut_typevar_A_52, _coconut_typevar_A_52], bool], ne: NonEmpty[_coconut_typevar_A_52]) -> NonEmpty[NonEmpty[_coconut_typevar_A_52]]:  #439 (line in Coconut source)
    """
    groupBy1 :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupBy(eq, toList(ne)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy1)  #439 (line in Coconut source)


_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def group1(ne: NonEmpty[_coconut_typevar_A_53]) -> NonEmpty[NonEmpty[_coconut_typevar_A_53]]:  #446 (line in Coconut source)
    """
    group1 :: Eq a => NonEmpty a -> NonEmpty (NonEmpty a)
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(groupBy1)((_coconut.operator.eq), ne)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group1)  #446 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def groupWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_54], T.Any], ne: NonEmpty[_coconut_typevar_A_54]) -> NonEmpty[NonEmpty[_coconut_typevar_A_54]]:  #453 (line in Coconut source)
    """
    groupWith1 :: Eq b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupWith(key, toList(ne)))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith1)  #453 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #460 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def groupAllWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_55], T.Any], ne: NonEmpty[_coconut_typevar_A_55]) -> NonEmpty[NonEmpty[_coconut_typevar_A_55]]:  #460 (line in Coconut source)
    """
    groupAllWith1 :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupAllWith(key, toList(ne)))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith1)  #460 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #467 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_56]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_56]]:  #467 (line in Coconut source)
    """
    permutations :: [a] -> NonEmpty [a]
    -- in Data.List's order, starting with xs itself
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.permutations(list(xs)))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #467 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #475 (line in Coconut source)

@_coconut_tco  #475 (line in Coconut source)
def permutations1(ne: NonEmpty[_coconut_typevar_A_57]) -> NonEmpty[NonEmpty[_coconut_typevar_A_57]]:  #475 (line in Coconut source)
    """
    permutations1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.permutations(toList(ne))])  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations1)  #475 (line in Coconut source)


def xor(ne: NonEmpty[bool]) -> bool:  #482 (line in Coconut source)
    """
    xor :: NonEmpty Bool -> Bool
    -- whether an odd number of the elements are True
    """  #486 (line in Coconut source)
    return (reduce)((_coconut.operator.ne), toList(ne))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #482 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def some1(v: T.Any) -> T.Any:  #490 (line in Coconut source)
    """
    some1 :: Alternative f => f a -> f (NonEmpty a)
    """  #493 (line in Coconut source)
    from prelude.Control.Applicative import some  #494 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, some(v))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some1)  #490 (line in Coconut source)


def sconcat(ne: NonEmpty[T.Any]) -> T.Any:  #498 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #501 (line in Coconut source)
    return (reduce)(mappend, ne.tail, ne.head)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def compareLength(ne: NonEmpty[T.Any], n: int) -> T.Any:  #505 (line in Coconut source)
    """
    compareLength :: NonEmpty a -> Int -> Ordering
    -- only looks at as much of ne as it has to
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(_L.compareLength)(ne.tail, n - 1)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #505 (line in Coconut source)


__all__ = [  #513 (line in Coconut source)
    "NonEmpty",  #514 (line in Coconut source)
    "nonEmpty",  #515 (line in Coconut source)
    "fromList",  #516 (line in Coconut source)
    "toList",  #517 (line in Coconut source)
    "head",  #518 (line in Coconut source)
    "tail",  #519 (line in Coconut source)
    "last",  #520 (line in Coconut source)
    "init",  #521 (line in Coconut source)
    "cons",  #522 (line in Coconut source)
    "uncons",  #523 (line in Coconut source)
    "length",  #524 (line in Coconut source)
    "map",  #525 (line in Coconut source)
    "reverse",  #526 (line in Coconut source)
    "sort",  #527 (line in Coconut source)
    "sortBy",  #528 (line in Coconut source)
    "sortWith",  #529 (line in Coconut source)
    "groupBy",  #530 (line in Coconut source)
    "group",  #531 (line in Coconut source)
    "groupWith",  #532 (line in Coconut source)
    "groupAllWith",  #533 (line in Coconut source)
    "zip",  #534 (line in Coconut source)
    "zipWith",  #535 (line in Coconut source)
    "unzip",  #536 (line in Coconut source)
    "sconcat",  #537 (line in Coconut source)
    "singleton",  #538 (line in Coconut source)
    "at",  #539 (line in Coconut source)
    "append",  #540 (line in Coconut source)
    "appendList",  #541 (line in Coconut source)
    "prependList",  #542 (line in Coconut source)
    "unfoldr",  #543 (line in Coconut source)
    "intersperse",  #544 (line in Coconut source)
    "scanl",  #545 (line in Coconut source)
    "scanr",  #546 (line in Coconut source)
    "scanl1",  #547 (line in Coconut source)
    "scanr1",  #548 (line in Coconut source)
    "transpose",  #549 (line in Coconut source)
    "inits",  #550 (line in Coconut source)
    "tails",  #551 (line in Coconut source)
    "inits1",  #552 (line in Coconut source)
    "tails1",  #553 (line in Coconut source)
    "insert",  #554 (line in Coconut source)
    "take",  #555 (line in Coconut source)
    "drop",  #556 (line in Coconut source)
    "splitAt",  #557 (line in Coconut source)
    "takeWhile",  #558 (line in Coconut source)
    "dropWhile",  #559 (line in Coconut source)
    "span",  #560 (line in Coconut source)
    "break_",  #561 (line in Coconut source)
    "filter",  #562 (line in Coconut source)
    "partition",  #563 (line in Coconut source)
    "isPrefixOf",  #564 (line in Coconut source)
    "nubBy",  #565 (line in Coconut source)
    "nub",  #566 (line in Coconut source)
    "sortOn",  #567 (line in Coconut source)
    "groupBy1",  #568 (line in Coconut source)
    "group1",  #569 (line in Coconut source)
    "groupWith1",  #570 (line in Coconut source)
    "groupAllWith1",  #571 (line in Coconut source)
    "permutations",  #572 (line in Coconut source)
    "permutations1",  #573 (line in Coconut source)
    "xor",  #574 (line in Coconut source)
    "some1",  #575 (line in Coconut source)
    "compareLength"]  #576 (line in Coconut source)
