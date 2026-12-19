#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x16edbdce

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Data/List/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.show import showsPrec  #17 (line in Coconut source)
from prelude.util import readable_infix_constructors  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #39 (line in Coconut source)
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
class NonEmpty(_coconut_data_fields_NonEmpty[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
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
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __new__(cls, head: _coconut_typevar_A_0, tail: _coconut.typing.Iterable[_coconut_typevar_A_0]=()) -> NonEmpty[_coconut_typevar_A_0]:  #29 (line in Coconut source)
        return makedata(cls, head, list(tail))  # type: ignore  #30 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #32 (line in Coconut source)
        return [self.head,] + self.tail  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NonEmpty[_coconut_typevar_B_0]:  #34 (line in Coconut source)
        return _coconut_tail_call(NonEmpty, func(self.head), [func(x) for x in self.tail])  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __pure__(x: T.Any) -> NonEmpty[T.Any]:  #37 (line in Coconut source)
        return _coconut_tail_call(NonEmpty, x)  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], NonEmpty[_coconut_typevar_B_1]]) -> NonEmpty[_coconut_typevar_B_1]:  #39 (line in Coconut source)
        return _coconut_tail_call(fromList, [y for x in toList(self) for y in toList(func(x))])  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __mappend__(self, other: NonEmpty[_coconut_typevar_A_0]) -> NonEmpty[_coconut_typevar_A_0]:  #42 (line in Coconut source)
        return _coconut_tail_call(NonEmpty, self.head, self.tail + toList(other))  #42 (line in Coconut source)


    def __traverse__(self, func: T.Any) -> T.Any:  #44 (line in Coconut source)
        from prelude.base.foldable import traverse  #45 (line in Coconut source)
        return fmap(fromList, traverse(func, toList(self)))  #46 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #48 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :| " + showsPrec(6, self.tail)(""))  #50 (line in Coconut source)

        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 5 else _coconut_where_inner_0) + s  #49 (line in Coconut source)


    def __lt__(self, other: NonEmpty[_coconut_typevar_A_0]) -> bool:  # type: ignore  #52 (line in Coconut source)
        return toList(self) < toList(other)  # type: ignore  #52 (line in Coconut source)



readable_infix_constructors[":|"] = (5, NonEmpty)  # NOQA (registering the constructor with read)  #55 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #58 (line in Coconut source)

def nonEmpty(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Maybe[NonEmpty[_coconut_typevar_A_1]]:  #58 (line in Coconut source)
    """
    nonEmpty :: [a] -> Maybe (NonEmpty a)
    """  #61 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #63 (line in Coconut source)


    return Just(NonEmpty(_coconut_where_items_0[0], _coconut_where_items_0[1:])) if _coconut_where_items_0 else nothing  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #58 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #62 (line in Coconut source)

def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #66 (line in Coconut source)
    """
    fromList :: [a] -> NonEmpty a
    -- raises ErrorCall on an empty list
    """  #70 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #72 (line in Coconut source)


    return NonEmpty(_coconut_where_items_1[0], _coconut_where_items_1[1:]) if _coconut_where_items_1 else error("NonEmpty.fromList: empty list")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #66 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #71 (line in Coconut source)

def toList(ne: NonEmpty[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #75 (line in Coconut source)
    """
    toList :: NonEmpty a -> [a]
    """  #78 (line in Coconut source)
    return [ne.head,] + ne.tail  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #75 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #82 (line in Coconut source)

def head(ne: NonEmpty[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #82 (line in Coconut source)
    """
    head :: NonEmpty a -> a
    """  #85 (line in Coconut source)
    return ne.head  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #82 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #89 (line in Coconut source)

def tail(ne: NonEmpty[_coconut_typevar_A_5]) -> T.List[_coconut_typevar_A_5]:  #89 (line in Coconut source)
    """
    tail :: NonEmpty a -> [a]
    """  #92 (line in Coconut source)
    return ne.tail  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #89 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #96 (line in Coconut source)

def last(ne: NonEmpty[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #96 (line in Coconut source)
    """
    last :: NonEmpty a -> a
    """  #99 (line in Coconut source)
    return ne.tail[-1] if ne.tail else ne.head  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #96 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #103 (line in Coconut source)

def init(ne: NonEmpty[_coconut_typevar_A_7]) -> T.List[_coconut_typevar_A_7]:  #103 (line in Coconut source)
    """
    init :: NonEmpty a -> [a]
    """  #106 (line in Coconut source)
    return toList(ne)[:-1]  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #103 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def cons(x: _coconut_typevar_A_8, ne: NonEmpty[_coconut_typevar_A_8]) -> NonEmpty[_coconut_typevar_A_8]:  #110 (line in Coconut source)
    """
    (<|) :: a -> NonEmpty a -> NonEmpty a
    """  #113 (line in Coconut source)
    return _coconut_tail_call(NonEmpty, x, toList(ne))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #110 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #117 (line in Coconut source)

def uncons(ne: NonEmpty[_coconut_typevar_A_9]) -> (_coconut.typing.Tuple[_coconut_typevar_A_9, Maybe[NonEmpty[_coconut_typevar_A_9]]]):  #117 (line in Coconut source)
    """
    uncons :: NonEmpty a -> (a, Maybe (NonEmpty a))
    """  #120 (line in Coconut source)
    return (ne.head, nonEmpty(ne.tail))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #117 (line in Coconut source)


def length(ne: NonEmpty[T.Any]) -> int:  #124 (line in Coconut source)
    """
    length :: NonEmpty a -> Int
    """  #127 (line in Coconut source)
    return 1 + len(ne.tail)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #124 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #131 (line in Coconut source)

def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_2], ne: NonEmpty[_coconut_typevar_A_10]) -> NonEmpty[_coconut_typevar_B_2]:  #131 (line in Coconut source)
    """
    map :: (a -> b) -> NonEmpty a -> NonEmpty b
    """  #134 (line in Coconut source)
    return fmap(func, ne)  # type: ignore  # (see "Typing fmap" in docs/haskell-in-coconut.md)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #131 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def reverse(ne: NonEmpty[_coconut_typevar_A_11]) -> NonEmpty[_coconut_typevar_A_11]:  #138 (line in Coconut source)
    """
    reverse :: NonEmpty a -> NonEmpty a
    """  #141 (line in Coconut source)
    return _coconut_tail_call(fromList, toList(ne)[::-1])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #138 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def sort(ne: NonEmpty[_coconut_typevar_A_12]) -> NonEmpty[_coconut_typevar_A_12]:  #145 (line in Coconut source)
    """
    sort :: Ord a => NonEmpty a -> NonEmpty a
    """  #148 (line in Coconut source)
    return _coconut_tail_call(fromList, sorted(toList(ne)))  # type: ignore  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #145 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_A_13], T.Any], ne: NonEmpty[_coconut_typevar_A_13]) -> NonEmpty[_coconut_typevar_A_13]:  #152 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> NonEmpty a -> NonEmpty a
    """  #155 (line in Coconut source)
    from prelude.Data.List import sortBy as list_sortBy  #156 (line in Coconut source)
    return _coconut_tail_call(fromList, list_sortBy(cmp, toList(ne)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #152 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def sortWith(key: _coconut.typing.Callable[[_coconut_typevar_A_14], T.Any], ne: NonEmpty[_coconut_typevar_A_14]) -> NonEmpty[_coconut_typevar_A_14]:  #160 (line in Coconut source)
    """
    sortWith :: Ord o => (a -> o) -> NonEmpty a -> NonEmpty a
    """  #163 (line in Coconut source)
    return _coconut_tail_call(fromList, sorted(toList(ne), key=key))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortWith)  #160 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #167 (line in Coconut source)

def groupBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_15]) -> T.List[NonEmpty[_coconut_typevar_A_15]]:  #167 (line in Coconut source)
    """
    groupBy :: Foldable f => (a -> a -> Bool) -> f a -> [NonEmpty a]
    """  #170 (line in Coconut source)
    from prelude.Data.List import groupBy as list_groupBy  #171 (line in Coconut source)
    return [fromList(g) for g in list_groupBy(eq, list(xs))]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #167 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> T.List[NonEmpty[_coconut_typevar_A_16]]:  #175 (line in Coconut source)
    """
    group :: (Foldable f, Eq a) => f a -> [NonEmpty a]
    """  #178 (line in Coconut source)
    return _coconut_tail_call(groupBy, (_coconut.operator.eq), xs)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #175 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def groupWith(key: _coconut.typing.Callable[[_coconut_typevar_A_17], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> T.List[NonEmpty[_coconut_typevar_A_17]]:  #182 (line in Coconut source)
    """
    groupWith :: (Foldable f, Eq b) => (a -> b) -> f a -> [NonEmpty a]
    """  #185 (line in Coconut source)
    return _coconut_tail_call(groupBy, lambda x, y: key(x) == key(y), xs)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith)  #182 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #189 (line in Coconut source)

def groupAllWith(key: _coconut.typing.Callable[[_coconut_typevar_A_18], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.List[NonEmpty[_coconut_typevar_A_18]]:  #189 (line in Coconut source)
    """
    groupAllWith :: Ord b => (a -> b) -> [a] -> [NonEmpty a]
    -- Coconut's collectby, in key order
    """  #193 (line in Coconut source)
    return [fromList(members) for _, members in sorted(collectby(key, xs).items(), key=_coconut.operator.itemgetter((0)))]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith)  #189 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def zip(ne1: NonEmpty[_coconut_typevar_A_19], ne2: NonEmpty[_coconut_typevar_B_3]) -> NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_19, _coconut_typevar_B_3])]:  #197 (line in Coconut source)
    """
    zip :: NonEmpty a -> NonEmpty b -> NonEmpty (a, b)
    """  #200 (line in Coconut source)
    return _coconut_tail_call(fromList, list(_builtins.zip(toList(ne1), toList(ne2))))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #197 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_B_4], _coconut_typevar_C_0], ne1: NonEmpty[_coconut_typevar_A_20], ne2: NonEmpty[_coconut_typevar_B_4]) -> NonEmpty[_coconut_typevar_C_0]:  #204 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> NonEmpty a -> NonEmpty b -> NonEmpty c
    """  #207 (line in Coconut source)
    return _coconut_tail_call(fromList, [func(x, y) for x, y in _builtins.zip(toList(ne1), toList(ne2))])  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #204 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #211 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #211 (line in Coconut source)

def unzip(ne: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut_typevar_B_5])]) -> (_coconut.typing.Tuple[NonEmpty[_coconut_typevar_A_21], NonEmpty[_coconut_typevar_B_5]]):  #211 (line in Coconut source)
    """
    unzip :: Functor f => f (a, b) -> (f a, f b)
    """  #214 (line in Coconut source)
    return (NonEmpty(ne.head[0], [x for x, _ in ne.tail]), NonEmpty(ne.head[1], [y for _, y in ne.tail]))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #211 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def singleton(x: _coconut_typevar_A_22) -> NonEmpty[_coconut_typevar_A_22]:  #218 (line in Coconut source)
    """
    singleton :: a -> NonEmpty a
    """  #221 (line in Coconut source)
    return _coconut_tail_call(NonEmpty, x)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #218 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def at(ne: NonEmpty[_coconut_typevar_A_23], n: int) -> _coconut_typevar_A_23:  #225 (line in Coconut source)
    """
    (!!) :: HasCallStack => NonEmpty a -> Int -> a
    """  #228 (line in Coconut source)
    return _coconut_tail_call(_L.at, toList(ne), n)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #225 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def append(ne1: NonEmpty[_coconut_typevar_A_24], ne2: NonEmpty[_coconut_typevar_A_24]) -> NonEmpty[_coconut_typevar_A_24]:  #232 (line in Coconut source)
    """
    append :: NonEmpty a -> NonEmpty a -> NonEmpty a
    """  #235 (line in Coconut source)
    return _coconut_tail_call(NonEmpty, ne1.head, ne1.tail + toList(ne2))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #232 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def appendList(ne: NonEmpty[_coconut_typevar_A_25], xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> NonEmpty[_coconut_typevar_A_25]:  #239 (line in Coconut source)
    """
    appendList :: NonEmpty a -> [a] -> NonEmpty a
    """  #242 (line in Coconut source)
    return _coconut_tail_call(NonEmpty, ne.head, ne.tail + list(xs))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendList)  #239 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def prependList(xs: _coconut.typing.Iterable[_coconut_typevar_A_26], ne: NonEmpty[_coconut_typevar_A_26]) -> NonEmpty[_coconut_typevar_A_26]:  #246 (line in Coconut source)
    """
    prependList :: [a] -> NonEmpty a -> NonEmpty a
    """  #249 (line in Coconut source)
    return _coconut_tail_call(fromList, list(xs) + toList(ne))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependList)  #246 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_6], (_coconut.typing.Tuple[_coconut_typevar_A_27, Maybe[_coconut_typevar_B_6]])], seed: _coconut_typevar_B_6) -> NonEmpty[_coconut_typevar_A_27]:  #253 (line in Coconut source)
    """
    unfoldr :: (a -> (b, Maybe a)) -> a -> NonEmpty b
    -- func gives an element and maybe the next seed
    """  #257 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.unfoldr(_coconut_partial(fmap, func), Just(seed)))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #253 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #261 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_28, ne: NonEmpty[_coconut_typevar_A_28]) -> NonEmpty[_coconut_typevar_A_28]:  #261 (line in Coconut source)
    """
    intersperse :: a -> NonEmpty a -> NonEmpty a
    """  #264 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.intersperse(sep, toList(ne)))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #261 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #268 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_7, _coconut_typevar_A_29], _coconut_typevar_B_7], init: _coconut_typevar_B_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> NonEmpty[_coconut_typevar_B_7]:  #268 (line in Coconut source)
    """
    scanl :: Foldable f => (b -> a -> b) -> b -> f a -> NonEmpty b
    """  #271 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.scanl(func, init, list(xs)))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #268 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_30, _coconut_typevar_B_8], _coconut_typevar_B_8], init: _coconut_typevar_B_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> NonEmpty[_coconut_typevar_B_8]:  #275 (line in Coconut source)
    """
    scanr :: Foldable f => (a -> b -> b) -> b -> f a -> NonEmpty b
    """  #278 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.scanr(func, init, list(xs)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #275 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_A_31], _coconut_typevar_A_31], ne: NonEmpty[_coconut_typevar_A_31]) -> NonEmpty[_coconut_typevar_A_31]:  #282 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #285 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.scanl1(func, toList(ne)))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #282 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_32, _coconut_typevar_A_32], _coconut_typevar_A_32], ne: NonEmpty[_coconut_typevar_A_32]) -> NonEmpty[_coconut_typevar_A_32]:  #289 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #292 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.scanr1(func, toList(ne)))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #289 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def transpose(nes: NonEmpty[NonEmpty[_coconut_typevar_A_33]]) -> NonEmpty[NonEmpty[_coconut_typevar_A_33]]:  #296 (line in Coconut source)
    """
    transpose :: NonEmpty (NonEmpty a) -> NonEmpty (NonEmpty a)
    """  #299 (line in Coconut source)
    return _coconut_tail_call((fromList), [fromList(row) for row in _L.transpose([toList(ne) for ne in toList(nes)])])  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #296 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_34]]:  #303 (line in Coconut source)
    """
    inits :: Foldable f => f a -> NonEmpty [a]
    -- starts with []
    """  #307 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.inits(list(xs)))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #303 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_35]]:  #311 (line in Coconut source)
    """
    tails :: Foldable f => f a -> NonEmpty [a]
    -- ends with []
    """  #315 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.tails(list(xs)))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #311 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def inits1(ne: NonEmpty[_coconut_typevar_A_36]) -> NonEmpty[NonEmpty[_coconut_typevar_A_36]]:  #319 (line in Coconut source)
    """
    inits1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #322 (line in Coconut source)
    return _coconut_tail_call((fromList), [fromList(xs) for xs in _L.inits(toList(ne))[1:]])  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #319 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def tails1(ne: NonEmpty[_coconut_typevar_A_37]) -> NonEmpty[NonEmpty[_coconut_typevar_A_37]]:  #326 (line in Coconut source)
    """
    tails1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #329 (line in Coconut source)
    return _coconut_tail_call((fromList), [fromList(xs) for xs in _L.tails(toList(ne))[:-1]])  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #326 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def insert(x: _coconut_typevar_A_38, xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> NonEmpty[_coconut_typevar_A_38]:  #333 (line in Coconut source)
    """
    insert :: (Foldable f, Ord a) => a -> f a -> NonEmpty a
    -- inserts x before the first element that's greater than it
    """  #337 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.insert(x, list(xs)))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #333 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #341 (line in Coconut source)

def take(n: int, ne: NonEmpty[_coconut_typevar_A_39]) -> T.List[_coconut_typevar_A_39]:  #341 (line in Coconut source)
    """
    take :: Int -> NonEmpty a -> [a]
    """  #344 (line in Coconut source)
    return toList(ne)[:max(n, 0)]  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #341 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #348 (line in Coconut source)

def drop(n: int, ne: NonEmpty[_coconut_typevar_A_40]) -> T.List[_coconut_typevar_A_40]:  #348 (line in Coconut source)
    """
    drop :: Int -> NonEmpty a -> [a]
    """  #351 (line in Coconut source)
    return toList(ne)[max(n, 0):]  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #348 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #355 (line in Coconut source)

def splitAt(n: int, ne: NonEmpty[_coconut_typevar_A_41]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_41], T.List[_coconut_typevar_A_41]]):  #355 (line in Coconut source)
    """
    splitAt :: Int -> NonEmpty a -> ([a], [a])
    """  #358 (line in Coconut source)
    return (take(n, ne), drop(n, ne))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #355 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #362 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_42], bool], ne: NonEmpty[_coconut_typevar_A_42]) -> T.List[_coconut_typevar_A_42]:  #362 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #365 (line in Coconut source)
    return (list)(_L.takeWhile(pred, toList(ne)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #362 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #369 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_43], bool], ne: NonEmpty[_coconut_typevar_A_43]) -> T.List[_coconut_typevar_A_43]:  #369 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #372 (line in Coconut source)
    return (list)(_L.dropWhile(pred, toList(ne)))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #369 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_44], bool], ne: NonEmpty[_coconut_typevar_A_44]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_44], _coconut.typing.Sequence[_coconut_typevar_A_44]]):  #376 (line in Coconut source)
    """
    span :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #379 (line in Coconut source)
    return _coconut_tail_call(_L.span, pred, toList(ne))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #376 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #383 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_45], bool], ne: NonEmpty[_coconut_typevar_A_45]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_45], _coconut.typing.Sequence[_coconut_typevar_A_45]]):  #383 (line in Coconut source)
    """
    break :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #386 (line in Coconut source)
    return _coconut_tail_call(span, _coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), ne)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #383 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #390 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_46], bool], ne: NonEmpty[_coconut_typevar_A_46]) -> T.List[_coconut_typevar_A_46]:  #390 (line in Coconut source)
    """
    filter :: (a -> Bool) -> NonEmpty a -> [a]
    """  #393 (line in Coconut source)
    return [x for x in toList(ne) if pred(x)]  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #390 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], ne: NonEmpty[_coconut_typevar_A_47]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_47], _coconut.typing.Sequence[_coconut_typevar_A_47]]):  #397 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #400 (line in Coconut source)
    return _coconut_tail_call(_L.partition, pred, toList(ne))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #397 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #404 (line in Coconut source)

@_coconut_tco  #404 (line in Coconut source)
def isPrefixOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_48], ne: NonEmpty[_coconut_typevar_A_48]) -> bool:  #404 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> NonEmpty a -> Bool
    """  #407 (line in Coconut source)
    return _coconut_tail_call(_L.isPrefixOf, list(xs), toList(ne))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #404 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #411 (line in Coconut source)

@_coconut_tco  #411 (line in Coconut source)
def nubBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_49, _coconut_typevar_A_49], bool], ne: NonEmpty[_coconut_typevar_A_49]) -> NonEmpty[_coconut_typevar_A_49]:  #411 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty a
    """  #414 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.nubBy(eq, toList(ne)))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #411 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def nub(ne: NonEmpty[_coconut_typevar_A_50]) -> NonEmpty[_coconut_typevar_A_50]:  #418 (line in Coconut source)
    """
    nub :: Eq a => NonEmpty a -> NonEmpty a
    """  #421 (line in Coconut source)
    return _coconut_tail_call(nubBy, (_coconut.operator.eq), ne)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #418 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_51], T.Any], ne: NonEmpty[_coconut_typevar_A_51]) -> NonEmpty[_coconut_typevar_A_51]:  #425 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty a
    -- (key is called once per element)
    """  #429 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.sortOn(key, toList(ne)))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #425 (line in Coconut source)


_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def groupBy1(eq: _coconut.typing.Callable[[_coconut_typevar_A_52, _coconut_typevar_A_52], bool], ne: NonEmpty[_coconut_typevar_A_52]) -> NonEmpty[NonEmpty[_coconut_typevar_A_52]]:  #433 (line in Coconut source)
    """
    groupBy1 :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #436 (line in Coconut source)
    return _coconut_tail_call((fromList), groupBy(eq, toList(ne)))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy1)  #433 (line in Coconut source)


_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def group1(ne: NonEmpty[_coconut_typevar_A_53]) -> NonEmpty[NonEmpty[_coconut_typevar_A_53]]:  #440 (line in Coconut source)
    """
    group1 :: Eq a => NonEmpty a -> NonEmpty (NonEmpty a)
    """  #443 (line in Coconut source)
    return _coconut_tail_call(groupBy1, (_coconut.operator.eq), ne)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group1)  #440 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #447 (line in Coconut source)
def groupWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_54], T.Any], ne: NonEmpty[_coconut_typevar_A_54]) -> NonEmpty[NonEmpty[_coconut_typevar_A_54]]:  #447 (line in Coconut source)
    """
    groupWith1 :: Eq b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #450 (line in Coconut source)
    return _coconut_tail_call((fromList), groupWith(key, toList(ne)))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith1)  #447 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def groupAllWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_55], T.Any], ne: NonEmpty[_coconut_typevar_A_55]) -> NonEmpty[NonEmpty[_coconut_typevar_A_55]]:  #454 (line in Coconut source)
    """
    groupAllWith1 :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #457 (line in Coconut source)
    return _coconut_tail_call((fromList), groupAllWith(key, toList(ne)))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith1)  #454 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #461 (line in Coconut source)

@_coconut_tco  #461 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_56]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_56]]:  #461 (line in Coconut source)
    """
    permutations :: [a] -> NonEmpty [a]
    -- in Data.List's order, starting with xs itself
    """  #465 (line in Coconut source)
    return _coconut_tail_call((fromList), _L.permutations(list(xs)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #461 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #469 (line in Coconut source)
def permutations1(ne: NonEmpty[_coconut_typevar_A_57]) -> NonEmpty[NonEmpty[_coconut_typevar_A_57]]:  #469 (line in Coconut source)
    """
    permutations1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #472 (line in Coconut source)
    return _coconut_tail_call((fromList), [fromList(xs) for xs in _L.permutations(toList(ne))])  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations1)  #469 (line in Coconut source)


def xor(ne: NonEmpty[bool]) -> bool:  #476 (line in Coconut source)
    """
    xor :: NonEmpty Bool -> Bool
    -- whether an odd number of the elements are True
    """  #480 (line in Coconut source)
    return (reduce)((_coconut.operator.ne), toList(ne))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #476 (line in Coconut source)


def some1(v: T.Any) -> T.Any:  #484 (line in Coconut source)
    """
    some1 :: Alternative f => f a -> f (NonEmpty a)
    """  #487 (line in Coconut source)
    from prelude.Control.Applicative import some  #488 (line in Coconut source)
    return fmap(fromList, some(v))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some1)  #484 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def sconcat(ne: NonEmpty[T.Any]) -> T.Any:  #492 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #495 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: mappend, 2: ne.head}, 3, ())), ne.tail)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #492 (line in Coconut source)


__all__ = ["NonEmpty", "nonEmpty", "fromList", "toList", "head", "tail", "last", "init", "cons", "uncons", "length", "map", "reverse", "sort", "sortBy", "sortWith", "groupBy", "group", "groupWith", "groupAllWith", "zip", "zipWith", "unzip", "sconcat", "singleton", "at", "append", "appendList", "prependList", "unfoldr", "intersperse", "scanl", "scanr", "scanl1", "scanr1", "transpose", "inits", "tails", "inits1", "tails1", "insert", "take", "drop", "splitAt", "takeWhile", "dropWhile", "span", "break_", "filter", "partition", "isPrefixOf", "nubBy", "nub", "sortOn", "groupBy1", "group1", "groupWith1", "groupAllWith1", "permutations", "permutations1", "xor", "some1"]  #499 (line in Coconut source)
