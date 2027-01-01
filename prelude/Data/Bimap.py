#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe69bbfbc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/Bimap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bimap (the bimap package): maps that can be looked up in both directions,
as each value belongs to only one key.

    import prelude.Data.Bimap as Bimap

    codes = Bimap.fromList([("a", 1), ("b", 2)])
    Bimap.lookup("a", codes) == Just(1)
    Bimap.lookupR(2, codes) == Just("b")

The two sides are the left keys and the right keys, and a function whose name
ends in R works on the right ones. Inserting a pair deletes any others with
the same left key or the same right key.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

import prelude.Data.Map as _Map  #18 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  #19 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  #19 (line in Coconut source)
from prelude.base.foldable import foldr as _foldr  #20 (line in Coconut source)
from prelude.base.show import showParen  #21 (line in Coconut source)
from prelude.base.show import showString  #21 (line in Coconut source)
from prelude.base.show import showsPrec  #21 (line in Coconut source)
from prelude.base.show import ShowS  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)



# (type checkers take what a data type iterates over from its fields' types)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Bimap(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_B_0])', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any', 'T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __match_args__ = ('left', 'right')  #30 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> 'Bimap[_coconut.typing.Any, _coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def left(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def right(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Bimap(_coconut.NamedTuple("Bimap", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
@derive_data_methods  #29 (line in Coconut source)
class Bimap(_coconut_data_fields_Bimap[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
    """
    data Bimap a b
    -- a Data.Map in each direction
    """  #34 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('left', 'right')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        left: T.Any  #30 (line in Coconut source)
        right: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    def __iter__(self) -> T.Iterator[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_B_0])]:  #36 (line in Coconut source)
        return iter(self.left.items())  #36 (line in Coconut source)


    def __len__(self) -> int:  #38 (line in Coconut source)
        return len(self.left)  #38 (line in Coconut source)


    def __getitem__(self, x: T.Any) -> T.Any:  #40 (line in Coconut source)
        return self.left[x]  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __at__(self, x: T.Any) -> _coconut_typevar_B_0:  #42 (line in Coconut source)
        return _coconut_tail_call_of(_found)("Left", "!", lookup(x, self))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __atMaybe__(self, x: T.Any) -> Maybe[_coconut_typevar_B_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(x, self)  #44 (line in Coconut source)


    def __bool__(self) -> bool:  #46 (line in Coconut source)
        return bool(self.left)  #46 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #48 (line in Coconut source)
        return x in self.left  #48 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #50 (line in Coconut source)
        return ((isinstance)(other, Bimap) and self.left == other.left)  #51 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #54 (line in Coconut source)
        return not self == other  #54 (line in Coconut source)


    def __hash__(self) -> int:  #56 (line in Coconut source)
        return hash(self.left)  #56 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #58 (line in Coconut source)
        return toList(self) < toList(other)  #58 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #60 (line in Coconut source)
        return toList(self) <= toList(other)  #60 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #62 (line in Coconut source)
        return toList(self) > toList(other)  #62 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #64 (line in Coconut source)
        return toList(self) >= toList(other)  #64 (line in Coconut source)


    def __repr__(self) -> str:  #66 (line in Coconut source)
        return f"fromList({toList(self)!r})"  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #68 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(showsPrec(11, toList(self)), (showString("fromList "), 0, False)))  #69 (line in Coconut source)


    #: empty :: Bimap a b

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #69 (line in Coconut source)

empty: Bimap[T.Any, T.Any] = Bimap(_coconut_frozendict(), _coconut_frozendict())  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def twist(bi: Bimap[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> Bimap[_coconut_typevar_B_1, _coconut_typevar_A_1]:  #76 (line in Coconut source)
    """
    twist :: Bimap a b -> Bimap b a
    -- swaps the two sides
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(Bimap)(bi.right, bi.left)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(twist)  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #84 (line in Coconut source)

def twisted(func: _coconut.typing.Callable[[Bimap[_coconut_typevar_A_2, _coconut_typevar_B_2]], Bimap[_coconut_typevar_C_0, _coconut_typevar_D_0]]) -> _coconut.typing.Callable[[Bimap[_coconut_typevar_B_2, _coconut_typevar_A_2]], Bimap[_coconut_typevar_D_0, _coconut_typevar_C_0]]:  #84 (line in Coconut source)
    """
    twisted :: (Bimap a b -> Bimap a b) -> Bimap b a -> Bimap b a
    -- makes a function work on the other sides
    """  #88 (line in Coconut source)
    return _coconut_base_compose(twist, (func, 0, False), (twist, 0, False))  #89 (line in Coconut source)


# Querying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(twisted)  #84 (line in Coconut source)


def null(bi: Bimap[T.Any, T.Any]) -> bool:  #95 (line in Coconut source)
    """
    null :: Bimap a b -> Bool
    """  #98 (line in Coconut source)
    return not bi  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #95 (line in Coconut source)


def size(bi: Bimap[T.Any, T.Any]) -> int:  #102 (line in Coconut source)
    """
    size :: Bimap a b -> Int
    """  #105 (line in Coconut source)
    return len(bi)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #102 (line in Coconut source)


def member(x: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #109 (line in Coconut source)
    """
    member :: (Ord a, Ord b) => a -> Bimap a b -> Bool
    """  #112 (line in Coconut source)
    return x in bi.left  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #109 (line in Coconut source)


def memberR(y: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #116 (line in Coconut source)
    """
    memberR :: (Ord a, Ord b) => b -> Bimap a b -> Bool
    """  #119 (line in Coconut source)
    return y in bi.right  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memberR)  #116 (line in Coconut source)


def notMember(x: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #123 (line in Coconut source)
    """
    notMember :: (Ord a, Ord b) => a -> Bimap a b -> Bool
    """  #126 (line in Coconut source)
    return x not in bi.left  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #123 (line in Coconut source)


def notMemberR(y: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #130 (line in Coconut source)
    """
    notMemberR :: (Ord a, Ord b) => b -> Bimap a b -> Bool
    """  #133 (line in Coconut source)
    return y not in bi.right  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMemberR)  #130 (line in Coconut source)


def pairMember(pair: (_coconut.typing.Tuple[T.Any, T.Any]), bi: Bimap[T.Any, T.Any]) -> bool:  #137 (line in Coconut source)
    """
    pairMember :: (Ord a, Ord b) => (a, b) -> Bimap a b -> Bool
    -- whether the two keys belong to each other
    """  #141 (line in Coconut source)
    return lookup(pair[0], bi) == Just(pair[1])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairMember)  #137 (line in Coconut source)


def pairNotMember(pair: (_coconut.typing.Tuple[T.Any, T.Any]), bi: Bimap[T.Any, T.Any]) -> bool:  #145 (line in Coconut source)
    """
    pairNotMember :: (Ord a, Ord b) => (a, b) -> Bimap a b -> Bool
    """  #148 (line in Coconut source)
    return not pairMember(pair, bi)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairNotMember)  #145 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def lookup(x: T.Any, bi: Bimap[T.Any, _coconut_typevar_B_3]) -> Maybe[_coconut_typevar_B_3]:  #152 (line in Coconut source)
    """
    lookup :: (Ord a, Ord b) => a -> Bimap a b -> Maybe b
    -- (in any MonadThrow in Haskell)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(x, bi.left)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #152 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def lookupR(y: T.Any, bi: Bimap[_coconut_typevar_A_3, T.Any]) -> Maybe[_coconut_typevar_A_3]:  #160 (line in Coconut source)
    """
    lookupR :: (Ord a, Ord b) => b -> Bimap a b -> Maybe a
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(y, bi.right)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupR)  #160 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def _found(side: str, op: str, key: Maybe[T.Any]) -> T.Any:  #167 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #167 (line in Coconut source)
            if _coconut.isinstance(key, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(key, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #167 (line in Coconut source)
                pass  #167 (line in Coconut source)
            else:  #167 (line in Coconut source)
                _coconut.match_must_be_total(key)  #167 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        if _coconut.isinstance(key, Just):  #169 (line in Coconut source)
            _coconut_case_key_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(key))[0]  #169 (line in Coconut source)
            return _coconut_case_key_0  #169 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #170 (line in Coconut source)
        if _coconut.is_instance(key, _coconut_case_instance_0):  #170 (line in Coconut source)
            return error(f"Data.Bimap.({op}): {side} key not found")  #170 (line in Coconut source)


        raise _coconut.NotImplementedError  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('3 side, op, key', {"side": 'str', "op": 'str', "key": 'Maybe[T.Any]', "return": 'T.Any'})  #167 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        if not _coconut_match_check_0:  #169 (line in Coconut source)
            if _coconut_match_args_len == 3:  #169 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #169 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_1[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_0 = True  #169 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #169 (line in Coconut source)
                        _coconut_match_check_0 = None  #169 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #169 (line in Coconut source)
            if _coconut_match_check_0:  #169 (line in Coconut source)
                key = _coconut_match_set_name_key  #169 (line in Coconut source)

                return key  #169 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("side" not in _coconut_match_kwargs) and ("op" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_args[1]  #170 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #170 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_0 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #170 (line in Coconut source)
                        _coconut_match_check_0 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)
                side = _coconut_match_set_name_side  #170 (line in Coconut source)
                op = _coconut_match_set_name_op  #170 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Data.Bimap.({op}): {side} key not found")  #170 (line in Coconut source)



        if not _coconut_match_check_0:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #167 (line in Coconut source)




@_coconut_tco  #173 (line in Coconut source)
def _coconut_op_U21_U3e(bi: Bimap[T.Any, T.Any], y: T.Any):  #173 (line in Coconut source)
    """
    (!>) :: (Ord a, Ord b) => Bimap a b -> b -> a
    -- the left key for y; raises an ErrorCall if there isn't one
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_found)("Right", "!>", lookupR(y, bi))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3e)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _coconut_op_U21_U3f_U3e(bi: Bimap[T.Any, T.Any], y: T.Any):  #181 (line in Coconut source)
    """
    (!?>) :: (Ord a, Ord b) => Bimap a b -> b -> Maybe a
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(lookupR)(y, bi)  #185 (line in Coconut source)


# Inserting and deleting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3f_U3e)  #181 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def singleton(x: _coconut_typevar_A_4, y: _coconut_typevar_B_4) -> Bimap[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #191 (line in Coconut source)
    """
    singleton :: a -> b -> Bimap a b
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(Bimap)(_coconut_frozendict({x: y}), _coconut_frozendict({y: x}))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #191 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def insert(x: _coconut_typevar_A_5, y: _coconut_typevar_B_5, bi: Bimap[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> Bimap[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #198 (line in Coconut source)
    """
    insert :: (Ord a, Ord b) => a -> b -> Bimap a b -> Bimap a b
    -- deletes any pairs that x or y was in
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of((_added))(x, y,  #203 (line in Coconut source)
        (deleteR)(y,  #206 (line in Coconut source)
        (delete)(x, bi)))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #198 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _added(x: T.Any, y: T.Any, bi: Bimap) -> Bimap:  #211 (line in Coconut source)
    return _coconut_tail_call_of(Bimap)(_Map.insert(x, y, bi.left), _Map.insert(y, x, bi.right))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #211 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def tryInsert(x: _coconut_typevar_A_6, y: _coconut_typevar_B_6, bi: Bimap[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> Bimap[_coconut_typevar_A_6, _coconut_typevar_B_6]:  #215 (line in Coconut source)
    """
    tryInsert :: (Ord a, Ord b) => a -> b -> Bimap a b -> Bimap a b
    -- does nothing if x or y is there already
    """  #219 (line in Coconut source)
    if x in bi.left or y in bi.right:  #220 (line in Coconut source)
        return bi  #220 (line in Coconut source)
    return _coconut_tail_call_of(_added)(x, y, bi)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryInsert)  #215 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def delete(x: T.Any, bi: Bimap[_coconut_typevar_A_7, _coconut_typevar_B_7]) -> Bimap[_coconut_typevar_A_7, _coconut_typevar_B_7]:  #223 (line in Coconut source)
    """
    delete :: (Ord a, Ord b) => a -> Bimap a b -> Bimap a b
    -- deletes a left key, and the right key that belongs to it
    """  #227 (line in Coconut source)
    if x in bi.left:  #230 (line in Coconut source)
        return _coconut_tail_call_of(Bimap)(_Map.delete(x, bi.left), _Map.delete(bi.left[x], bi.right))  #229 (line in Coconut source)
    return bi  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #223 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #235 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def deleteR(y: T.Any, bi: Bimap[_coconut_typevar_A_8, _coconut_typevar_B_8]) -> Bimap[_coconut_typevar_A_8, _coconut_typevar_B_8]:  #235 (line in Coconut source)
    """
    deleteR :: (Ord a, Ord b) => b -> Bimap a b -> Bimap a b
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(delete, y))))(bi)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteR)  #235 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[_coconut_typevar_B_9], _coconut_typevar_B_9], x: T.Any, bi: Bimap[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> Bimap[_coconut_typevar_A_9, _coconut_typevar_B_9]:  #242 (line in Coconut source)
    """
    adjust :: (Ord a, Ord b) => (b -> b) -> a -> Bimap a b -> Bimap a b
    -- changes the right key that belongs to x
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_base_compose(func, (Just, 0, False)), x, bi)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #242 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def adjustR(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_A_10], y: T.Any, bi: Bimap[_coconut_typevar_A_10, _coconut_typevar_B_10]) -> Bimap[_coconut_typevar_A_10, _coconut_typevar_B_10]:  #250 (line in Coconut source)
    """
    adjustR :: (Ord a, Ord b) => (a -> a) -> b -> Bimap a b -> Bimap a b
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(adjust, func, y))))(bi)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustR)  #250 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def adjustWithKey(func: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_B_11], _coconut_typevar_B_11], x: T.Any, bi: Bimap[_coconut_typevar_A_11, _coconut_typevar_B_11]) -> Bimap[_coconut_typevar_A_11, _coconut_typevar_B_11]:  #257 (line in Coconut source)
    """
    adjustWithKey :: (Ord a, Ord b) => (a -> b -> b) -> a -> Bimap a b -> Bimap a b
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(_coconut_partial(func, x), x, bi)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #257 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def adjustWithKeyR(func: _coconut.typing.Callable[[_coconut_typevar_B_12, _coconut_typevar_A_12], _coconut_typevar_A_12], y: T.Any, bi: Bimap[_coconut_typevar_A_12, _coconut_typevar_B_12]) -> Bimap[_coconut_typevar_A_12, _coconut_typevar_B_12]:  #264 (line in Coconut source)
    """
    adjustWithKeyR :: (Ord a, Ord b) => (b -> a -> a) -> b -> Bimap a b -> Bimap a b
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(adjustWithKey, func, y))))(bi)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKeyR)  #264 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    _coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #271 (line in Coconut source)
    _coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def update(func: _coconut.typing.Callable[[_coconut_typevar_B_13], Maybe[_coconut_typevar_B_13]], x: T.Any, bi: Bimap[_coconut_typevar_A_13, _coconut_typevar_B_13]) -> Bimap[_coconut_typevar_A_13, _coconut_typevar_B_13]:  #271 (line in Coconut source)
        """
    update :: (Ord a, Ord b) => (b -> Maybe b) -> a -> Bimap a b -> Bimap a b
    -- changes the right key that belongs to x, or deletes the pair if func
    --  gives Nothing
    """  #271 (line in Coconut source)

        _coconut_case_x_0 = x  #278 (line in Coconut source)
        if _coconut_case_x_0 in bi.left:  #278 (line in Coconut source)
            _coconut_case_match_to_0 = func(bi.left[_coconut_case_x_0])  #279 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #279 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #279 (line in Coconut source)
                y = _coconut.unmatched  #279 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #279 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #279 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[0]  #279 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_case_match_check_0:  #279 (line in Coconut source)
                y = _coconut_match_set_name_y  #279 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #279 (line in Coconut source)
                return insert(_coconut_case_x_0, y, bi)  #279 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #280 (line in Coconut source)
                if TYPE_CHECKING:  #280 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #280 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #280 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #280 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #280 (line in Coconut source)
                    return delete(_coconut_case_x_0, bi)  #280 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #278 (line in Coconut source)
                if TYPE_CHECKING:  #278 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #278 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #278 (line in Coconut source)
                        _coconut.match_already_handled()  #278 (line in Coconut source)
                    else:  #278 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #278 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #278 (line in Coconut source)

            raise _coconut_MatchError('case(func, x, bi if x in bi.left) = match func(bi.left[x]):', _coconut_case_match_to_0)  #278 (line in Coconut source)

        return bi  #281 (line in Coconut source)


else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('0 func, x, bi', {"x": 'T.Any'})  #271 (line in Coconut source)
    def update(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)
        """
    update :: (Ord a, Ord b) => (b -> Maybe b) -> a -> Bimap a b -> Bimap a b
    -- changes the right key that belongs to x, or deletes the pair if func
    --  gives Nothing
    """  #271 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #271 (line in Coconut source)
        if not _coconut_match_check_1:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("bi" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #278 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bi")  #278 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #278 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #278 (line in Coconut source)
                _coconut_match_set_name_bi = _coconut_match_temp_8  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_1 = True  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                func = _coconut_match_set_name_func  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)
                bi = _coconut_match_set_name_bi  #278 (line in Coconut source)
                if x in bi.left:  #278 (line in Coconut source)

                    _coconut_case_match_to_0 = func(bi.left[x])  #279 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #279 (line in Coconut source)
                    if TYPE_CHECKING:  #279 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #279 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #279 (line in Coconut source)
                        y = _coconut.unmatched  #279 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #279 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #279 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_4[0]  #279 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #279 (line in Coconut source)
                    if _coconut_case_match_check_0:  #279 (line in Coconut source)
                        y = _coconut_match_set_name_y  #279 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #279 (line in Coconut source)
                        return _coconut_tail_call_of(insert)(x, y, bi)  #279 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #280 (line in Coconut source)
                        if TYPE_CHECKING:  #280 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #280 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #280 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #280 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #280 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #280 (line in Coconut source)
                            return _coconut_tail_call_of(delete)(x, bi)  #280 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #278 (line in Coconut source)
                        if TYPE_CHECKING:  #278 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #278 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #278 (line in Coconut source)
                                _coconut.match_already_handled()  #278 (line in Coconut source)
                            else:  #278 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #278 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #278 (line in Coconut source)

                    raise _coconut_MatchError('case(func, x, bi if x in bi.left) = match func(bi.left[x]):', _coconut_case_match_to_0)  #278 (line in Coconut source)

                else:  #278 (line in Coconut source)
                    _coconut_match_check_1 = False  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bi" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bi")  #281 (line in Coconut source)
                _coconut_match_set_name_bi = _coconut_match_temp_9  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_1 = True  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)
                bi = _coconut_match_set_name_bi  #281 (line in Coconut source)

                return bi  #281 (line in Coconut source)



        if _coconut_match_check_1 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def update[A, B]', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)




_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def updateR(func: _coconut.typing.Callable[[_coconut_typevar_A_14], Maybe[_coconut_typevar_A_14]], y: T.Any, bi: Bimap[_coconut_typevar_A_14, _coconut_typevar_B_14]) -> Bimap[_coconut_typevar_A_14, _coconut_typevar_B_14]:  #284 (line in Coconut source)
    """
    updateR :: (Ord a, Ord b) => (a -> Maybe a) -> b -> Bimap a b -> Bimap a b
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(update, func, y))))(bi)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateR)  #284 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def updateWithKey(  #291 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_B_15], Maybe[_coconut_typevar_B_15]],  #292 (line in Coconut source)
    x: T.Any,  #293 (line in Coconut source)
    bi: Bimap[_coconut_typevar_A_15, _coconut_typevar_B_15]  #294 (line in Coconut source)
    ) -> Bimap[_coconut_typevar_A_15, _coconut_typevar_B_15]:  #295 (line in Coconut source)
    """
    updateWithKey :: (Ord a, Ord b) => (a -> b -> Maybe b) -> a -> Bimap a b -> Bimap a b
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(func, x), x, bi)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKey)  #291 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def updateWithKeyR(  #302 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_16, _coconut_typevar_A_16], Maybe[_coconut_typevar_A_16]],  #303 (line in Coconut source)
    y: T.Any,  #304 (line in Coconut source)
    bi: Bimap[_coconut_typevar_A_16, _coconut_typevar_B_16]  #305 (line in Coconut source)
    ) -> Bimap[_coconut_typevar_A_16, _coconut_typevar_B_16]:  #306 (line in Coconut source)
    """
    updateWithKeyR :: (Ord a, Ord b) => (b -> a -> Maybe a) -> b -> Bimap a b -> Bimap a b
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(updateWithKey, func, y))))(bi)  #310 (line in Coconut source)


# The smallest and largest keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKeyR)  #302 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def _nonempty(name: str, bi: Bimap[_coconut_typevar_A_17, _coconut_typevar_B_17]) -> T.Mapping[_coconut_typevar_A_17, _coconut_typevar_B_17]:  #316 (line in Coconut source)
    if bi:  #317 (line in Coconut source)
        return bi.left  #317 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.Bimap.{name}: empty bimap")  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #316 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #320 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def findMin(bi: Bimap[_coconut_typevar_A_18, _coconut_typevar_B_18]) -> (_coconut.typing.Tuple[_coconut_typevar_A_18, _coconut_typevar_B_18]):  #320 (line in Coconut source)
    """
    findMin :: Bimap a b -> (a, b)
    -- the pair with the smallest left key
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_Map.findMin)(_nonempty("findMin", bi))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #320 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #328 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def findMinR(bi: Bimap[_coconut_typevar_A_19, _coconut_typevar_B_19]) -> (_coconut.typing.Tuple[_coconut_typevar_B_19, _coconut_typevar_A_19]):  #328 (line in Coconut source)
    """
    findMinR :: Bimap a b -> (b, a)
    -- the pair with the smallest right key, with that first
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(findMin)(twist(bi))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMinR)  #328 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def findMax(bi: Bimap[_coconut_typevar_A_20, _coconut_typevar_B_20]) -> (_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_20]):  #336 (line in Coconut source)
    """
    findMax :: Bimap a b -> (a, b)
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(_Map.findMax)(_nonempty("findMax", bi))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #336 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #343 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def findMaxR(bi: Bimap[_coconut_typevar_A_21, _coconut_typevar_B_21]) -> (_coconut.typing.Tuple[_coconut_typevar_B_21, _coconut_typevar_A_21]):  #343 (line in Coconut source)
    """
    findMaxR :: Bimap a b -> (b, a)
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(findMax)(twist(bi))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMaxR)  #343 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #350 (line in Coconut source)
_coconut_typevar_B_22 = _coconut.typing.TypeVar("_coconut_typevar_B_22", infer_variance=True)  #350 (line in Coconut source)

def deleteFindMin(bi: Bimap[_coconut_typevar_A_22, _coconut_typevar_B_22]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_B_22]), Bimap[_coconut_typevar_A_22, _coconut_typevar_B_22]]):  #350 (line in Coconut source)
    """
    deleteFindMin :: Bimap a b -> ((a, b), Bimap a b)
    """  #353 (line in Coconut source)
    _coconut_where_found_0 = findMin(bi)  #355 (line in Coconut source)


    return (_coconut_where_found_0, delete(_coconut_where_found_0[0], bi))  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #350 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_B_23 = _coconut.typing.TypeVar("_coconut_typevar_B_23", infer_variance=True)  #358 (line in Coconut source)

def deleteFindMinR(bi: Bimap[_coconut_typevar_A_23, _coconut_typevar_B_23]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_B_23, _coconut_typevar_A_23]), Bimap[_coconut_typevar_A_23, _coconut_typevar_B_23]]):  #358 (line in Coconut source)
    """
    deleteFindMinR :: Bimap a b -> ((b, a), Bimap a b)
    """  #361 (line in Coconut source)
    _coconut_where_found_1 = findMinR(bi)  #363 (line in Coconut source)


    return (_coconut_where_found_1, deleteR(_coconut_where_found_1[0], bi))  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMinR)  #358 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #366 (line in Coconut source)
_coconut_typevar_B_24 = _coconut.typing.TypeVar("_coconut_typevar_B_24", infer_variance=True)  #366 (line in Coconut source)

def deleteFindMax(bi: Bimap[_coconut_typevar_A_24, _coconut_typevar_B_24]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_B_24]), Bimap[_coconut_typevar_A_24, _coconut_typevar_B_24]]):  #366 (line in Coconut source)
    """
    deleteFindMax :: Bimap a b -> ((a, b), Bimap a b)
    """  #369 (line in Coconut source)
    _coconut_where_found_2 = findMax(bi)  #371 (line in Coconut source)


    return (_coconut_where_found_2, delete(_coconut_where_found_2[0], bi))  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #366 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #374 (line in Coconut source)
_coconut_typevar_B_25 = _coconut.typing.TypeVar("_coconut_typevar_B_25", infer_variance=True)  #374 (line in Coconut source)

def deleteFindMaxR(bi: Bimap[_coconut_typevar_A_25, _coconut_typevar_B_25]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_B_25, _coconut_typevar_A_25]), Bimap[_coconut_typevar_A_25, _coconut_typevar_B_25]]):  #374 (line in Coconut source)
    """
    deleteFindMaxR :: Bimap a b -> ((b, a), Bimap a b)
    """  #377 (line in Coconut source)
    _coconut_where_found_3 = findMaxR(bi)  #379 (line in Coconut source)


    return (_coconut_where_found_3, deleteR(_coconut_where_found_3[0], bi))  #378 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMaxR)  #374 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_B_26 = _coconut.typing.TypeVar("_coconut_typevar_B_26", infer_variance=True)  #382 (line in Coconut source)

def deleteMin(bi: Bimap[_coconut_typevar_A_26, _coconut_typevar_B_26]) -> Bimap[_coconut_typevar_A_26, _coconut_typevar_B_26]:  #382 (line in Coconut source)
    """
    deleteMin :: Bimap a b -> Bimap a b
    """  #385 (line in Coconut source)
    return deleteFindMin(bi)[1]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #382 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_B_27 = _coconut.typing.TypeVar("_coconut_typevar_B_27", infer_variance=True)  #389 (line in Coconut source)

def deleteMinR(bi: Bimap[_coconut_typevar_A_27, _coconut_typevar_B_27]) -> Bimap[_coconut_typevar_A_27, _coconut_typevar_B_27]:  #389 (line in Coconut source)
    """
    deleteMinR :: Bimap a b -> Bimap a b
    """  #392 (line in Coconut source)
    return deleteFindMinR(bi)[1]  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMinR)  #389 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_B_28 = _coconut.typing.TypeVar("_coconut_typevar_B_28", infer_variance=True)  #396 (line in Coconut source)

def deleteMax(bi: Bimap[_coconut_typevar_A_28, _coconut_typevar_B_28]) -> Bimap[_coconut_typevar_A_28, _coconut_typevar_B_28]:  #396 (line in Coconut source)
    """
    deleteMax :: Bimap a b -> Bimap a b
    """  #399 (line in Coconut source)
    return deleteFindMax(bi)[1]  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #396 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #403 (line in Coconut source)
_coconut_typevar_B_29 = _coconut.typing.TypeVar("_coconut_typevar_B_29", infer_variance=True)  #403 (line in Coconut source)

def deleteMaxR(bi: Bimap[_coconut_typevar_A_29, _coconut_typevar_B_29]) -> Bimap[_coconut_typevar_A_29, _coconut_typevar_B_29]:  #403 (line in Coconut source)
    """
    deleteMaxR :: Bimap a b -> Bimap a b
    """  #406 (line in Coconut source)
    return deleteFindMaxR(bi)[1]  #407 (line in Coconut source)


# Filtering, mapping, and folding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMaxR)  #403 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #413 (line in Coconut source)
_coconut_typevar_B_30 = _coconut.typing.TypeVar("_coconut_typevar_B_30", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_30, _coconut_typevar_B_30], bool], bi: Bimap[_coconut_typevar_A_30, _coconut_typevar_B_30]) -> Bimap[_coconut_typevar_A_30, _coconut_typevar_B_30]:  #413 (line in Coconut source)
    """
    filter :: (a -> b -> Bool) -> Bimap a b -> Bimap a b
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(_from_unique)((pair for pair in bi.left.items() if pred(*pair)))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #413 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def _from_unique(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Bimap:  #420 (line in Coconut source)
    """fromList, for pairs with all different keys on both sides."""  #421 (line in Coconut source)
    _coconut_where_items_0 = list(pairs)  #423 (line in Coconut source)


    return _coconut_tail_call_of(Bimap)(_Map.fromList(_coconut_where_items_0), _Map.fromList(((y, x) for x, y in _coconut_where_items_0)))  #422 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_unique)  #420 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #426 (line in Coconut source)
_coconut_typevar_B_31 = _coconut.typing.TypeVar("_coconut_typevar_B_31", infer_variance=True)  #426 (line in Coconut source)

def partition(  #426 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_B_31], bool],  #427 (line in Coconut source)
    bi: Bimap[_coconut_typevar_A_31, _coconut_typevar_B_31]) -> (  #428 (line in Coconut source)
    _coconut.typing.Tuple[Bimap[_coconut_typevar_A_31, _coconut_typevar_B_31], Bimap[_coconut_typevar_A_31, _coconut_typevar_B_31]]):  #429 (line in Coconut source)
    """
    partition :: (a -> b -> Bool) -> Bimap a b -> (Bimap a b, Bimap a b)
    """  #432 (line in Coconut source)
    return (filter(pred, bi), filter(lambda x, y: not pred(x, y), bi))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #426 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #436 (line in Coconut source)
_coconut_typevar_B_32 = _coconut.typing.TypeVar("_coconut_typevar_B_32", infer_variance=True)  #436 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #436 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_32], _coconut_typevar_C_1], bi: Bimap[_coconut_typevar_A_32, _coconut_typevar_B_32]) -> Bimap[_coconut_typevar_C_1, _coconut_typevar_B_32]:  #436 (line in Coconut source)
    """
    map :: Ord c => (a -> c) -> Bimap a b -> Bimap c b
    -- over the left keys (if func makes two of them the same, the pair of the
    --  larger one stays; in Haskell, the result is then invalid)
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(((func(x), y) for x, y in bi.left.items()))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #436 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #445 (line in Coconut source)
_coconut_typevar_B_33 = _coconut.typing.TypeVar("_coconut_typevar_B_33", infer_variance=True)  #445 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #445 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def mapR(func: _coconut.typing.Callable[[_coconut_typevar_B_33], _coconut_typevar_C_2], bi: Bimap[_coconut_typevar_A_33, _coconut_typevar_B_33]) -> Bimap[_coconut_typevar_A_33, _coconut_typevar_C_2]:  #445 (line in Coconut source)
    """
    mapR :: Ord c => (b -> c) -> Bimap a b -> Bimap a c
    -- over the right keys
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_builtin_partial(map, func))))(bi)  #450 (line in Coconut source)


#: mapMonotonic :: (a -> c) -> Bimap a b -> Bimap c b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapR)  #445 (line in Coconut source)


mapMonotonic = map  #454 (line in Coconut source)
#: mapMonotonicR :: (b -> c) -> Bimap a b -> Bimap a c
mapMonotonicR = mapR  #456 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_B_34 = _coconut.typing.TypeVar("_coconut_typevar_B_34", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_A_34, _coconut_typevar_B_34, _coconut_typevar_C_3], _coconut_typevar_C_3], z: _coconut_typevar_C_3, bi: Bimap[_coconut_typevar_A_34, _coconut_typevar_B_34]) -> _coconut_typevar_C_3:  #459 (line in Coconut source)
    """
    fold :: (a -> b -> c -> c) -> c -> Bimap a b -> c
    -- a right fold over the pairs, in order of the left keys
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(_foldr)(lambda pair, acc: func(*pair, acc), z, toList(bi))  #464 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #459 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #470 (line in Coconut source)
_coconut_typevar_B_35 = _coconut.typing.TypeVar("_coconut_typevar_B_35", infer_variance=True)  #470 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def fromList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_35, _coconut_typevar_B_35])]) -> Bimap[_coconut_typevar_A_35, _coconut_typevar_B_35]:  #470 (line in Coconut source)
    """
    fromList :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    -- a pair replaces any earlier ones that share a key with it
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(_from_list)(lambda bi, pair: insert(*pair, bi), list(pairs))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #470 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def _from_list(  #478 (line in Coconut source)
    step: _coconut.typing.Callable[[Bimap, (_coconut.typing.Tuple[T.Any, T.Any])], Bimap],  #479 (line in Coconut source)
    pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]  #480 (line in Coconut source)
    ) -> Bimap:  #481 (line in Coconut source)
    """Inserts the pairs one by one, but only if some of them share a key, as that takes quadratic time."""  #482 (line in Coconut source)
    _coconut_where_lefts_0 = [x for x, _ in pairs]  #488 (line in Coconut source)
    _coconut_where_rights_0 = [y for _, y in pairs]  #489 (line in Coconut source)


    if len(set(_coconut_where_lefts_0)) == len(pairs) == len(set(_coconut_where_rights_0)):  #485 (line in Coconut source)
        return _coconut_tail_call_of(_from_unique)(pairs)  #484 (line in Coconut source)
    return reduce(step, pairs, empty)  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #478 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_B_36 = _coconut.typing.TypeVar("_coconut_typevar_B_36", infer_variance=True)  #492 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def fromAList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_36, _coconut_typevar_B_36])]) -> Bimap[_coconut_typevar_A_36, _coconut_typevar_B_36]:  #492 (line in Coconut source)
    """
    fromAList :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    -- fromList, but the earlier pairs stay
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_from_list)(lambda bi, pair: tryInsert(*pair, bi), list(pairs))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAList)  #492 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #500 (line in Coconut source)
_coconut_typevar_B_37 = _coconut.typing.TypeVar("_coconut_typevar_B_37", infer_variance=True)  #500 (line in Coconut source)

@_coconut_tco  #504 (line in Coconut source)
def fromAscPairList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_37, _coconut_typevar_B_37])]) -> Bimap[_coconut_typevar_A_37, _coconut_typevar_B_37]:  #500 (line in Coconut source)
    """
    fromAscPairList :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    -- raises an ErrorCall unless both sides are in strictly ascending order
    """  #504 (line in Coconut source)
    _coconut_where_items_1: T.List[T.Any] = list(pairs)  #508 (line in Coconut source)
    _coconut_where_ascending_0 = all(  #509 (line in Coconut source)
        (x1 < x2 and y1 < y2 for (x1, y1), (x2, y2) in zip(_coconut_where_items_1, _coconut_where_items_1[1:])))  #510 (line in Coconut source)


    if _coconut_where_ascending_0:  #505 (line in Coconut source)
        return _coconut_tail_call_of(fromAscPairListUnchecked)(_coconut_where_items_1)  #505 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #505 (line in Coconut source)
        "Data.Bimap.fromAscPairList: list not correctly ascending")  #506 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAscPairList)  #500 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #514 (line in Coconut source)
_coconut_typevar_B_38 = _coconut.typing.TypeVar("_coconut_typevar_B_38", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #517 (line in Coconut source)
def fromAscPairListUnchecked(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_38, _coconut_typevar_B_38])]) -> Bimap[_coconut_typevar_A_38, _coconut_typevar_B_38]:  #514 (line in Coconut source)
    """
    fromAscPairListUnchecked :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(_from_unique)(pairs)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAscPairListUnchecked)  #514 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #521 (line in Coconut source)
_coconut_typevar_B_39 = _coconut.typing.TypeVar("_coconut_typevar_B_39", infer_variance=True)  #521 (line in Coconut source)

@_coconut_tco  #525 (line in Coconut source)
def toList(bi: Bimap[_coconut_typevar_A_39, _coconut_typevar_B_39]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_39, _coconut_typevar_B_39])]:  #521 (line in Coconut source)
    """
    toList :: Bimap a b -> [(a, b)]
    -- in order of the left keys
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(_Map.toList)(bi.left)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #521 (line in Coconut source)


toAscList = toList  #529 (line in Coconut source)
assocs = toList  #530 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #533 (line in Coconut source)
_coconut_typevar_B_40 = _coconut.typing.TypeVar("_coconut_typevar_B_40", infer_variance=True)  #533 (line in Coconut source)

@_coconut_tco  #537 (line in Coconut source)
def toAscListR(bi: Bimap[_coconut_typevar_A_40, _coconut_typevar_B_40]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_B_40, _coconut_typevar_A_40])]:  #533 (line in Coconut source)
    """
    toAscListR :: Bimap a b -> [(b, a)]
    -- in order of the right keys, with those first
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(_Map.toList)(bi.right)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAscListR)  #533 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #541 (line in Coconut source)

@_coconut_tco  #544 (line in Coconut source)
def keys(bi: Bimap[_coconut_typevar_A_41, T.Any]) -> T.List[_coconut_typevar_A_41]:  #541 (line in Coconut source)
    """
    keys :: Bimap a b -> [a]
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keys)(bi.left)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #541 (line in Coconut source)


_coconut_typevar_B_41 = _coconut.typing.TypeVar("_coconut_typevar_B_41", infer_variance=True)  #548 (line in Coconut source)

@_coconut_tco  #551 (line in Coconut source)
def keysR(bi: Bimap[T.Any, _coconut_typevar_B_41]) -> T.List[_coconut_typevar_B_41]:  #548 (line in Coconut source)
    """
    keysR :: Bimap a b -> [b]
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keys)(bi.right)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysR)  #548 (line in Coconut source)


elems = keysR  #555 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #558 (line in Coconut source)
_coconut_typevar_B_42 = _coconut.typing.TypeVar("_coconut_typevar_B_42", infer_variance=True)  #558 (line in Coconut source)

def toMap(bi: Bimap[_coconut_typevar_A_42, _coconut_typevar_B_42]) -> T.Mapping[_coconut_typevar_A_42, _coconut_typevar_B_42]:  #558 (line in Coconut source)
    """
    toMap :: Bimap a b -> Map a b
    """  #561 (line in Coconut source)
    return bi.left  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #558 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #565 (line in Coconut source)
_coconut_typevar_B_43 = _coconut.typing.TypeVar("_coconut_typevar_B_43", infer_variance=True)  #565 (line in Coconut source)

def toMapR(bi: Bimap[_coconut_typevar_A_43, _coconut_typevar_B_43]) -> T.Mapping[_coconut_typevar_B_43, _coconut_typevar_A_43]:  #565 (line in Coconut source)
    """
    toMapR :: Bimap a b -> Map b a
    """  #568 (line in Coconut source)
    return bi.right  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMapR)  #565 (line in Coconut source)


def valid(bi: Bimap[T.Any, T.Any]) -> bool:  #572 (line in Coconut source)
    """
    valid :: (Ord a, Ord b) => Bimap a b -> Bool
    -- whether the two sides agree, as they always do unless
    --  fromAscPairListUnchecked was given something else
    """  #577 (line in Coconut source)
    return (  #578 (line in Coconut source)
        _Map.valid(bi.left)  #579 (line in Coconut source)
        and _Map.valid(bi.right)  #580 (line in Coconut source)
        and bi.left == _coconut_frozendict({x: y for y, x in bi.right.items()}))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #572 (line in Coconut source)


__all__ = [  #585 (line in Coconut source)
    "Bimap",  #586 (line in Coconut source)
    "empty",  #587 (line in Coconut source)
    "twist",  #588 (line in Coconut source)
    "twisted",  #589 (line in Coconut source)
    "null",  #590 (line in Coconut source)
    "size",  #591 (line in Coconut source)
    "member",  #592 (line in Coconut source)
    "memberR",  #593 (line in Coconut source)
    "notMember",  #594 (line in Coconut source)
    "notMemberR",  #595 (line in Coconut source)
    "pairMember",  #596 (line in Coconut source)
    "pairNotMember",  #597 (line in Coconut source)
    "lookup",  #598 (line in Coconut source)
    "lookupR",  #599 (line in Coconut source)
    "singleton",  #600 (line in Coconut source)
    "insert",  #601 (line in Coconut source)
    "tryInsert",  #602 (line in Coconut source)
    "delete",  #603 (line in Coconut source)
    "deleteR",  #604 (line in Coconut source)
    "adjust",  #605 (line in Coconut source)
    "adjustR",  #606 (line in Coconut source)
    "adjustWithKey",  #607 (line in Coconut source)
    "adjustWithKeyR",  #608 (line in Coconut source)
    "update",  #609 (line in Coconut source)
    "updateR",  #610 (line in Coconut source)
    "updateWithKey",  #611 (line in Coconut source)
    "updateWithKeyR",  #612 (line in Coconut source)
    "findMin",  #613 (line in Coconut source)
    "findMinR",  #614 (line in Coconut source)
    "findMax",  #615 (line in Coconut source)
    "findMaxR",  #616 (line in Coconut source)
    "deleteFindMin",  #617 (line in Coconut source)
    "deleteFindMinR",  #618 (line in Coconut source)
    "deleteFindMax",  #619 (line in Coconut source)
    "deleteFindMaxR",  #620 (line in Coconut source)
    "deleteMin",  #621 (line in Coconut source)
    "deleteMinR",  #622 (line in Coconut source)
    "deleteMax",  #623 (line in Coconut source)
    "deleteMaxR",  #624 (line in Coconut source)
    "filter",  #625 (line in Coconut source)
    "partition",  #626 (line in Coconut source)
    "map",  #627 (line in Coconut source)
    "mapR",  #628 (line in Coconut source)
    "mapMonotonic",  #629 (line in Coconut source)
    "mapMonotonicR",  #630 (line in Coconut source)
    "fold",  #631 (line in Coconut source)
    "fromList",  #632 (line in Coconut source)
    "fromAList",  #633 (line in Coconut source)
    "fromAscPairList",  #634 (line in Coconut source)
    "fromAscPairListUnchecked",  #635 (line in Coconut source)
    "toList",  #636 (line in Coconut source)
    "toAscList",  #637 (line in Coconut source)
    "assocs",  #638 (line in Coconut source)
    "toAscListR",  #639 (line in Coconut source)
    "keys",  #640 (line in Coconut source)
    "keysR",  #641 (line in Coconut source)
    "elems",  #642 (line in Coconut source)
    "toMap",  #643 (line in Coconut source)
    "toMapR",  #644 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f", "_coconut_op_U21_U3e", "_coconut_op_U21_U3f_U3e"]  #645 (line in Coconut source)
