#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2cbe9d30

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Data/CircularList.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.CircularList (the data-clist package): lists whose end is joined to
their start, with one element in focus.

    fromList([1, 2, 3]) |> rotR |> toList == [2, 3, 1]

It's kept as the elements in order from the one in focus, going right.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.foldable import traverse  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_CList(_coconut.typing.Tuple['T.Tuple[_coconut_typevar_A_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('items',)  #18 (line in Coconut source)
        def __new__(cls, items: 'T.Tuple[_coconut_typevar_A_0, ...]'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def items(self) -> 'T.Tuple[_coconut_typevar_A_0, ...]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_CList(_coconut.NamedTuple("CList", [("items", 'T.Tuple[_coconut_typevar_A_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class CList(_coconut_data_fields_CList[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    data CList a; instance Functor, Foldable, Traversable, Eq CList -- which are equal if one can be turned into the other
    """  #21 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('items',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        items: T.Tuple[_coconut_typevar_A_0, ...]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    def __repr__(self) -> str:  #23 (line in Coconut source)
        return f"fromList({list(self.items)!r})"  #23 (line in Coconut source)


    @staticmethod  #25 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> CList[T.Any]:  #26 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __showsPrec__(self, prec: int) -> _coconut.typing.Callable[[str], str]:  #28 (line in Coconut source)
        _coconut_where_text_0 = "fromList " + show(list(self.items))  #30 (line in Coconut source)

        return _coconut_tail_call_of(((lambda shown: lambda rest: shown + rest)))((f"({_coconut_where_text_0})" if prec > 10 else _coconut_where_text_0))  #29 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #32 (line in Coconut source)
        return (isinstance)(other, CList) and (  #32 (line in Coconut source)
            self.items == other.items  #33 (line in Coconut source)
            or any((self.items == turned for turned in _turned(other.items))))  #34 (line in Coconut source)


    def __hash__(self) -> int:  #37 (line in Coconut source)
        return hash(frozenset(self.items))  #37 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> CList[_coconut_typevar_B_0]:  #39 (line in Coconut source)
        return CList(tuple(map(func, self.items)))  #39 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #41 (line in Coconut source)
        return self.items  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  #43 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(CList, traverse(func, self.items))  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #43 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #48 (line in Coconut source)

def _turned(items: T.Tuple[_coconut_typevar_A_1, ...]) -> T.List[T.Tuple[_coconut_typevar_A_1, ...]]:  #48 (line in Coconut source)
    return [items[n:] + items[:n] for n in range(len(items))]  #49 (line in Coconut source)


#: empty :: CList a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turned)  #48 (line in Coconut source)


empty: CList[T.Any] = CList(())  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #56 (line in Coconut source)

def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> CList[_coconut_typevar_A_2]:  #56 (line in Coconut source)
    """fromList :: [a] -> CList a -- the first is in focus"""  #57 (line in Coconut source)
    return CList(tuple(xs))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #56 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #61 (line in Coconut source)

def singleton(x: _coconut_typevar_A_3) -> CList[_coconut_typevar_A_3]:  #61 (line in Coconut source)
    """singleton :: a -> CList a"""  #62 (line in Coconut source)
    return CList((x,))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #61 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #66 (line in Coconut source)

def update(x: _coconut_typevar_A_4, xs: CList[_coconut_typevar_A_4]) -> CList[_coconut_typevar_A_4]:  #66 (line in Coconut source)
    """update :: a -> CList a -> CList a -- what's in focus"""  #67 (line in Coconut source)
    return CList((x, *xs.items[1:]))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #66 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #71 (line in Coconut source)

def reverseDirection(xs: CList[_coconut_typevar_A_5]) -> CList[_coconut_typevar_A_5]:  #71 (line in Coconut source)
    """reverseDirection :: CList a -> CList a"""  #72 (line in Coconut source)
    return CList(tuple(leftElements(xs)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseDirection)  #71 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #76 (line in Coconut source)

def leftElements(xs: CList[_coconut_typevar_A_6]) -> T.List[_coconut_typevar_A_6]:  #76 (line in Coconut source)
    """leftElements :: CList a -> [a] -- from the one in focus, going left"""  #77 (line in Coconut source)
    return [*xs.items[:1], *xs.items[:0:-1]]  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftElements)  #76 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #81 (line in Coconut source)

def rightElements(xs: CList[_coconut_typevar_A_7]) -> T.List[_coconut_typevar_A_7]:  #81 (line in Coconut source)
    """rightElements :: CList a -> [a] -- from the one in focus, going right"""  #82 (line in Coconut source)
    return list(xs.items)  #83 (line in Coconut source)


#: toList :: CList a -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightElements)  #81 (line in Coconut source)


toList = rightElements  #87 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #90 (line in Coconut source)

def toInfList(xs: CList[_coconut_typevar_A_8]) -> _coconut.typing.Iterable[_coconut_typevar_A_8]:  #90 (line in Coconut source)
    """toInfList :: CList a -> [a] -- going round and round"""  #91 (line in Coconut source)
    return cycle(xs.items)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInfList)  #90 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def focus(xs: CList[_coconut_typevar_A_9]) -> Maybe[_coconut_typevar_A_9]:  #95 (line in Coconut source)
    """focus :: CList a -> Maybe a"""  #96 (line in Coconut source)
    if xs.items:  #97 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs.items[0])  #97 (line in Coconut source)
    return nothing  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focus)  #95 (line in Coconut source)


def isEmpty(xs: CList[T.Any]) -> bool:  #100 (line in Coconut source)
    """isEmpty :: CList a -> Bool"""  #101 (line in Coconut source)
    return not xs.items  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #100 (line in Coconut source)


def size(xs: CList[T.Any]) -> int:  #105 (line in Coconut source)
    """size :: CList a -> Int"""  #106 (line in Coconut source)
    return len(xs.items)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #105 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #110 (line in Coconut source)

def insertR(x: _coconut_typevar_A_10, xs: CList[_coconut_typevar_A_10]) -> CList[_coconut_typevar_A_10]:  #110 (line in Coconut source)
    """insertR :: a -> CList a -> CList a -- it's in focus, with what was to its right"""  #111 (line in Coconut source)
    return CList((x, *xs.items))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertR)  #110 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #115 (line in Coconut source)

def insertL(x: _coconut_typevar_A_11, xs: CList[_coconut_typevar_A_11]) -> CList[_coconut_typevar_A_11]:  #115 (line in Coconut source)
    """insertL :: a -> CList a -> CList a -- it's in focus, with what was to its left"""  #116 (line in Coconut source)
    return CList((x, *xs.items[1:], *xs.items[:1]))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertL)  #115 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #120 (line in Coconut source)

def removeR(xs: CList[_coconut_typevar_A_12]) -> CList[_coconut_typevar_A_12]:  #120 (line in Coconut source)
    """removeR :: CList a -> CList a -- what's in focus, and then the one to its right is"""  #121 (line in Coconut source)
    return CList(xs.items[1:])  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeR)  #120 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def removeL(xs: CList[_coconut_typevar_A_13]) -> CList[_coconut_typevar_A_13]:  #125 (line in Coconut source)
    """removeL :: CList a -> CList a -- what's in focus, and then the one to its left is"""  #126 (line in Coconut source)
    return _coconut_tail_call_of(rotL)(CList(xs.items[1:]))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeL)  #125 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def rotR(xs: CList[_coconut_typevar_A_14]) -> CList[_coconut_typevar_A_14]:  #130 (line in Coconut source)
    """rotR :: CList a -> CList a -- the one to the right is in focus"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(rotN)(1, xs)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotR)  #130 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def rotL(xs: CList[_coconut_typevar_A_15]) -> CList[_coconut_typevar_A_15]:  #135 (line in Coconut source)
    """rotL :: CList a -> CList a -- the one to the left is in focus"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(rotN)(-1, xs)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotL)  #135 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #140 (line in Coconut source)

def rotN(n: int, xs: CList[_coconut_typevar_A_16]) -> CList[_coconut_typevar_A_16]:  #140 (line in Coconut source)
    """rotN :: Int -> CList a -> CList a -- to the right, or if it's negative, to the left"""  #141 (line in Coconut source)
    _coconut_where_by_0 = n % max(1, len(xs.items))  #143 (line in Coconut source)


    return CList(xs.items[_coconut_where_by_0:] + xs.items[:_coconut_where_by_0])  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotN)  #140 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def rotNR(n: int, xs: CList[_coconut_typevar_A_17]) -> CList[_coconut_typevar_A_17]:  #146 (line in Coconut source)
    """rotNR :: Int -> CList a -> CList a"""  #147 (line in Coconut source)
    return _coconut_tail_call_of(rotN)(max(0, n), xs)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotNR)  #146 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def rotNL(n: int, xs: CList[_coconut_typevar_A_18]) -> CList[_coconut_typevar_A_18]:  #151 (line in Coconut source)
    """rotNL :: Int -> CList a -> CList a"""  #152 (line in Coconut source)
    return _coconut_tail_call_of(rotN)(-max(0, n), xs)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotNL)  #151 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #156 (line in Coconut source)

def allRotations(xs: CList[_coconut_typevar_A_19]) -> CList[CList[_coconut_typevar_A_19]]:  #156 (line in Coconut source)
    """allRotations :: CList a -> CList (CList a)"""  #157 (line in Coconut source)
    return CList(tuple(map(CList, _turned(xs.items) or [(),])))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allRotations)  #156 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def rotateTo(x: _coconut_typevar_A_20, xs: CList[_coconut_typevar_A_20]) -> Maybe[CList[_coconut_typevar_A_20]]:  #161 (line in Coconut source)
    """rotateTo :: Eq a => a -> CList a -> Maybe (CList a) -- so that it's in focus, if it's there"""  #162 (line in Coconut source)
    return _coconut_tail_call_of(findRotateTo)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), xs)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateTo)  #161 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #166 (line in Coconut source)

def findRotateTo(p: _coconut.typing.Callable[[_coconut_typevar_A_21], bool], xs: CList[_coconut_typevar_A_21]) -> Maybe[CList[_coconut_typevar_A_21]]:  #166 (line in Coconut source)
    """findRotateTo :: (a -> Bool) -> CList a -> Maybe (CList a)"""  #167 (line in Coconut source)
    return next((Just(rotN(n, xs)) for n, x in enumerate(xs.items) if p(x)), nothing)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findRotateTo)  #166 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #171 (line in Coconut source)

def filterR(p: _coconut.typing.Callable[[_coconut_typevar_A_22], bool], xs: CList[_coconut_typevar_A_22]) -> CList[_coconut_typevar_A_22]:  #171 (line in Coconut source)
    """filterR :: (a -> Bool) -> CList a -> CList a -- the focus moves right if it isn't kept"""  #172 (line in Coconut source)
    return CList(tuple(filter(p, xs.items)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterR)  #171 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def filterL(p: _coconut.typing.Callable[[_coconut_typevar_A_23], bool], xs: CList[_coconut_typevar_A_23]) -> CList[_coconut_typevar_A_23]:  #176 (line in Coconut source)
    """filterL :: (a -> Bool) -> CList a -> CList a -- the focus moves left if it isn't kept"""  #177 (line in Coconut source)
    _coconut_where_kept_0 = filterR(p, xs)  #179 (line in Coconut source)


    if not xs.items or p(xs.items[0]):  #178 (line in Coconut source)
        return _coconut_where_kept_0  #178 (line in Coconut source)
    return _coconut_tail_call_of(rotL)(_coconut_where_kept_0)  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterL)  #176 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #182 (line in Coconut source)

def foldrR(func: _coconut.typing.Callable[[_coconut_typevar_A_24, _coconut_typevar_B_1], _coconut_typevar_B_1], z: _coconut_typevar_B_1, xs: CList[_coconut_typevar_A_24]) -> _coconut_typevar_B_1:  #182 (line in Coconut source)
    """foldrR :: (a -> b -> b) -> b -> CList a -> b"""  #183 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), reversed(rightElements(xs)), z)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrR)  #182 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #187 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #187 (line in Coconut source)

def foldrL(func: _coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_B_2], _coconut_typevar_B_2], z: _coconut_typevar_B_2, xs: CList[_coconut_typevar_A_25]) -> _coconut_typevar_B_2:  #187 (line in Coconut source)
    """foldrL :: (a -> b -> b) -> b -> CList a -> b"""  #188 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), reversed(leftElements(xs)), z)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrL)  #187 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #192 (line in Coconut source)

def foldlR(func: _coconut.typing.Callable[[_coconut_typevar_B_3, _coconut_typevar_A_26], _coconut_typevar_B_3], z: _coconut_typevar_B_3, xs: CList[_coconut_typevar_A_26]) -> _coconut_typevar_B_3:  #192 (line in Coconut source)
    """foldlR :: (b -> a -> b) -> b -> CList a -> b"""  #193 (line in Coconut source)
    return reduce(func, rightElements(xs), z)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlR)  #192 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #197 (line in Coconut source)

def foldlL(func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_27], _coconut_typevar_B_4], z: _coconut_typevar_B_4, xs: CList[_coconut_typevar_A_27]) -> _coconut_typevar_B_4:  #197 (line in Coconut source)
    """foldlL :: (b -> a -> b) -> b -> CList a -> b"""  #198 (line in Coconut source)
    return reduce(func, leftElements(xs), z)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlL)  #197 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "CList",  #203 (line in Coconut source)
    "empty",  #204 (line in Coconut source)
    "fromList",  #205 (line in Coconut source)
    "singleton",  #206 (line in Coconut source)
    "update",  #207 (line in Coconut source)
    "reverseDirection",  #208 (line in Coconut source)
    "leftElements",  #209 (line in Coconut source)
    "rightElements",  #210 (line in Coconut source)
    "toList",  #211 (line in Coconut source)
    "toInfList",  #212 (line in Coconut source)
    "focus",  #213 (line in Coconut source)
    "isEmpty",  #214 (line in Coconut source)
    "size",  #215 (line in Coconut source)
    "insertR",  #216 (line in Coconut source)
    "insertL",  #217 (line in Coconut source)
    "removeR",  #218 (line in Coconut source)
    "removeL",  #219 (line in Coconut source)
    "rotR",  #220 (line in Coconut source)
    "rotL",  #221 (line in Coconut source)
    "rotN",  #222 (line in Coconut source)
    "rotNR",  #223 (line in Coconut source)
    "rotNL",  #224 (line in Coconut source)
    "allRotations",  #225 (line in Coconut source)
    "rotateTo",  #226 (line in Coconut source)
    "findRotateTo",  #227 (line in Coconut source)
    "filterR",  #228 (line in Coconut source)
    "filterL",  #229 (line in Coconut source)
    "foldrR",  #230 (line in Coconut source)
    "foldrL",  #231 (line in Coconut source)
    "foldlR",  #232 (line in Coconut source)
    "foldlL"]  #233 (line in Coconut source)
