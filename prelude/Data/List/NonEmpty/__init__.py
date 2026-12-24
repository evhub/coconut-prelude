#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f7317dd

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #50 (line in Coconut source)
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
    def __fmap__(  #35 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NonEmpty[_coconut_typevar_B_0]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(  #35 (line in Coconut source)
            func(self.head), [func(x) for x in self.tail])  #36 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #39 (line in Coconut source)
        return self.head  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __duplicate__(self) -> NonEmpty[NonEmpty[_coconut_typevar_A_0]]:  #41 (line in Coconut source)
        """The nonempty suffixes (the Comonad instance)."""  #42 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(  #43 (line in Coconut source)
            self, [NonEmpty(x, self.tail[i + 1:]) for i, x in enumerate(self.tail)])  #44 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __pure__(x: T.Any) -> NonEmpty[T.Any]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(x)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], NonEmpty[_coconut_typevar_B_1]]) -> NonEmpty[_coconut_typevar_B_1]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(fromList)([y for x in toList(self) for y in toList(func(x))])  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __mappend__(self, other: NonEmpty[_coconut_typevar_A_0]) -> NonEmpty[_coconut_typevar_A_0]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(  #53 (line in Coconut source)
            self.head, self.tail + toList(other))  #54 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #57 (line in Coconut source)
        from prelude.base.foldable import traverse  #58 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(fromList, traverse(func, toList(self)))  #59 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #61 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :| " + showsPrec(6, self.tail)(""))  #63 (line in Coconut source)

        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 5 else _coconut_where_inner_0) + s  #62 (line in Coconut source)


    def __lt__(self, other: NonEmpty[_coconut_typevar_A_0]) -> bool:  # type: ignore  #65 (line in Coconut source)
        return toList(self) < toList(other)  # type: ignore  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  # type: ignore  #65 (line in Coconut source)

readable_infix_constructors[":|"] = (5, NonEmpty)  # NOQA (registering the constructor with read)  #68 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def nonEmpty(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Maybe[NonEmpty[_coconut_typevar_A_1]]:  #71 (line in Coconut source)
    """
    nonEmpty :: [a] -> Maybe (NonEmpty a)
    """  #74 (line in Coconut source)
    _coconut_where_items_0 = _elements(xs)  #76 (line in Coconut source)


    if _coconut_where_items_0:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonEmpty(_coconut_where_items_0[0], _coconut_where_items_0[1:]))  #75 (line in Coconut source)
    return nothing  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #71 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #79 (line in Coconut source)
    """
    fromList :: [a] -> NonEmpty a
    -- raises ErrorCall on an empty list
    """  #83 (line in Coconut source)
    _coconut_where_items_1 = _elements(xs)  #85 (line in Coconut source)


    if _coconut_where_items_1:  #84 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(_coconut_where_items_1[0], _coconut_where_items_1[1:])  #84 (line in Coconut source)
    return _coconut_tail_call_of(error)("NonEmpty.fromList: empty list")  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #79 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #88 (line in Coconut source)

def toList(ne: NonEmpty[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #88 (line in Coconut source)
    """
    toList :: NonEmpty a -> [a]
    """  #91 (line in Coconut source)
    return [ne.head,] + ne.tail  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #88 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #95 (line in Coconut source)

def _elements(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[_coconut_typevar_A_4]:  #95 (line in Coconut source)
    """The elements of any Foldable."""  #96 (line in Coconut source)
    return list(_toList(xs))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #95 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)

def head(ne: NonEmpty[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #100 (line in Coconut source)
    """
    head :: NonEmpty a -> a
    """  #103 (line in Coconut source)
    return ne.head  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #100 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #107 (line in Coconut source)

def tail(ne: NonEmpty[_coconut_typevar_A_6]) -> T.List[_coconut_typevar_A_6]:  #107 (line in Coconut source)
    """
    tail :: NonEmpty a -> [a]
    """  #110 (line in Coconut source)
    return ne.tail  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #107 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #114 (line in Coconut source)

def last(ne: NonEmpty[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #114 (line in Coconut source)
    """
    last :: NonEmpty a -> a
    """  #117 (line in Coconut source)
    return ne.tail[-1] if ne.tail else ne.head  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #114 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #121 (line in Coconut source)

def init(ne: NonEmpty[_coconut_typevar_A_8]) -> T.List[_coconut_typevar_A_8]:  #121 (line in Coconut source)
    """
    init :: NonEmpty a -> [a]
    """  #124 (line in Coconut source)
    return toList(ne)[:-1]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #121 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def cons(x: _coconut_typevar_A_9, ne: NonEmpty[_coconut_typevar_A_9]) -> NonEmpty[_coconut_typevar_A_9]:  #128 (line in Coconut source)
    """
    (<|) :: a -> NonEmpty a -> NonEmpty a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x, toList(ne))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #128 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #135 (line in Coconut source)

def uncons(ne: NonEmpty[_coconut_typevar_A_10]) -> (_coconut.typing.Tuple[_coconut_typevar_A_10, Maybe[NonEmpty[_coconut_typevar_A_10]]]):  #135 (line in Coconut source)
    """
    uncons :: NonEmpty a -> (a, Maybe (NonEmpty a))
    """  #138 (line in Coconut source)
    return (ne.head, nonEmpty(ne.tail))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #135 (line in Coconut source)


def length(ne: NonEmpty[T.Any]) -> int:  #142 (line in Coconut source)
    """
    length :: NonEmpty a -> Int
    """  #145 (line in Coconut source)
    return 1 + len(ne.tail)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #142 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_2], ne: NonEmpty[_coconut_typevar_A_11]) -> NonEmpty[_coconut_typevar_B_2]:  #149 (line in Coconut source)
    """
    map :: (a -> b) -> NonEmpty a -> NonEmpty b
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(ne.__fmap__)(func)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #149 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def reverse(ne: NonEmpty[_coconut_typevar_A_12]) -> NonEmpty[_coconut_typevar_A_12]:  #156 (line in Coconut source)
    """
    reverse :: NonEmpty a -> NonEmpty a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(toList(ne)[::-1])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #156 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def sort(ne: NonEmpty[_coconut_typevar_A_13]) -> NonEmpty[_coconut_typevar_A_13]:  #163 (line in Coconut source)
    """
    sort :: Ord a => NonEmpty a -> NonEmpty a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne)))  # type: ignore  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #163 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_14, _coconut_typevar_A_14], T.Any], ne: NonEmpty[_coconut_typevar_A_14]) -> NonEmpty[_coconut_typevar_A_14]:  #170 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> NonEmpty a -> NonEmpty a
    """  #173 (line in Coconut source)
    from prelude.Data.List import sortBy as list_sortBy  #174 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list_sortBy(cmp, toList(ne)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #170 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def sortWith(key: _coconut.typing.Callable[[_coconut_typevar_A_15], T.Any], ne: NonEmpty[_coconut_typevar_A_15]) -> NonEmpty[_coconut_typevar_A_15]:  #178 (line in Coconut source)
    """
    sortWith :: Ord o => (a -> o) -> NonEmpty a -> NonEmpty a
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne), key=key))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortWith)  #178 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #185 (line in Coconut source)

def groupBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_A_16], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> T.List[NonEmpty[_coconut_typevar_A_16]]:  #185 (line in Coconut source)
    """
    groupBy :: Foldable f => (a -> a -> Bool) -> f a -> [NonEmpty a]
    """  #188 (line in Coconut source)
    from prelude.Data.List import groupBy as list_groupBy  #189 (line in Coconut source)
    return [fromList(g) for g in list_groupBy(eq, _elements(xs))]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #185 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> T.List[NonEmpty[_coconut_typevar_A_17]]:  #193 (line in Coconut source)
    """
    group :: (Foldable f, Eq a) => f a -> [NonEmpty a]
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #193 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def groupWith(key: _coconut.typing.Callable[[_coconut_typevar_A_18], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.List[NonEmpty[_coconut_typevar_A_18]]:  #200 (line in Coconut source)
    """
    groupWith :: (Foldable f, Eq b) => (a -> b) -> f a -> [NonEmpty a]
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)(lambda x, y: key(x) == key(y), xs)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith)  #200 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #207 (line in Coconut source)

def groupAllWith(key: _coconut.typing.Callable[[_coconut_typevar_A_19], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.List[NonEmpty[_coconut_typevar_A_19]]:  #207 (line in Coconut source)
    """
    groupAllWith :: Ord b => (a -> b) -> [a] -> [NonEmpty a]
    -- Coconut's collectby, in key order
    """  #211 (line in Coconut source)
    return [  #212 (line in Coconut source)
        fromList(members)  #213 (line in Coconut source)
        for _, members in sorted(collectby(key, _elements(xs)).items(), key=_coconut.operator.itemgetter((0)))]  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith)  #207 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def zip(ne1: NonEmpty[_coconut_typevar_A_20], ne2: NonEmpty[_coconut_typevar_B_3]) -> NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_3])]:  #218 (line in Coconut source)
    """
    zip :: NonEmpty a -> NonEmpty b -> NonEmpty (a, b)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list(_builtins.zip(toList(ne1), toList(ne2))))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #218 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #225 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #225 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def zipWith(  #225 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_B_4], _coconut_typevar_C_0],  #226 (line in Coconut source)
    ne1: NonEmpty[_coconut_typevar_A_21],  #227 (line in Coconut source)
    ne2: NonEmpty[_coconut_typevar_B_4]  #228 (line in Coconut source)
    ) -> NonEmpty[_coconut_typevar_C_0]:  #229 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> NonEmpty a -> NonEmpty b -> NonEmpty c
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([func(x, y) for x, y in _builtins.zip(toList(ne1), toList(ne2))])  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #225 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #236 (line in Coconut source)

def unzip(ne: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_B_5])]) -> (_coconut.typing.Tuple[NonEmpty[_coconut_typevar_A_22], NonEmpty[_coconut_typevar_B_5]]):  #236 (line in Coconut source)
    """
    unzip :: Functor f => f (a, b) -> (f a, f b)
    """  #239 (line in Coconut source)
    return (  #240 (line in Coconut source)
        NonEmpty(ne.head[0], [x for x, _ in ne.tail]),  #241 (line in Coconut source)
        NonEmpty(ne.head[1], [y for _, y in ne.tail]))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #236 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def singleton(x: _coconut_typevar_A_23) -> NonEmpty[_coconut_typevar_A_23]:  #246 (line in Coconut source)
    """
    singleton :: a -> NonEmpty a
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #246 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def at(ne: NonEmpty[_coconut_typevar_A_24], n: int) -> _coconut_typevar_A_24:  #253 (line in Coconut source)
    """
    (!!) :: HasCallStack => NonEmpty a -> Int -> a
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(_L.at)(toList(ne), n)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #253 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def append(ne1: NonEmpty[_coconut_typevar_A_25], ne2: NonEmpty[_coconut_typevar_A_25]) -> NonEmpty[_coconut_typevar_A_25]:  #260 (line in Coconut source)
    """
    append :: NonEmpty a -> NonEmpty a -> NonEmpty a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne1.head, ne1.tail + toList(ne2))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #260 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def appendList(ne: NonEmpty[_coconut_typevar_A_26], xs: _coconut.typing.Iterable[_coconut_typevar_A_26]) -> NonEmpty[_coconut_typevar_A_26]:  #267 (line in Coconut source)
    """
    appendList :: NonEmpty a -> [a] -> NonEmpty a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne.head, ne.tail + _elements(xs))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendList)  #267 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def prependList(xs: _coconut.typing.Iterable[_coconut_typevar_A_27], ne: NonEmpty[_coconut_typevar_A_27]) -> NonEmpty[_coconut_typevar_A_27]:  #274 (line in Coconut source)
    """
    prependList :: [a] -> NonEmpty a -> NonEmpty a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_elements(xs) + toList(ne))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependList)  #274 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #281 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_6], (_coconut.typing.Tuple[_coconut_typevar_A_28, Maybe[_coconut_typevar_B_6]])], seed: _coconut_typevar_B_6) -> NonEmpty[_coconut_typevar_A_28]:  #281 (line in Coconut source)
    """
    unfoldr :: (a -> (b, Maybe a)) -> a -> NonEmpty b
    -- func gives an element and maybe the next seed
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.unfoldr(_coconut_partial(fmap, func), Just(seed)))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #281 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_29, ne: NonEmpty[_coconut_typevar_A_29]) -> NonEmpty[_coconut_typevar_A_29]:  #289 (line in Coconut source)
    """
    intersperse :: a -> NonEmpty a -> NonEmpty a
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.intersperse(sep, toList(ne)))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #289 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #296 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_7, _coconut_typevar_A_30], _coconut_typevar_B_7], init: _coconut_typevar_B_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> NonEmpty[_coconut_typevar_B_7]:  #296 (line in Coconut source)
    """
    scanl :: Foldable f => (b -> a -> b) -> b -> f a -> NonEmpty b
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl(func, init, _elements(xs)))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #296 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_B_8], _coconut_typevar_B_8], init: _coconut_typevar_B_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> NonEmpty[_coconut_typevar_B_8]:  #303 (line in Coconut source)
    """
    scanr :: Foldable f => (a -> b -> b) -> b -> f a -> NonEmpty b
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr(func, init, _elements(xs)))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #303 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_32, _coconut_typevar_A_32], _coconut_typevar_A_32], ne: NonEmpty[_coconut_typevar_A_32]) -> NonEmpty[_coconut_typevar_A_32]:  #310 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl1(func, toList(ne)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #310 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_33, _coconut_typevar_A_33], _coconut_typevar_A_33], ne: NonEmpty[_coconut_typevar_A_33]) -> NonEmpty[_coconut_typevar_A_33]:  #317 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr1(func, toList(ne)))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #317 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def transpose(nes: NonEmpty[NonEmpty[_coconut_typevar_A_34]]) -> NonEmpty[NonEmpty[_coconut_typevar_A_34]]:  #324 (line in Coconut source)
    """
    transpose :: NonEmpty (NonEmpty a) -> NonEmpty (NonEmpty a)
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(  #328 (line in Coconut source)
        [fromList(row) for row in _L.transpose([toList(ne) for ne in toList(nes)])])  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #324 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_35]]:  #334 (line in Coconut source)
    """
    inits :: Foldable f => f a -> NonEmpty [a]
    -- starts with []
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.inits(_elements(xs)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #334 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_36]]:  #342 (line in Coconut source)
    """
    tails :: Foldable f => f a -> NonEmpty [a]
    -- ends with []
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.tails(_elements(xs)))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #342 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def inits1(ne: NonEmpty[_coconut_typevar_A_37]) -> NonEmpty[NonEmpty[_coconut_typevar_A_37]]:  #350 (line in Coconut source)
    """
    inits1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.inits(toList(ne))[1:]])  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #350 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def tails1(ne: NonEmpty[_coconut_typevar_A_38]) -> NonEmpty[NonEmpty[_coconut_typevar_A_38]]:  #357 (line in Coconut source)
    """
    tails1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.tails(toList(ne))[:-1]])  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #357 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def insert(x: _coconut_typevar_A_39, xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> NonEmpty[_coconut_typevar_A_39]:  #364 (line in Coconut source)
    """
    insert :: (Foldable f, Ord a) => a -> f a -> NonEmpty a
    -- inserts x before the first element that's greater than it
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.insert(x, _elements(xs)))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #364 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #372 (line in Coconut source)

def take(n: int, ne: NonEmpty[_coconut_typevar_A_40]) -> T.List[_coconut_typevar_A_40]:  #372 (line in Coconut source)
    """
    take :: Int -> NonEmpty a -> [a]
    """  #375 (line in Coconut source)
    return toList(ne)[:max(n, 0)]  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #372 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #379 (line in Coconut source)

def drop(n: int, ne: NonEmpty[_coconut_typevar_A_41]) -> T.List[_coconut_typevar_A_41]:  #379 (line in Coconut source)
    """
    drop :: Int -> NonEmpty a -> [a]
    """  #382 (line in Coconut source)
    return toList(ne)[max(n, 0):]  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #379 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #386 (line in Coconut source)

def splitAt(n: int, ne: NonEmpty[_coconut_typevar_A_42]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_42], T.List[_coconut_typevar_A_42]]):  #386 (line in Coconut source)
    """
    splitAt :: Int -> NonEmpty a -> ([a], [a])
    """  #389 (line in Coconut source)
    return (take(n, ne), drop(n, ne))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #386 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #393 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_43], bool], ne: NonEmpty[_coconut_typevar_A_43]) -> T.List[_coconut_typevar_A_43]:  #393 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #396 (line in Coconut source)
    return (list)(_L.takeWhile(pred, toList(ne)))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #393 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #400 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_44], bool], ne: NonEmpty[_coconut_typevar_A_44]) -> T.List[_coconut_typevar_A_44]:  #400 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #403 (line in Coconut source)
    return (list)(_L.dropWhile(pred, toList(ne)))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #400 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #407 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_45], bool], ne: NonEmpty[_coconut_typevar_A_45]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_45], _coconut.typing.Sequence[_coconut_typevar_A_45]]):  #407 (line in Coconut source)
    """
    span :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(_L.span)(pred, toList(ne))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #407 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_46], bool], ne: NonEmpty[_coconut_typevar_A_46]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_46], _coconut.typing.Sequence[_coconut_typevar_A_46]]):  #414 (line in Coconut source)
    """
    break :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), ne)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #414 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #421 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], ne: NonEmpty[_coconut_typevar_A_47]) -> T.List[_coconut_typevar_A_47]:  #421 (line in Coconut source)
    """
    filter :: (a -> Bool) -> NonEmpty a -> [a]
    """  #424 (line in Coconut source)
    return [x for x in toList(ne) if pred(x)]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #421 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_48], bool], ne: NonEmpty[_coconut_typevar_A_48]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_48], _coconut.typing.Sequence[_coconut_typevar_A_48]]):  #428 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(_L.partition)(pred, toList(ne))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #428 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #435 (line in Coconut source)
def isPrefixOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_49], ne: NonEmpty[_coconut_typevar_A_49]) -> bool:  #435 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> NonEmpty a -> Bool
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(_L.isPrefixOf)(_elements(xs), toList(ne))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #435 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #442 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def nubBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_50, _coconut_typevar_A_50], bool], ne: NonEmpty[_coconut_typevar_A_50]) -> NonEmpty[_coconut_typevar_A_50]:  #442 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty a
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.nubBy(eq, toList(ne)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #442 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def nub(ne: NonEmpty[_coconut_typevar_A_51]) -> NonEmpty[_coconut_typevar_A_51]:  #449 (line in Coconut source)
    """
    nub :: Eq a => NonEmpty a -> NonEmpty a
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), ne)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #449 (line in Coconut source)


_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #456 (line in Coconut source)

@_coconut_tco  #456 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_52], T.Any], ne: NonEmpty[_coconut_typevar_A_52]) -> NonEmpty[_coconut_typevar_A_52]:  #456 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty a
    -- (key is called once per element)
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.sortOn(key, toList(ne)))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #456 (line in Coconut source)


_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def groupBy1(eq: _coconut.typing.Callable[[_coconut_typevar_A_53, _coconut_typevar_A_53], bool], ne: NonEmpty[_coconut_typevar_A_53]) -> NonEmpty[NonEmpty[_coconut_typevar_A_53]]:  #464 (line in Coconut source)
    """
    groupBy1 :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupBy(eq, toList(ne)))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy1)  #464 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #471 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def group1(ne: NonEmpty[_coconut_typevar_A_54]) -> NonEmpty[NonEmpty[_coconut_typevar_A_54]]:  #471 (line in Coconut source)
    """
    group1 :: Eq a => NonEmpty a -> NonEmpty (NonEmpty a)
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(groupBy1)((_coconut.operator.eq), ne)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group1)  #471 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def groupWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_55], T.Any], ne: NonEmpty[_coconut_typevar_A_55]) -> NonEmpty[NonEmpty[_coconut_typevar_A_55]]:  #478 (line in Coconut source)
    """
    groupWith1 :: Eq b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupWith(key, toList(ne)))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith1)  #478 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #485 (line in Coconut source)

@_coconut_tco  #485 (line in Coconut source)
def groupAllWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_56], T.Any], ne: NonEmpty[_coconut_typevar_A_56]) -> NonEmpty[NonEmpty[_coconut_typevar_A_56]]:  #485 (line in Coconut source)
    """
    groupAllWith1 :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupAllWith(key, toList(ne)))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith1)  #485 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #492 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_57]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_57]]:  #492 (line in Coconut source)
    """
    permutations :: [a] -> NonEmpty [a]
    -- in Data.List's order, starting with xs itself
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.permutations(_elements(xs)))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #492 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #500 (line in Coconut source)

@_coconut_tco  #500 (line in Coconut source)
def permutations1(ne: NonEmpty[_coconut_typevar_A_58]) -> NonEmpty[NonEmpty[_coconut_typevar_A_58]]:  #500 (line in Coconut source)
    """
    permutations1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.permutations(toList(ne))])  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations1)  #500 (line in Coconut source)


def xor(ne: NonEmpty[bool]) -> bool:  #507 (line in Coconut source)
    """
    xor :: NonEmpty Bool -> Bool
    -- whether an odd number of the elements are True
    """  #511 (line in Coconut source)
    return (reduce)((_coconut.operator.ne), toList(ne))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #507 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def some1(v: T.Any) -> T.Any:  #515 (line in Coconut source)
    """
    some1 :: Alternative f => f a -> f (NonEmpty a)
    """  #518 (line in Coconut source)
    from prelude.Control.Applicative import some  #519 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, some(v))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some1)  #515 (line in Coconut source)


def sconcat(ne: NonEmpty[T.Any]) -> T.Any:  #523 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #526 (line in Coconut source)
    return (reduce)(mappend, ne.tail, ne.head)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #523 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def compareLength(ne: NonEmpty[T.Any], n: int) -> T.Any:  #530 (line in Coconut source)
    """
    compareLength :: NonEmpty a -> Int -> Ordering
    -- only looks at as much of ne as it has to
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(_L.compareLength)(ne.tail, n - 1)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #530 (line in Coconut source)


__all__ = [  #538 (line in Coconut source)
    "NonEmpty",  #539 (line in Coconut source)
    "nonEmpty",  #540 (line in Coconut source)
    "fromList",  #541 (line in Coconut source)
    "toList",  #542 (line in Coconut source)
    "head",  #543 (line in Coconut source)
    "tail",  #544 (line in Coconut source)
    "last",  #545 (line in Coconut source)
    "init",  #546 (line in Coconut source)
    "cons",  #547 (line in Coconut source)
    "uncons",  #548 (line in Coconut source)
    "length",  #549 (line in Coconut source)
    "map",  #550 (line in Coconut source)
    "reverse",  #551 (line in Coconut source)
    "sort",  #552 (line in Coconut source)
    "sortBy",  #553 (line in Coconut source)
    "sortWith",  #554 (line in Coconut source)
    "groupBy",  #555 (line in Coconut source)
    "group",  #556 (line in Coconut source)
    "groupWith",  #557 (line in Coconut source)
    "groupAllWith",  #558 (line in Coconut source)
    "zip",  #559 (line in Coconut source)
    "zipWith",  #560 (line in Coconut source)
    "unzip",  #561 (line in Coconut source)
    "sconcat",  #562 (line in Coconut source)
    "singleton",  #563 (line in Coconut source)
    "at",  #564 (line in Coconut source)
    "append",  #565 (line in Coconut source)
    "appendList",  #566 (line in Coconut source)
    "prependList",  #567 (line in Coconut source)
    "unfoldr",  #568 (line in Coconut source)
    "intersperse",  #569 (line in Coconut source)
    "scanl",  #570 (line in Coconut source)
    "scanr",  #571 (line in Coconut source)
    "scanl1",  #572 (line in Coconut source)
    "scanr1",  #573 (line in Coconut source)
    "transpose",  #574 (line in Coconut source)
    "inits",  #575 (line in Coconut source)
    "tails",  #576 (line in Coconut source)
    "inits1",  #577 (line in Coconut source)
    "tails1",  #578 (line in Coconut source)
    "insert",  #579 (line in Coconut source)
    "take",  #580 (line in Coconut source)
    "drop",  #581 (line in Coconut source)
    "splitAt",  #582 (line in Coconut source)
    "takeWhile",  #583 (line in Coconut source)
    "dropWhile",  #584 (line in Coconut source)
    "span",  #585 (line in Coconut source)
    "break_",  #586 (line in Coconut source)
    "filter",  #587 (line in Coconut source)
    "partition",  #588 (line in Coconut source)
    "isPrefixOf",  #589 (line in Coconut source)
    "nubBy",  #590 (line in Coconut source)
    "nub",  #591 (line in Coconut source)
    "sortOn",  #592 (line in Coconut source)
    "groupBy1",  #593 (line in Coconut source)
    "group1",  #594 (line in Coconut source)
    "groupWith1",  #595 (line in Coconut source)
    "groupAllWith1",  #596 (line in Coconut source)
    "permutations",  #597 (line in Coconut source)
    "permutations1",  #598 (line in Coconut source)
    "xor",  #599 (line in Coconut source)
    "some1",  #600 (line in Coconut source)
    "compareLength"]  #601 (line in Coconut source)
