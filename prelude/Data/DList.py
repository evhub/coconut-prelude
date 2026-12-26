#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe895adb2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Data/DList.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.DList (the dlist package): difference lists, which are lists that can be
put together in constant time, however long they are and whichever way the
appends are nested. They're for building a list from many small pieces, as a
Writer does:

    out: Writer[DList[str], Unit] = mapM_(line => tell(singleton(line)), lines)

Haskell's are functions that put a list in front of another; these are trees
of pieces (which is what the prelude's string builders are too), so that
turning a long one back into a list doesn't overflow the stack.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

import prelude.base.foldable as _F  #16 (line in Coconut source)
import prelude.Data.List as _L  #17 (line in Coconut source)
from prelude.base.builder import Rope  #18 (line in Coconut source)
from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.show import show  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  # type: ignore  #74 (line in Coconut source)
class DList(Rope, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype DList a
    -- a Monoid, Monad, Alternative, and Traversable, that compares as a list
    """  #28 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _empty: T.ClassVar[T.Any] = ()  #30 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #32 (line in Coconut source)
        return iter(flatten(self.chunks()))  #32 (line in Coconut source)


    def __bool__(self) -> bool:  #34 (line in Coconut source)
        return any(self.chunks())  #34 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #36 (line in Coconut source)
        return ((isinstance)(other, DList) and toList(self) == toList(other))  #37 (line in Coconut source)


    def __lt__(self, other: DList[_coconut_typevar_A_0]) -> bool:  #40 (line in Coconut source)
        return toList(self) < toList(other)  #40 (line in Coconut source)


    def __le__(self, other: DList[_coconut_typevar_A_0]) -> bool:  #42 (line in Coconut source)
        return toList(self) <= toList(other)  #42 (line in Coconut source)


    def __gt__(self, other: DList[_coconut_typevar_A_0]) -> bool:  #44 (line in Coconut source)
        return toList(self) > toList(other)  #44 (line in Coconut source)


    def __ge__(self, other: DList[_coconut_typevar_A_0]) -> bool:  #46 (line in Coconut source)
        return toList(self) >= toList(other)  #46 (line in Coconut source)


    def __hash__(self) -> int:  #48 (line in Coconut source)
        return hash(tuple(self))  #48 (line in Coconut source)


    def __repr__(self) -> str:  #50 (line in Coconut source)
        return f"fromList({toList(self)!r})"  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __showsPrec__(self, prec: int) -> _coconut.typing.Callable[[str], str]:  #52 (line in Coconut source)
        text = f"fromList {show(toList(self))}"  #53 (line in Coconut source)
        return _coconut_tail_call_of(((lambda shown: lambda rest: shown + rest)))((f"({text})" if prec > 10 else text))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> DList[T.Any]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> DList[_coconut_typevar_B_0]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(singleton)(x)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> DList[_coconut_typevar_B_1]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(fromList)((func(x) for x in self))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __bind__(  #64 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], DList[_coconut_typevar_B_2]]) -> DList[_coconut_typevar_B_2]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(concat)(  #64 (line in Coconut source)
            ((asTypeOf)  #65 (line in Coconut source)
            (  #64 (line in Coconut source)
            func(x), empty) for x in self))  #65 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __fail__(msg: str) -> DList[T.Any]:  #69 (line in Coconut source)
        return empty  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __empty__() -> DList[T.Any]:  #72 (line in Coconut source)
        return empty  #72 (line in Coconut source)


    @_coconut_tco  # type: ignore  #74 (line in Coconut source)
    def __alt__(self, other: DList[_coconut_typevar_B_3]) -> DList[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # type: ignore  #74 (line in Coconut source)
        return _coconut_tail_call_of(append)(self, other)  # type: ignore  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  #78 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(fromList, _F.traverse(func, toList(self)))  #79 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #78 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #83 (line in Coconut source)

def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> DList[_coconut_typevar_A_1]:  #83 (line in Coconut source)
    """
    fromList :: [a] -> DList a
    """  #86 (line in Coconut source)
    return DList(tuple(xs))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #83 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)

def toList(xs: DList[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #90 (line in Coconut source)
    """
    toList :: DList a -> [a]
    -- in linear time
    """  #94 (line in Coconut source)
    return list(flatten(xs.chunks()))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #90 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #98 (line in Coconut source)

def apply(xs: DList[_coconut_typevar_A_3], ys: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #98 (line in Coconut source)
    """
    apply :: DList a -> [a] -> [a]
    """  #101 (line in Coconut source)
    return [*xs, *ys]  #102 (line in Coconut source)


#: empty :: DList a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #98 (line in Coconut source)


empty: DList[T.Any] = DList(())  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #109 (line in Coconut source)

def singleton(x: _coconut_typevar_A_4) -> DList[_coconut_typevar_A_4]:  #109 (line in Coconut source)
    """
    singleton :: a -> DList a
    """  #112 (line in Coconut source)
    return DList((x,))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #109 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def cons(x: _coconut_typevar_A_5, xs: DList[_coconut_typevar_A_5]) -> DList[_coconut_typevar_A_5]:  #116 (line in Coconut source)
    """
    cons :: a -> DList a -> DList a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(append)(singleton(x), xs)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #116 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def snoc(xs: DList[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> DList[_coconut_typevar_A_6]:  #123 (line in Coconut source)
    """
    snoc :: DList a -> a -> DList a
    -- in constant time, like cons and append
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(append)(xs, singleton(x))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #123 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def append(xs: DList[_coconut_typevar_A_7], ys: DList[_coconut_typevar_A_7]) -> DList[_coconut_typevar_A_7]:  #131 (line in Coconut source)
    """
    append :: DList a -> DList a -> DList a
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(xs.__mappend__)(ys)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #131 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #138 (line in Coconut source)

def concat(xss: _coconut.typing.Iterable[DList[_coconut_typevar_A_8]]) -> DList[_coconut_typevar_A_8]:  #138 (line in Coconut source)
    """
    concat :: [DList a] -> DList a
    """  #141 (line in Coconut source)
    return reduce(append, xss, empty)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #138 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #145 (line in Coconut source)

def replicate(n: int, x: _coconut_typevar_A_9) -> DList[_coconut_typevar_A_9]:  #145 (line in Coconut source)
    """
    replicate :: Int -> a -> DList a
    """  #148 (line in Coconut source)
    return DList((x,) * n)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #145 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def head(xs: DList[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #152 (line in Coconut source)
    """
    head :: DList a -> a
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_L.head)(toList(xs))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #152 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #159 (line in Coconut source)

def tail(xs: DList[_coconut_typevar_A_11]) -> T.List[_coconut_typevar_A_11]:  #159 (line in Coconut source)
    """
    tail :: DList a -> [a]
    """  #162 (line in Coconut source)
    return list(_L.tail(toList(xs)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #159 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_4], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_4])]], seed: _coconut_typevar_B_4) -> DList[_coconut_typevar_A_12]:  #166 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> DList a
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.unfoldr(func, seed))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #166 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def foldr(func: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_B_5], _coconut_typevar_B_5], end: _coconut_typevar_B_5, xs: DList[_coconut_typevar_A_13]) -> _coconut_typevar_B_5:  #173 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> DList a -> b
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_F.foldr)(func, end, toList(xs))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #173 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_6], xs: DList[_coconut_typevar_A_14]) -> DList[_coconut_typevar_B_6]:  #180 (line in Coconut source)
    """
    map :: (a -> b) -> DList a -> DList b
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(xs.__fmap__)(func)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #180 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def intercalate(sep: DList[_coconut_typevar_A_15], xss: _coconut.typing.Iterable[DList[_coconut_typevar_A_15]]) -> DList[_coconut_typevar_A_15]:  #187 (line in Coconut source)
    """
    intercalate :: DList a -> [DList a] -> DList a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(concat)(_coconut_iter_getitem(flatten(((sep, xs) for xs in xss)), _coconut.slice(1, None)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #187 (line in Coconut source)


__all__ = [  #194 (line in Coconut source)
    "DList",  #195 (line in Coconut source)
    "fromList",  #196 (line in Coconut source)
    "toList",  #197 (line in Coconut source)
    "apply",  #198 (line in Coconut source)
    "empty",  #199 (line in Coconut source)
    "singleton",  #200 (line in Coconut source)
    "cons",  #201 (line in Coconut source)
    "snoc",  #202 (line in Coconut source)
    "append",  #203 (line in Coconut source)
    "concat",  #204 (line in Coconut source)
    "replicate",  #205 (line in Coconut source)
    "head",  #206 (line in Coconut source)
    "tail",  #207 (line in Coconut source)
    "unfoldr",  #208 (line in Coconut source)
    "foldr",  #209 (line in Coconut source)
    "map",  #210 (line in Coconut source)
    "intercalate"]  #211 (line in Coconut source)
