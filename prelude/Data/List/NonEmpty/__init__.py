#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe609a3f3

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.foldable import toList as _toList  #17 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)
from prelude.util import readable_infix_constructors  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #23 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_0', tail: 'T.List[_coconut_typevar_A_0]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def tail(self) -> 'T.List[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.typing.NamedTuple("NonEmpty", [("head", '_coconut_typevar_A_0'), ("tail", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
@derive_data_methods  #22 (line in Coconut source)
class NonEmpty(_coconut_data_fields_NonEmpty[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data NonEmpty a = a :| [a]
    -- NonEmpty(x, xs) is a two-field data type (so list(ne) is (head,
    --  tail)); use toList(ne) or the Foldable functions to get the elements
    """  #28 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        head: _coconut_typevar_A_0  #23 (line in Coconut source)
        tail: T.List[_coconut_typevar_A_0]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __new__(cls, head: _coconut_typevar_A_0, tail: _coconut.typing.Iterable[_coconut_typevar_A_0]=()) -> NonEmpty[_coconut_typevar_A_0]:  #30 (line in Coconut source)
        return makedata(cls, head, list(tail))  # type: ignore  #31 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #33 (line in Coconut source)
        return [self.head,] + self.tail  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NonEmpty[_coconut_typevar_B_0]:  #35 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(func(self.head), [func(x) for x in self.tail])  #35 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #37 (line in Coconut source)
        return self.head  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __duplicate__(self) -> NonEmpty[NonEmpty[_coconut_typevar_A_0]]:  #39 (line in Coconut source)
        """The nonempty suffixes (the Comonad instance)."""  #40 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(self, [NonEmpty(x, self.tail[i + 1:]) for i, x in enumerate(self.tail)])  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __pure__(x: T.Any) -> NonEmpty[T.Any]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(x)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], NonEmpty[_coconut_typevar_B_1]]) -> NonEmpty[_coconut_typevar_B_1]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(fromList)([y for x in toList(self) for y in toList(func(x))])  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __mappend__(self, other: NonEmpty[_coconut_typevar_A_0]) -> NonEmpty[_coconut_typevar_A_0]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(self.head, self.tail + toList(other))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #51 (line in Coconut source)
        from prelude.base.foldable import traverse  #52 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(fromList, traverse(func, toList(self)))  #53 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #55 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :| " + showsPrec(6, self.tail)(""))  #57 (line in Coconut source)

        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 5 else _coconut_where_inner_0) + s  #56 (line in Coconut source)


    def __lt__(self, other: NonEmpty[_coconut_typevar_A_0]) -> bool:  # type: ignore  #59 (line in Coconut source)
        return toList(self) < toList(other)  # type: ignore  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  # type: ignore  #59 (line in Coconut source)

readable_infix_constructors[":|"] = (5, NonEmpty)  # NOQA (registering the constructor with read)  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def nonEmpty(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Maybe[NonEmpty[_coconut_typevar_A_1]]:  #65 (line in Coconut source)
    """
    nonEmpty :: [a] -> Maybe (NonEmpty a)
    """  #68 (line in Coconut source)
    _coconut_where_items_0 = _elements(xs)  #70 (line in Coconut source)


    if _coconut_where_items_0:  #69 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonEmpty(_coconut_where_items_0[0], _coconut_where_items_0[1:]))  #69 (line in Coconut source)
    return nothing  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #65 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #73 (line in Coconut source)
    """
    fromList :: [a] -> NonEmpty a
    -- raises ErrorCall on an empty list
    """  #77 (line in Coconut source)
    _coconut_where_items_1 = _elements(xs)  #79 (line in Coconut source)


    if _coconut_where_items_1:  #78 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(_coconut_where_items_1[0], _coconut_where_items_1[1:])  #78 (line in Coconut source)
    return _coconut_tail_call_of(error)("NonEmpty.fromList: empty list")  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #73 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

def toList(ne: NonEmpty[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #82 (line in Coconut source)
    """
    toList :: NonEmpty a -> [a]
    """  #85 (line in Coconut source)
    return [ne.head,] + ne.tail  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #82 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #89 (line in Coconut source)

def _elements(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[_coconut_typevar_A_4]:  #89 (line in Coconut source)
    """The elements of any Foldable."""  #90 (line in Coconut source)
    return list(_toList(xs))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #89 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #94 (line in Coconut source)

def head(ne: NonEmpty[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #94 (line in Coconut source)
    """
    head :: NonEmpty a -> a
    """  #97 (line in Coconut source)
    return ne.head  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #94 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #101 (line in Coconut source)

def tail(ne: NonEmpty[_coconut_typevar_A_6]) -> T.List[_coconut_typevar_A_6]:  #101 (line in Coconut source)
    """
    tail :: NonEmpty a -> [a]
    """  #104 (line in Coconut source)
    return ne.tail  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #101 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #108 (line in Coconut source)

def last(ne: NonEmpty[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #108 (line in Coconut source)
    """
    last :: NonEmpty a -> a
    """  #111 (line in Coconut source)
    return ne.tail[-1] if ne.tail else ne.head  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #108 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #115 (line in Coconut source)

def init(ne: NonEmpty[_coconut_typevar_A_8]) -> T.List[_coconut_typevar_A_8]:  #115 (line in Coconut source)
    """
    init :: NonEmpty a -> [a]
    """  #118 (line in Coconut source)
    return toList(ne)[:-1]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #115 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def cons(x: _coconut_typevar_A_9, ne: NonEmpty[_coconut_typevar_A_9]) -> NonEmpty[_coconut_typevar_A_9]:  #122 (line in Coconut source)
    """
    (<|) :: a -> NonEmpty a -> NonEmpty a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x, toList(ne))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #122 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #129 (line in Coconut source)

def uncons(ne: NonEmpty[_coconut_typevar_A_10]) -> (_coconut.typing.Tuple[_coconut_typevar_A_10, Maybe[NonEmpty[_coconut_typevar_A_10]]]):  #129 (line in Coconut source)
    """
    uncons :: NonEmpty a -> (a, Maybe (NonEmpty a))
    """  #132 (line in Coconut source)
    return (ne.head, nonEmpty(ne.tail))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #129 (line in Coconut source)


def length(ne: NonEmpty[T.Any]) -> int:  #136 (line in Coconut source)
    """
    length :: NonEmpty a -> Int
    """  #139 (line in Coconut source)
    return 1 + len(ne.tail)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #136 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_2], ne: NonEmpty[_coconut_typevar_A_11]) -> NonEmpty[_coconut_typevar_B_2]:  #143 (line in Coconut source)
    """
    map :: (a -> b) -> NonEmpty a -> NonEmpty b
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(ne.__fmap__)(func)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #143 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def reverse(ne: NonEmpty[_coconut_typevar_A_12]) -> NonEmpty[_coconut_typevar_A_12]:  #150 (line in Coconut source)
    """
    reverse :: NonEmpty a -> NonEmpty a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(toList(ne)[::-1])  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #150 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def sort(ne: NonEmpty[_coconut_typevar_A_13]) -> NonEmpty[_coconut_typevar_A_13]:  #157 (line in Coconut source)
    """
    sort :: Ord a => NonEmpty a -> NonEmpty a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne)))  # type: ignore  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #157 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_14, _coconut_typevar_A_14], T.Any], ne: NonEmpty[_coconut_typevar_A_14]) -> NonEmpty[_coconut_typevar_A_14]:  #164 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> NonEmpty a -> NonEmpty a
    """  #167 (line in Coconut source)
    from prelude.Data.List import sortBy as list_sortBy  #168 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list_sortBy(cmp, toList(ne)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #164 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def sortWith(key: _coconut.typing.Callable[[_coconut_typevar_A_15], T.Any], ne: NonEmpty[_coconut_typevar_A_15]) -> NonEmpty[_coconut_typevar_A_15]:  #172 (line in Coconut source)
    """
    sortWith :: Ord o => (a -> o) -> NonEmpty a -> NonEmpty a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne), key=key))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortWith)  #172 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #179 (line in Coconut source)

def groupBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_A_16], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> T.List[NonEmpty[_coconut_typevar_A_16]]:  #179 (line in Coconut source)
    """
    groupBy :: Foldable f => (a -> a -> Bool) -> f a -> [NonEmpty a]
    """  #182 (line in Coconut source)
    from prelude.Data.List import groupBy as list_groupBy  #183 (line in Coconut source)
    return [fromList(g) for g in list_groupBy(eq, _elements(xs))]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #179 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> T.List[NonEmpty[_coconut_typevar_A_17]]:  #187 (line in Coconut source)
    """
    group :: (Foldable f, Eq a) => f a -> [NonEmpty a]
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #187 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def groupWith(key: _coconut.typing.Callable[[_coconut_typevar_A_18], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.List[NonEmpty[_coconut_typevar_A_18]]:  #194 (line in Coconut source)
    """
    groupWith :: (Foldable f, Eq b) => (a -> b) -> f a -> [NonEmpty a]
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)(lambda x, y: key(x) == key(y), xs)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith)  #194 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #201 (line in Coconut source)

def groupAllWith(key: _coconut.typing.Callable[[_coconut_typevar_A_19], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.List[NonEmpty[_coconut_typevar_A_19]]:  #201 (line in Coconut source)
    """
    groupAllWith :: Ord b => (a -> b) -> [a] -> [NonEmpty a]
    -- Coconut's collectby, in key order
    """  #205 (line in Coconut source)
    return [fromList(members) for _, members in sorted(collectby(key, _elements(xs)).items(), key=_coconut.operator.itemgetter((0)))]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith)  #201 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def zip(ne1: NonEmpty[_coconut_typevar_A_20], ne2: NonEmpty[_coconut_typevar_B_3]) -> NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_3])]:  #209 (line in Coconut source)
    """
    zip :: NonEmpty a -> NonEmpty b -> NonEmpty (a, b)
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list(_builtins.zip(toList(ne1), toList(ne2))))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #209 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_B_4], _coconut_typevar_C_0], ne1: NonEmpty[_coconut_typevar_A_21], ne2: NonEmpty[_coconut_typevar_B_4]) -> NonEmpty[_coconut_typevar_C_0]:  #216 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> NonEmpty a -> NonEmpty b -> NonEmpty c
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([func(x, y) for x, y in _builtins.zip(toList(ne1), toList(ne2))])  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #216 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #223 (line in Coconut source)

def unzip(ne: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_B_5])]) -> (_coconut.typing.Tuple[NonEmpty[_coconut_typevar_A_22], NonEmpty[_coconut_typevar_B_5]]):  #223 (line in Coconut source)
    """
    unzip :: Functor f => f (a, b) -> (f a, f b)
    """  #226 (line in Coconut source)
    return (NonEmpty(ne.head[0], [x for x, _ in ne.tail]), NonEmpty(ne.head[1], [y for _, y in ne.tail]))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #223 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def singleton(x: _coconut_typevar_A_23) -> NonEmpty[_coconut_typevar_A_23]:  #230 (line in Coconut source)
    """
    singleton :: a -> NonEmpty a
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #230 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def at(ne: NonEmpty[_coconut_typevar_A_24], n: int) -> _coconut_typevar_A_24:  #237 (line in Coconut source)
    """
    (!!) :: HasCallStack => NonEmpty a -> Int -> a
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_L.at)(toList(ne), n)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #237 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def append(ne1: NonEmpty[_coconut_typevar_A_25], ne2: NonEmpty[_coconut_typevar_A_25]) -> NonEmpty[_coconut_typevar_A_25]:  #244 (line in Coconut source)
    """
    append :: NonEmpty a -> NonEmpty a -> NonEmpty a
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne1.head, ne1.tail + toList(ne2))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #244 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def appendList(ne: NonEmpty[_coconut_typevar_A_26], xs: _coconut.typing.Iterable[_coconut_typevar_A_26]) -> NonEmpty[_coconut_typevar_A_26]:  #251 (line in Coconut source)
    """
    appendList :: NonEmpty a -> [a] -> NonEmpty a
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne.head, ne.tail + _elements(xs))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendList)  #251 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def prependList(xs: _coconut.typing.Iterable[_coconut_typevar_A_27], ne: NonEmpty[_coconut_typevar_A_27]) -> NonEmpty[_coconut_typevar_A_27]:  #258 (line in Coconut source)
    """
    prependList :: [a] -> NonEmpty a -> NonEmpty a
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_elements(xs) + toList(ne))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependList)  #258 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_6], (_coconut.typing.Tuple[_coconut_typevar_A_28, Maybe[_coconut_typevar_B_6]])], seed: _coconut_typevar_B_6) -> NonEmpty[_coconut_typevar_A_28]:  #265 (line in Coconut source)
    """
    unfoldr :: (a -> (b, Maybe a)) -> a -> NonEmpty b
    -- func gives an element and maybe the next seed
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.unfoldr(_coconut_partial(fmap, func), Just(seed)))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #265 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_29, ne: NonEmpty[_coconut_typevar_A_29]) -> NonEmpty[_coconut_typevar_A_29]:  #273 (line in Coconut source)
    """
    intersperse :: a -> NonEmpty a -> NonEmpty a
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.intersperse(sep, toList(ne)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #273 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #280 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_7, _coconut_typevar_A_30], _coconut_typevar_B_7], init: _coconut_typevar_B_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> NonEmpty[_coconut_typevar_B_7]:  #280 (line in Coconut source)
    """
    scanl :: Foldable f => (b -> a -> b) -> b -> f a -> NonEmpty b
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl(func, init, _elements(xs)))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #280 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_B_8], _coconut_typevar_B_8], init: _coconut_typevar_B_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> NonEmpty[_coconut_typevar_B_8]:  #287 (line in Coconut source)
    """
    scanr :: Foldable f => (a -> b -> b) -> b -> f a -> NonEmpty b
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr(func, init, _elements(xs)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #287 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_32, _coconut_typevar_A_32], _coconut_typevar_A_32], ne: NonEmpty[_coconut_typevar_A_32]) -> NonEmpty[_coconut_typevar_A_32]:  #294 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl1(func, toList(ne)))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #294 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_33, _coconut_typevar_A_33], _coconut_typevar_A_33], ne: NonEmpty[_coconut_typevar_A_33]) -> NonEmpty[_coconut_typevar_A_33]:  #301 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr1(func, toList(ne)))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #301 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #308 (line in Coconut source)
def transpose(nes: NonEmpty[NonEmpty[_coconut_typevar_A_34]]) -> NonEmpty[NonEmpty[_coconut_typevar_A_34]]:  #308 (line in Coconut source)
    """
    transpose :: NonEmpty (NonEmpty a) -> NonEmpty (NonEmpty a)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(row) for row in _L.transpose([toList(ne) for ne in toList(nes)])])  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #308 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_35]]:  #315 (line in Coconut source)
    """
    inits :: Foldable f => f a -> NonEmpty [a]
    -- starts with []
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.inits(_elements(xs)))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #315 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_36]]:  #323 (line in Coconut source)
    """
    tails :: Foldable f => f a -> NonEmpty [a]
    -- ends with []
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.tails(_elements(xs)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #323 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def inits1(ne: NonEmpty[_coconut_typevar_A_37]) -> NonEmpty[NonEmpty[_coconut_typevar_A_37]]:  #331 (line in Coconut source)
    """
    inits1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.inits(toList(ne))[1:]])  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #331 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def tails1(ne: NonEmpty[_coconut_typevar_A_38]) -> NonEmpty[NonEmpty[_coconut_typevar_A_38]]:  #338 (line in Coconut source)
    """
    tails1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.tails(toList(ne))[:-1]])  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #338 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def insert(x: _coconut_typevar_A_39, xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> NonEmpty[_coconut_typevar_A_39]:  #345 (line in Coconut source)
    """
    insert :: (Foldable f, Ord a) => a -> f a -> NonEmpty a
    -- inserts x before the first element that's greater than it
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.insert(x, _elements(xs)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #345 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #353 (line in Coconut source)

def take(n: int, ne: NonEmpty[_coconut_typevar_A_40]) -> T.List[_coconut_typevar_A_40]:  #353 (line in Coconut source)
    """
    take :: Int -> NonEmpty a -> [a]
    """  #356 (line in Coconut source)
    return toList(ne)[:max(n, 0)]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #353 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #360 (line in Coconut source)

def drop(n: int, ne: NonEmpty[_coconut_typevar_A_41]) -> T.List[_coconut_typevar_A_41]:  #360 (line in Coconut source)
    """
    drop :: Int -> NonEmpty a -> [a]
    """  #363 (line in Coconut source)
    return toList(ne)[max(n, 0):]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #360 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #367 (line in Coconut source)

def splitAt(n: int, ne: NonEmpty[_coconut_typevar_A_42]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_42], T.List[_coconut_typevar_A_42]]):  #367 (line in Coconut source)
    """
    splitAt :: Int -> NonEmpty a -> ([a], [a])
    """  #370 (line in Coconut source)
    return (take(n, ne), drop(n, ne))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #367 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #374 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_43], bool], ne: NonEmpty[_coconut_typevar_A_43]) -> T.List[_coconut_typevar_A_43]:  #374 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #377 (line in Coconut source)
    return (list)(_L.takeWhile(pred, toList(ne)))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #374 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #381 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_44], bool], ne: NonEmpty[_coconut_typevar_A_44]) -> T.List[_coconut_typevar_A_44]:  #381 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #384 (line in Coconut source)
    return (list)(_L.dropWhile(pred, toList(ne)))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #381 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_45], bool], ne: NonEmpty[_coconut_typevar_A_45]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_45], _coconut.typing.Sequence[_coconut_typevar_A_45]]):  #388 (line in Coconut source)
    """
    span :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(_L.span)(pred, toList(ne))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #388 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #395 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_46], bool], ne: NonEmpty[_coconut_typevar_A_46]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_46], _coconut.typing.Sequence[_coconut_typevar_A_46]]):  #395 (line in Coconut source)
    """
    break :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), ne)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #395 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #402 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], ne: NonEmpty[_coconut_typevar_A_47]) -> T.List[_coconut_typevar_A_47]:  #402 (line in Coconut source)
    """
    filter :: (a -> Bool) -> NonEmpty a -> [a]
    """  #405 (line in Coconut source)
    return [x for x in toList(ne) if pred(x)]  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #402 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_48], bool], ne: NonEmpty[_coconut_typevar_A_48]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_48], _coconut.typing.Sequence[_coconut_typevar_A_48]]):  #409 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(_L.partition)(pred, toList(ne))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #409 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def isPrefixOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_49], ne: NonEmpty[_coconut_typevar_A_49]) -> bool:  #416 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> NonEmpty a -> Bool
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(_L.isPrefixOf)(_elements(xs), toList(ne))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #416 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #423 (line in Coconut source)

@_coconut_tco  #423 (line in Coconut source)
def nubBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_50, _coconut_typevar_A_50], bool], ne: NonEmpty[_coconut_typevar_A_50]) -> NonEmpty[_coconut_typevar_A_50]:  #423 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty a
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.nubBy(eq, toList(ne)))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #423 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #430 (line in Coconut source)

@_coconut_tco  #430 (line in Coconut source)
def nub(ne: NonEmpty[_coconut_typevar_A_51]) -> NonEmpty[_coconut_typevar_A_51]:  #430 (line in Coconut source)
    """
    nub :: Eq a => NonEmpty a -> NonEmpty a
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), ne)  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #430 (line in Coconut source)


_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #437 (line in Coconut source)

@_coconut_tco  #437 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_52], T.Any], ne: NonEmpty[_coconut_typevar_A_52]) -> NonEmpty[_coconut_typevar_A_52]:  #437 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty a
    -- (key is called once per element)
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.sortOn(key, toList(ne)))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #437 (line in Coconut source)


_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #445 (line in Coconut source)

@_coconut_tco  #445 (line in Coconut source)
def groupBy1(eq: _coconut.typing.Callable[[_coconut_typevar_A_53, _coconut_typevar_A_53], bool], ne: NonEmpty[_coconut_typevar_A_53]) -> NonEmpty[NonEmpty[_coconut_typevar_A_53]]:  #445 (line in Coconut source)
    """
    groupBy1 :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupBy(eq, toList(ne)))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy1)  #445 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #452 (line in Coconut source)
def group1(ne: NonEmpty[_coconut_typevar_A_54]) -> NonEmpty[NonEmpty[_coconut_typevar_A_54]]:  #452 (line in Coconut source)
    """
    group1 :: Eq a => NonEmpty a -> NonEmpty (NonEmpty a)
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(groupBy1)((_coconut.operator.eq), ne)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group1)  #452 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def groupWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_55], T.Any], ne: NonEmpty[_coconut_typevar_A_55]) -> NonEmpty[NonEmpty[_coconut_typevar_A_55]]:  #459 (line in Coconut source)
    """
    groupWith1 :: Eq b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupWith(key, toList(ne)))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith1)  #459 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #466 (line in Coconut source)

@_coconut_tco  #466 (line in Coconut source)
def groupAllWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_56], T.Any], ne: NonEmpty[_coconut_typevar_A_56]) -> NonEmpty[NonEmpty[_coconut_typevar_A_56]]:  #466 (line in Coconut source)
    """
    groupAllWith1 :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupAllWith(key, toList(ne)))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith1)  #466 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_57]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_57]]:  #473 (line in Coconut source)
    """
    permutations :: [a] -> NonEmpty [a]
    -- in Data.List's order, starting with xs itself
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.permutations(_elements(xs)))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #473 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def permutations1(ne: NonEmpty[_coconut_typevar_A_58]) -> NonEmpty[NonEmpty[_coconut_typevar_A_58]]:  #481 (line in Coconut source)
    """
    permutations1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.permutations(toList(ne))])  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations1)  #481 (line in Coconut source)


def xor(ne: NonEmpty[bool]) -> bool:  #488 (line in Coconut source)
    """
    xor :: NonEmpty Bool -> Bool
    -- whether an odd number of the elements are True
    """  #492 (line in Coconut source)
    return (reduce)((_coconut.operator.ne), toList(ne))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #488 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def some1(v: T.Any) -> T.Any:  #496 (line in Coconut source)
    """
    some1 :: Alternative f => f a -> f (NonEmpty a)
    """  #499 (line in Coconut source)
    from prelude.Control.Applicative import some  #500 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, some(v))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some1)  #496 (line in Coconut source)


def sconcat(ne: NonEmpty[T.Any]) -> T.Any:  #504 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #507 (line in Coconut source)
    return (reduce)(mappend, ne.tail, ne.head)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def compareLength(ne: NonEmpty[T.Any], n: int) -> T.Any:  #511 (line in Coconut source)
    """
    compareLength :: NonEmpty a -> Int -> Ordering
    -- only looks at as much of ne as it has to
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(_L.compareLength)(ne.tail, n - 1)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #511 (line in Coconut source)


__all__ = [  #519 (line in Coconut source)
    "NonEmpty",  #520 (line in Coconut source)
    "nonEmpty",  #521 (line in Coconut source)
    "fromList",  #522 (line in Coconut source)
    "toList",  #523 (line in Coconut source)
    "head",  #524 (line in Coconut source)
    "tail",  #525 (line in Coconut source)
    "last",  #526 (line in Coconut source)
    "init",  #527 (line in Coconut source)
    "cons",  #528 (line in Coconut source)
    "uncons",  #529 (line in Coconut source)
    "length",  #530 (line in Coconut source)
    "map",  #531 (line in Coconut source)
    "reverse",  #532 (line in Coconut source)
    "sort",  #533 (line in Coconut source)
    "sortBy",  #534 (line in Coconut source)
    "sortWith",  #535 (line in Coconut source)
    "groupBy",  #536 (line in Coconut source)
    "group",  #537 (line in Coconut source)
    "groupWith",  #538 (line in Coconut source)
    "groupAllWith",  #539 (line in Coconut source)
    "zip",  #540 (line in Coconut source)
    "zipWith",  #541 (line in Coconut source)
    "unzip",  #542 (line in Coconut source)
    "sconcat",  #543 (line in Coconut source)
    "singleton",  #544 (line in Coconut source)
    "at",  #545 (line in Coconut source)
    "append",  #546 (line in Coconut source)
    "appendList",  #547 (line in Coconut source)
    "prependList",  #548 (line in Coconut source)
    "unfoldr",  #549 (line in Coconut source)
    "intersperse",  #550 (line in Coconut source)
    "scanl",  #551 (line in Coconut source)
    "scanr",  #552 (line in Coconut source)
    "scanl1",  #553 (line in Coconut source)
    "scanr1",  #554 (line in Coconut source)
    "transpose",  #555 (line in Coconut source)
    "inits",  #556 (line in Coconut source)
    "tails",  #557 (line in Coconut source)
    "inits1",  #558 (line in Coconut source)
    "tails1",  #559 (line in Coconut source)
    "insert",  #560 (line in Coconut source)
    "take",  #561 (line in Coconut source)
    "drop",  #562 (line in Coconut source)
    "splitAt",  #563 (line in Coconut source)
    "takeWhile",  #564 (line in Coconut source)
    "dropWhile",  #565 (line in Coconut source)
    "span",  #566 (line in Coconut source)
    "break_",  #567 (line in Coconut source)
    "filter",  #568 (line in Coconut source)
    "partition",  #569 (line in Coconut source)
    "isPrefixOf",  #570 (line in Coconut source)
    "nubBy",  #571 (line in Coconut source)
    "nub",  #572 (line in Coconut source)
    "sortOn",  #573 (line in Coconut source)
    "groupBy1",  #574 (line in Coconut source)
    "group1",  #575 (line in Coconut source)
    "groupWith1",  #576 (line in Coconut source)
    "groupAllWith1",  #577 (line in Coconut source)
    "permutations",  #578 (line in Coconut source)
    "permutations1",  #579 (line in Coconut source)
    "xor",  #580 (line in Coconut source)
    "some1",  #581 (line in Coconut source)
    "compareLength"]  #582 (line in Coconut source)
