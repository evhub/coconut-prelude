#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb19479ce

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Data/List/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.NonEmpty: non-empty lists.

NonEmpty(head, tail) is Haskell's head :| tail (Coconut operators can't
contain ':'), and is shown and read as "x :| [y,z]".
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
import builtins as _builtins  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.show import showsPrec  #13 (line in Coconut source)
from prelude.util import readable_infix_constructors  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #18 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_0', tail: 'T.List[_coconut_typevar_A_0]'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def tail(self) -> 'T.List[_coconut_typevar_A_0]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.typing.NamedTuple("NonEmpty", [("head", '_coconut_typevar_A_0'), ("tail", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
@derive_data_methods  #17 (line in Coconut source)
class NonEmpty(_coconut_data_fields_NonEmpty[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    data NonEmpty a = a :| [a]
    -- NonEmpty(x, xs) is a two-field data type (so list(ne) is (head,
    --  tail)); use toList(ne) or the Foldable functions to get the elements
    """  #23 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    def __new__(cls, head: _coconut_typevar_A_0, tail: _coconut.typing.Iterable[_coconut_typevar_A_0]=()) -> NonEmpty[_coconut_typevar_A_0]:  #25 (line in Coconut source)
        return makedata(cls, head, list(tail))  # type: ignore  #26 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #28 (line in Coconut source)
        return [self.head,] + self.tail  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NonEmpty[_coconut_typevar_B_0]:  #30 (line in Coconut source)
        return _coconut_tail_call(NonEmpty, func(self.head), [func(x) for x in self.tail])  #30 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def __pure__(x: T.Any) -> NonEmpty[T.Any]:  #33 (line in Coconut source)
        return _coconut_tail_call(NonEmpty, x)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], NonEmpty[_coconut_typevar_B_1]]) -> NonEmpty[_coconut_typevar_B_1]:  #35 (line in Coconut source)
        return _coconut_tail_call(fromList, [y for x in toList(self) for y in toList(func(x))])  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __mappend__(self, other: NonEmpty[_coconut_typevar_A_0]) -> NonEmpty[_coconut_typevar_A_0]:  #38 (line in Coconut source)
        return _coconut_tail_call(NonEmpty, self.head, self.tail + toList(other))  #38 (line in Coconut source)


    def __traverse__(self, func: T.Any) -> T.Any:  #40 (line in Coconut source)
        from prelude.base.foldable import traverse  #41 (line in Coconut source)
        return fmap(fromList, traverse(func, toList(self)))  #42 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #44 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :| " + showsPrec(6, self.tail)(""))  #46 (line in Coconut source)

        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 5 else _coconut_where_inner_0) + s  #45 (line in Coconut source)


    def __lt__(self, other: NonEmpty[_coconut_typevar_A_0]) -> bool:  # type: ignore  #48 (line in Coconut source)
        return toList(self) < toList(other)  # type: ignore  #48 (line in Coconut source)



readable_infix_constructors[":|"] = (5, NonEmpty)  # NOQA (registering the constructor with read)  #51 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)

def nonEmpty(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Maybe[NonEmpty[_coconut_typevar_A_1]]:  #54 (line in Coconut source)
    """
    nonEmpty :: [a] -> Maybe (NonEmpty a)
    """  #57 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #59 (line in Coconut source)


    return Just(NonEmpty(_coconut_where_items_0[0], _coconut_where_items_0[1:])) if _coconut_where_items_0 else nothing  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #54 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #58 (line in Coconut source)

def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #62 (line in Coconut source)
    """
    fromList :: [a] -> NonEmpty a
    -- raises ErrorCall on an empty list
    """  #66 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #68 (line in Coconut source)


    return NonEmpty(_coconut_where_items_1[0], _coconut_where_items_1[1:]) if _coconut_where_items_1 else error("NonEmpty.fromList: empty list")  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #62 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #67 (line in Coconut source)

def toList(ne: NonEmpty[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #71 (line in Coconut source)
    """
    toList :: NonEmpty a -> [a]
    """  #74 (line in Coconut source)
    return [ne.head,] + ne.tail  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #71 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #78 (line in Coconut source)

def head(ne: NonEmpty[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #78 (line in Coconut source)
    """
    head :: NonEmpty a -> a
    """  #81 (line in Coconut source)
    return ne.head  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #78 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #85 (line in Coconut source)

def tail(ne: NonEmpty[_coconut_typevar_A_5]) -> T.List[_coconut_typevar_A_5]:  #85 (line in Coconut source)
    """
    tail :: NonEmpty a -> [a]
    """  #88 (line in Coconut source)
    return ne.tail  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #85 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #92 (line in Coconut source)

def last(ne: NonEmpty[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #92 (line in Coconut source)
    """
    last :: NonEmpty a -> a
    """  #95 (line in Coconut source)
    return ne.tail[-1] if ne.tail else ne.head  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #92 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #99 (line in Coconut source)

def init(ne: NonEmpty[_coconut_typevar_A_7]) -> T.List[_coconut_typevar_A_7]:  #99 (line in Coconut source)
    """
    init :: NonEmpty a -> [a]
    """  #102 (line in Coconut source)
    return toList(ne)[:-1]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #99 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def cons(x: _coconut_typevar_A_8, ne: NonEmpty[_coconut_typevar_A_8]) -> NonEmpty[_coconut_typevar_A_8]:  #106 (line in Coconut source)
    """
    (<|) :: a -> NonEmpty a -> NonEmpty a
    """  #109 (line in Coconut source)
    return _coconut_tail_call(NonEmpty, x, toList(ne))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #106 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #113 (line in Coconut source)

def uncons(ne: NonEmpty[_coconut_typevar_A_9]) -> (_coconut.typing.Tuple[_coconut_typevar_A_9, Maybe[NonEmpty[_coconut_typevar_A_9]]]):  #113 (line in Coconut source)
    """
    uncons :: NonEmpty a -> (a, Maybe (NonEmpty a))
    """  #116 (line in Coconut source)
    return (ne.head, nonEmpty(ne.tail))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #113 (line in Coconut source)


def length(ne: NonEmpty[T.Any]) -> int:  #120 (line in Coconut source)
    """
    length :: NonEmpty a -> Int
    """  #123 (line in Coconut source)
    return 1 + len(ne.tail)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #120 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #127 (line in Coconut source)

def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_2], ne: NonEmpty[_coconut_typevar_A_10]) -> NonEmpty[_coconut_typevar_B_2]:  #127 (line in Coconut source)
    """
    map :: (a -> b) -> NonEmpty a -> NonEmpty b
    """  #130 (line in Coconut source)
    return fmap(func, ne)  # type: ignore  # (see "Typing fmap" in docs/haskell-in-coconut.md)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #127 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def reverse(ne: NonEmpty[_coconut_typevar_A_11]) -> NonEmpty[_coconut_typevar_A_11]:  #134 (line in Coconut source)
    """
    reverse :: NonEmpty a -> NonEmpty a
    """  #137 (line in Coconut source)
    return _coconut_tail_call(fromList, toList(ne)[::-1])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #134 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def sort(ne: NonEmpty[_coconut_typevar_A_12]) -> NonEmpty[_coconut_typevar_A_12]:  #141 (line in Coconut source)
    """
    sort :: Ord a => NonEmpty a -> NonEmpty a
    """  #144 (line in Coconut source)
    return _coconut_tail_call(fromList, sorted(toList(ne)))  # type: ignore  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #141 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_A_13], T.Any], ne: NonEmpty[_coconut_typevar_A_13]) -> NonEmpty[_coconut_typevar_A_13]:  #148 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> NonEmpty a -> NonEmpty a
    """  #151 (line in Coconut source)
    from prelude.Data.List import sortBy as list_sortBy  #152 (line in Coconut source)
    return _coconut_tail_call(fromList, list_sortBy(cmp, toList(ne)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #148 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def sortWith(key: _coconut.typing.Callable[[_coconut_typevar_A_14], T.Any], ne: NonEmpty[_coconut_typevar_A_14]) -> NonEmpty[_coconut_typevar_A_14]:  #156 (line in Coconut source)
    """
    sortWith :: Ord o => (a -> o) -> NonEmpty a -> NonEmpty a
    """  #159 (line in Coconut source)
    return _coconut_tail_call(fromList, sorted(toList(ne), key=key))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortWith)  #156 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #163 (line in Coconut source)

def groupBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_15]) -> T.List[NonEmpty[_coconut_typevar_A_15]]:  #163 (line in Coconut source)
    """
    groupBy :: Foldable f => (a -> a -> Bool) -> f a -> [NonEmpty a]
    """  #166 (line in Coconut source)
    from prelude.Data.List import groupBy as list_groupBy  #167 (line in Coconut source)
    return [fromList(g) for g in list_groupBy(eq, list(xs))]  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #163 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> T.List[NonEmpty[_coconut_typevar_A_16]]:  #171 (line in Coconut source)
    """
    group :: (Foldable f, Eq a) => f a -> [NonEmpty a]
    """  #174 (line in Coconut source)
    return _coconut_tail_call(groupBy, (_coconut.operator.eq), xs)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #171 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def groupWith(key: _coconut.typing.Callable[[_coconut_typevar_A_17], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> T.List[NonEmpty[_coconut_typevar_A_17]]:  #178 (line in Coconut source)
    """
    groupWith :: (Foldable f, Eq b) => (a -> b) -> f a -> [NonEmpty a]
    """  #181 (line in Coconut source)
    return _coconut_tail_call(groupBy, lambda x, y: key(x) == key(y), xs)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith)  #178 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #185 (line in Coconut source)

def groupAllWith(key: _coconut.typing.Callable[[_coconut_typevar_A_18], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.List[NonEmpty[_coconut_typevar_A_18]]:  #185 (line in Coconut source)
    """
    groupAllWith :: Ord b => (a -> b) -> [a] -> [NonEmpty a]
    -- Coconut's collectby, in key order
    """  #189 (line in Coconut source)
    return [fromList(members) for _, members in sorted(collectby(key, xs).items(), key=_coconut.operator.itemgetter((0)))]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith)  #185 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #193 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def zip(ne1: NonEmpty[_coconut_typevar_A_19], ne2: NonEmpty[_coconut_typevar_B_3]) -> NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_19, _coconut_typevar_B_3])]:  #193 (line in Coconut source)
    """
    zip :: NonEmpty a -> NonEmpty b -> NonEmpty (a, b)
    """  #196 (line in Coconut source)
    return _coconut_tail_call(fromList, list(_builtins.zip(toList(ne1), toList(ne2))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #193 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_B_4], _coconut_typevar_C_0], ne1: NonEmpty[_coconut_typevar_A_20], ne2: NonEmpty[_coconut_typevar_B_4]) -> NonEmpty[_coconut_typevar_C_0]:  #200 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> NonEmpty a -> NonEmpty b -> NonEmpty c
    """  #203 (line in Coconut source)
    return _coconut_tail_call(fromList, [func(x, y) for x, y in _builtins.zip(toList(ne1), toList(ne2))])  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #200 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #207 (line in Coconut source)

def unzip(ne: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut_typevar_B_5])]) -> (_coconut.typing.Tuple[NonEmpty[_coconut_typevar_A_21], NonEmpty[_coconut_typevar_B_5]]):  #207 (line in Coconut source)
    """
    unzip :: Functor f => f (a, b) -> (f a, f b)
    """  #210 (line in Coconut source)
    return (NonEmpty(ne.head[0], [x for x, _ in ne.tail]), NonEmpty(ne.head[1], [y for _, y in ne.tail]))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def sconcat(ne: NonEmpty[T.Any]) -> T.Any:  #214 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #217 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: mappend, 2: ne.head}, 3, ())), ne.tail)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #214 (line in Coconut source)


__all__ = ["NonEmpty", "nonEmpty", "fromList", "toList", "head", "tail", "last", "init", "cons", "uncons", "length", "map", "reverse", "sort", "sortBy", "sortWith", "groupBy", "group", "groupWith", "groupAllWith", "zip", "zipWith", "unzip", "sconcat"]  #221 (line in Coconut source)
