#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5f9be02a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/MultiSet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MultiSet (the multiset package): sets that count how many times each
element occurs.

    import prelude.Data.MultiSet as MultiSet

    letters = MultiSet.fromList("mississippi")
    MultiSet.occur("s", letters) == 4
    MultiSet.toOccurList(letters) == [("i", 4), ("m", 1), ("p", 2), ("s", 4)]
    toList(MultiSet.fromList([2, 1, 2])) == [1, 2, 2]

A MultiSet is immutable and hashable, unlike Coconut's multiset, so it can be
an element of a Set or of another MultiSet. To convert between the two, use
fromMap(m{1, 1, 2}) and multiset(toMap(ms)). As a Foldable, a MultiSet has each
element as many times as it occurs, and as a Monoid, (<>) adds up the
occurrences.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

import prelude.Data.Map as _Map  #21 (line in Coconut source)
from prelude.base.foldable import foldr as _foldr  #22 (line in Coconut source)
from prelude.base.show import showParen  #23 (line in Coconut source)
from prelude.base.show import showString  #23 (line in Coconut source)
from prelude.base.show import showsPrec  #23 (line in Coconut source)
from prelude.base.show import ShowS  #23 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)


#: how many times something occurs
if TYPE_CHECKING:  #28 (line in Coconut source)
    Occur = _coconut.TypeAliasType("Occur", 'int')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Occur = _coconut_type_alias('Occur', 'int', _coconut.globals())  #28 (line in Coconut source)



# (type checkers take what a data type iterates over from its fields' types)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #79 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_MultiSet(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('occurs',)  #33 (line in Coconut source)
        def __new__(cls, occurs: 'T.Any') -> 'MultiSet[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def occurs(self) -> 'T.Any':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_MultiSet(_coconut.NamedTuple("MultiSet", [("occurs", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
@derive_data_methods  #32 (line in Coconut source)
class MultiSet(_coconut_data_fields_MultiSet[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    data MultiSet a
    -- a Data.Map of how many times each element occurs
    """  #37 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('occurs',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        occurs: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (occurs,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #39 (line in Coconut source)
        return (x for x, n in self.occurs.items() for _ in range(n))  #40 (line in Coconut source)


    def __len__(self) -> int:  #43 (line in Coconut source)
        return sum(self.occurs.values())  #43 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #45 (line in Coconut source)
        return list(self)[i]  #45 (line in Coconut source)


    def __bool__(self) -> bool:  #47 (line in Coconut source)
        return bool(self.occurs)  #47 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #49 (line in Coconut source)
        return x in self.occurs  #49 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #51 (line in Coconut source)
        return ((isinstance)(other, MultiSet) and self.occurs == other.occurs)  #52 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #55 (line in Coconut source)
        return not self == other  #55 (line in Coconut source)


    def __hash__(self) -> int:  #57 (line in Coconut source)
        return hash(self.occurs)  #57 (line in Coconut source)

    # (as in Haskell, these compare the occurrences in order; isSubsetOf is
    #  the comparison that Python's sets use < for)


    def __lt__(self, other: T.Any) -> bool:  #62 (line in Coconut source)
        return toOccurList(self) < toOccurList(other)  #62 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #64 (line in Coconut source)
        return toOccurList(self) <= toOccurList(other)  #64 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #66 (line in Coconut source)
        return toOccurList(self) > toOccurList(other)  #66 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #68 (line in Coconut source)
        return toOccurList(self) >= toOccurList(other)  #68 (line in Coconut source)


    def __repr__(self) -> str:  #70 (line in Coconut source)
        return f"fromOccurList({toOccurList(self)!r})"  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #72 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #73 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, toOccurList(self)), (showString("fromOccurList "), 0, False)))  #74 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #77 (line in Coconut source)
        return list(self)  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __mappend__(self, other: MultiSet[_coconut_typevar_B_0]) -> MultiSet[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(union)(self, other)  #79 (line in Coconut source)


    @staticmethod  #81 (line in Coconut source)
    def __mempty__() -> MultiSet[T.Any]:  #82 (line in Coconut source)
        return empty  #82 (line in Coconut source)


    #: empty :: MultiSet a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('occurs',))  #82 (line in Coconut source)

empty: MultiSet[T.Any] = MultiSet(_coconut_frozendict())  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


# Querying:


def null(ms: MultiSet[T.Any]) -> bool:  #92 (line in Coconut source)
    """
    null :: MultiSet a -> Bool
    """  #95 (line in Coconut source)
    return not ms.occurs  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #92 (line in Coconut source)


def size(ms: MultiSet[T.Any]) -> int:  #99 (line in Coconut source)
    """
    size :: MultiSet a -> Occur
    -- counting every occurrence
    """  #103 (line in Coconut source)
    return len(ms)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #99 (line in Coconut source)


def distinctSize(ms: MultiSet[T.Any]) -> int:  #107 (line in Coconut source)
    """
    distinctSize :: MultiSet a -> Occur
    -- the number of different elements
    """  #111 (line in Coconut source)
    return len(ms.occurs)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctSize)  #107 (line in Coconut source)


def member(x: T.Any, ms: MultiSet[T.Any]) -> bool:  #115 (line in Coconut source)
    """
    member :: Ord a => a -> MultiSet a -> Bool
    """  #118 (line in Coconut source)
    return x in ms  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #115 (line in Coconut source)


def notMember(x: T.Any, ms: MultiSet[T.Any]) -> bool:  #122 (line in Coconut source)
    """
    notMember :: Ord a => a -> MultiSet a -> Bool
    """  #125 (line in Coconut source)
    return x not in ms  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def occur(x: T.Any, ms: MultiSet[T.Any]) -> int:  #129 (line in Coconut source)
    """
    occur :: Ord a => a -> MultiSet a -> Occur
    -- how many times x occurs, which is 0 if it isn't there
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(ms.occurs.get)(x, 0)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(occur)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def isSubsetOf(ms1: MultiSet[T.Any], ms2: MultiSet[T.Any]) -> bool:  #137 (line in Coconut source)
    """
    isSubsetOf :: Ord a => MultiSet a -> MultiSet a -> Bool
    -- whether everything in ms1 occurs at least as many times in ms2
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_Map.isSubmapOfBy)((_coconut.operator.le), ms1.occurs, ms2.occurs)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def isProperSubsetOf(ms1: MultiSet[T.Any], ms2: MultiSet[T.Any]) -> bool:  #145 (line in Coconut source)
    """
    isProperSubsetOf :: Ord a => MultiSet a -> MultiSet a -> Bool
    -- isSubsetOf for two MultiSets that aren't equal
    """  #149 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        return ms1 != ms2 and (isSubsetOf)(ms1, ms2)  #150 (line in Coconut source)
    else:  #150 (line in Coconut source)
        _coconut_tail_operand_0 = ms1 != ms2  #150 (line in Coconut source)
        if not _coconut_tail_operand_0:  #150 (line in Coconut source)
            return _coconut_tail_operand_0  #150 (line in Coconut source)
        return _coconut_tail_call_of((isSubsetOf))(ms1, ms2)  #150 (line in Coconut source)



# Changing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #145 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def singleton(x: _coconut_typevar_A_1) -> MultiSet[_coconut_typevar_A_1]:  #156 (line in Coconut source)
    """
    singleton :: a -> MultiSet a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_coconut_frozendict({x: 1}))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #156 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def insert(x: _coconut_typevar_A_2, ms: MultiSet[_coconut_typevar_A_2]) -> MultiSet[_coconut_typevar_A_2]:  #163 (line in Coconut source)
    """
    insert :: Ord a => a -> MultiSet a -> MultiSet a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(insertMany)(x, 1, ms)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #163 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def insertMany(x: _coconut_typevar_A_3, n: int, ms: MultiSet[_coconut_typevar_A_3]) -> MultiSet[_coconut_typevar_A_3]:  #170 (line in Coconut source)
    """
    insertMany :: Ord a => a -> Occur -> MultiSet a -> MultiSet a
    -- inserts x n times, or deletes it -n times if n is negative
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.alter(lambda old: _positive(maybe(0, ident, old) + n), x, ms.occurs))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _positive(n: int) -> Maybe[int]:  #178 (line in Coconut source)
    if n > 0:  #178 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n)  #178 (line in Coconut source)
    return nothing  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positive)  #178 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def delete(x: T.Any, ms: MultiSet[_coconut_typevar_A_4]) -> MultiSet[_coconut_typevar_A_4]:  #181 (line in Coconut source)
    """
    delete :: Ord a => a -> MultiSet a -> MultiSet a
    -- deletes one occurrence of x, if there is one
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(deleteMany)(x, 1, ms)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #181 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def deleteMany(x: T.Any, n: int, ms: MultiSet[_coconut_typevar_A_5]) -> MultiSet[_coconut_typevar_A_5]:  #189 (line in Coconut source)
    """
    deleteMany :: Ord a => a -> Occur -> MultiSet a -> MultiSet a
    -- deletes up to n occurrences of x
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(insertMany)(x, -n, ms)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMany)  #189 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def deleteAll(x: T.Any, ms: MultiSet[_coconut_typevar_A_6]) -> MultiSet[_coconut_typevar_A_6]:  #197 (line in Coconut source)
    """
    deleteAll :: Ord a => a -> MultiSet a -> MultiSet a
    -- deletes every occurrence of x
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.delete(x, ms.occurs))  #202 (line in Coconut source)


# Combining:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAll)  #197 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def union(ms1: MultiSet[_coconut_typevar_A_7], ms2: MultiSet[_coconut_typevar_A_7]) -> MultiSet[_coconut_typevar_A_7]:  #208 (line in Coconut source)
    """
    union :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- adds up the occurrences: something in ms1 and in ms2 is there twice
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.unionWith((_coconut.operator.add), ms1.occurs, ms2.occurs))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #208 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def unions(mss: _coconut.typing.Iterable[MultiSet[_coconut_typevar_A_8]]) -> MultiSet[_coconut_typevar_A_8]:  #216 (line in Coconut source)
    """
    unions :: Ord a => [MultiSet a] -> MultiSet a
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)((item for ms in mss for item in ms.occurs.items()))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #216 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def maxUnion(ms1: MultiSet[_coconut_typevar_A_9], ms2: MultiSet[_coconut_typevar_A_9]) -> MultiSet[_coconut_typevar_A_9]:  #223 (line in Coconut source)
    """
    maxUnion :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- each element as many times as in the one where it occurs the most
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.unionWith(max, ms1.occurs, ms2.occurs))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxUnion)  #223 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def difference(ms1: MultiSet[_coconut_typevar_A_10], ms2: MultiSet[T.Any]) -> MultiSet[_coconut_typevar_A_10]:  #231 (line in Coconut source)
    """
    difference :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- deletes each occurrence in ms2 from ms1 (\\\\ can't be a Coconut operator)
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.differenceWith(lambda n, m: _positive(n - m), ms1.occurs, ms2.occurs))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #231 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def intersection(ms1: MultiSet[_coconut_typevar_A_11], ms2: MultiSet[T.Any]) -> MultiSet[_coconut_typevar_A_11]:  #239 (line in Coconut source)
    """
    intersection :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- each element as many times as in the one where it occurs the least
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.intersectionWith(min, ms1.occurs, ms2.occurs))  #244 (line in Coconut source)


# Filtering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #239 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], ms: MultiSet[_coconut_typevar_A_12]) -> MultiSet[_coconut_typevar_A_12]:  #250 (line in Coconut source)
    """
    filter :: (a -> Bool) -> MultiSet a -> MultiSet a
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.filterKeys(pred, ms.occurs))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #250 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #257 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], ms: MultiSet[_coconut_typevar_A_13]) -> (_coconut.typing.Tuple[MultiSet[_coconut_typevar_A_13], MultiSet[_coconut_typevar_A_13]]):  #257 (line in Coconut source)
    """
    partition :: (a -> Bool) -> MultiSet a -> (MultiSet a, MultiSet a)
    """  #260 (line in Coconut source)
    return (filter(pred, ms), filter(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), ms))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #257 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #264 (line in Coconut source)

def split(x: T.Any, ms: MultiSet[_coconut_typevar_A_14]) -> (_coconut.typing.Tuple[MultiSet[_coconut_typevar_A_14], MultiSet[_coconut_typevar_A_14]]):  #264 (line in Coconut source)
    """
    split :: Ord a => a -> MultiSet a -> (MultiSet a, MultiSet a)
    -- the elements less than x, and the elements greater than x
    """  #268 (line in Coconut source)
    _coconut_where_less_0, _coconut_where___0, _coconut_where_greater_0 = splitOccur(x, ms)  #270 (line in Coconut source)


    return (_coconut_where_less_0, _coconut_where_greater_0)  #269 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #264 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #273 (line in Coconut source)

def splitOccur(x: T.Any, ms: MultiSet[_coconut_typevar_A_15]) -> (_coconut.typing.Tuple[MultiSet[_coconut_typevar_A_15], int, MultiSet[_coconut_typevar_A_15]]):  #273 (line in Coconut source)
    """
    splitOccur :: Ord a => a -> MultiSet a -> (MultiSet a, Occur, MultiSet a)
    -- split, with how many times x occurs
    """  #277 (line in Coconut source)
    _coconut_where_less_1, _coconut_where_greater_1 = _Map.split(x, ms.occurs)  #279 (line in Coconut source)


    # Mapping (each of these calls func once for each different element):


    return (MultiSet(_coconut_where_less_1), occur(x, ms), MultiSet(_coconut_where_greater_1))  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOccur)  #273 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #285 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_B_1], ms: MultiSet[_coconut_typevar_A_16]) -> MultiSet[_coconut_typevar_B_1]:  #285 (line in Coconut source)
    """
    map :: Ord b => (a -> b) -> MultiSet a -> MultiSet b
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((func(x), n) for x, n in ms.occurs.items()))  #289 (line in Coconut source)


#: mapMonotonic :: (a -> b) -> MultiSet a -> MultiSet b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #285 (line in Coconut source)


mapMonotonic = map  #293 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #296 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_17], Maybe[_coconut_typevar_B_2]], ms: MultiSet[_coconut_typevar_A_17]) -> MultiSet[_coconut_typevar_B_2]:  #296 (line in Coconut source)
    """
    mapMaybe :: Ord b => (a -> Maybe b) -> MultiSet a -> MultiSet b
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(  #300 (line in Coconut source)
        ((y.x, n) for x, n in ms.occurs.items() for y in (func(x),) if (isinstance)(y, Just)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #296 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #305 (line in Coconut source)

def mapEither(  #305 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_18], Either[_coconut_typevar_B_3, _coconut_typevar_C_0]],  #306 (line in Coconut source)
    ms: MultiSet[_coconut_typevar_A_18]) -> (  #307 (line in Coconut source)
    _coconut.typing.Tuple[MultiSet[_coconut_typevar_B_3], MultiSet[_coconut_typevar_C_0]]):  #308 (line in Coconut source)
    """
    mapEither :: (Ord b, Ord c) => (a -> Either b c) -> MultiSet a -> (MultiSet b, MultiSet c)
    """  #311 (line in Coconut source)
    _coconut_where_results_0 = [(func(x), n) for x, n in ms.occurs.items()]  #316 (line in Coconut source)


    return (  #312 (line in Coconut source)
        fromOccurList(((y.x, n) for y, n in _coconut_where_results_0 if (isinstance)(y, Left))),  #313 (line in Coconut source)
        fromOccurList(((y.x, n) for y, n in _coconut_where_results_0 if (isinstance)(y, Right))))  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #305 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #319 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Iterable[_coconut_typevar_B_4]], ms: MultiSet[_coconut_typevar_A_19]) -> MultiSet[_coconut_typevar_B_4]:  #319 (line in Coconut source)
    """
    concatMap :: Ord b => (a -> [b]) -> MultiSet a -> MultiSet b
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((y, n) for x, n in ms.occurs.items() for y in func(x)))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #319 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def unionsMap(func: _coconut.typing.Callable[[_coconut_typevar_A_20], MultiSet[_coconut_typevar_B_5]], ms: MultiSet[_coconut_typevar_A_20]) -> MultiSet[_coconut_typevar_B_5]:  #326 (line in Coconut source)
    """
    unionsMap :: Ord b => (a -> MultiSet b) -> MultiSet a -> MultiSet b
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(  #330 (line in Coconut source)
        ((y, n * m) for x, n in ms.occurs.items() for y, m in func(x).occurs.items()))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsMap)  #326 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def bind(ms: MultiSet[_coconut_typevar_A_21], func: _coconut.typing.Callable[[_coconut_typevar_A_21], MultiSet[_coconut_typevar_B_6]]) -> MultiSet[_coconut_typevar_B_6]:  #335 (line in Coconut source)
    """
    bind :: Ord b => MultiSet a -> (a -> MultiSet b) -> MultiSet b
    -- (it can't be a Monad in Haskell, as b has to be an Ord)
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(unionsMap)(func, ms)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind)  #335 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def join(mss: MultiSet[MultiSet[_coconut_typevar_A_22]]) -> MultiSet[_coconut_typevar_A_22]:  #343 (line in Coconut source)
    """
    join :: Ord a => MultiSet (MultiSet a) -> MultiSet a
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(unionsMap)(ident, mss)  #347 (line in Coconut source)


# Folding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #343 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #353 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_A_23, _coconut_typevar_B_7], _coconut_typevar_B_7], z: _coconut_typevar_B_7, ms: MultiSet[_coconut_typevar_A_23]) -> _coconut_typevar_B_7:  #353 (line in Coconut source)
    """
    fold :: (a -> b -> b) -> b -> MultiSet a -> b
    -- a right fold over every occurrence
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_foldr)(func, z, list(ms))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #353 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def foldOccur(func: _coconut.typing.Callable[[_coconut_typevar_A_24, int, _coconut_typevar_B_8], _coconut_typevar_B_8], z: _coconut_typevar_B_8, ms: MultiSet[_coconut_typevar_A_24]) -> _coconut_typevar_B_8:  #361 (line in Coconut source)
    """
    foldOccur :: (a -> Occur -> b -> b) -> b -> MultiSet a -> b
    -- a right fold over the different elements
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_Map.foldrWithKey)(func, z, ms.occurs)  #366 (line in Coconut source)


# The smallest and largest elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOccur)  #361 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #375 (line in Coconut source)
def findMin(ms: MultiSet[_coconut_typevar_A_25]) -> _coconut_typevar_A_25:  #372 (line in Coconut source)
    """
    findMin :: MultiSet a -> a
    """  #375 (line in Coconut source)
    if ms:  #378 (line in Coconut source)
        return _Map.findMin(ms.occurs)[0]  #377 (line in Coconut source)
    return _coconut_tail_call_of(error)("MultiSet.findMin: empty multiset has no minimal element")  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #372 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #386 (line in Coconut source)
def findMax(ms: MultiSet[_coconut_typevar_A_26]) -> _coconut_typevar_A_26:  #383 (line in Coconut source)
    """
    findMax :: MultiSet a -> a
    """  #386 (line in Coconut source)
    if ms:  #389 (line in Coconut source)
        return _Map.findMax(ms.occurs)[0]  #388 (line in Coconut source)
    return _coconut_tail_call_of(error)("MultiSet.findMax: empty multiset has no maximal element")  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #383 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #394 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def deleteMin(ms: MultiSet[_coconut_typevar_A_27]) -> MultiSet[_coconut_typevar_A_27]:  #394 (line in Coconut source)
    """
    deleteMin :: MultiSet a -> MultiSet a
    -- deletes one occurrence of the smallest element
    """  #398 (line in Coconut source)
    if ms:  #399 (line in Coconut source)
        return _coconut_tail_call_of(delete)(findMin(ms), ms)  #399 (line in Coconut source)
    return ms  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #394 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def deleteMax(ms: MultiSet[_coconut_typevar_A_28]) -> MultiSet[_coconut_typevar_A_28]:  #402 (line in Coconut source)
    """
    deleteMax :: MultiSet a -> MultiSet a
    """  #405 (line in Coconut source)
    if ms:  #406 (line in Coconut source)
        return _coconut_tail_call_of(delete)(findMax(ms), ms)  #406 (line in Coconut source)
    return ms  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #402 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def deleteMinAll(ms: MultiSet[_coconut_typevar_A_29]) -> MultiSet[_coconut_typevar_A_29]:  #409 (line in Coconut source)
    """
    deleteMinAll :: MultiSet a -> MultiSet a
    -- deletes every occurrence of the smallest element
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.deleteMin(ms.occurs))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMinAll)  #409 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def deleteMaxAll(ms: MultiSet[_coconut_typevar_A_30]) -> MultiSet[_coconut_typevar_A_30]:  #417 (line in Coconut source)
    """
    deleteMaxAll :: MultiSet a -> MultiSet a
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.deleteMax(ms.occurs))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMaxAll)  #417 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #424 (line in Coconut source)

def deleteFindMin(ms: MultiSet[_coconut_typevar_A_31]) -> (_coconut.typing.Tuple[_coconut_typevar_A_31, MultiSet[_coconut_typevar_A_31]]):  #424 (line in Coconut source)
    """
    deleteFindMin :: MultiSet a -> (a, MultiSet a)
    """  #427 (line in Coconut source)
    return (findMin(ms), deleteMin(ms))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #424 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #431 (line in Coconut source)

def deleteFindMax(ms: MultiSet[_coconut_typevar_A_32]) -> (_coconut.typing.Tuple[_coconut_typevar_A_32, MultiSet[_coconut_typevar_A_32]]):  #431 (line in Coconut source)
    """
    deleteFindMax :: MultiSet a -> (a, MultiSet a)
    """  #434 (line in Coconut source)
    return (findMax(ms), deleteMax(ms))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #431 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def minView(ms: MultiSet[_coconut_typevar_A_33]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_33, MultiSet[_coconut_typevar_A_33]])]:  #438 (line in Coconut source)
    """
    minView :: MultiSet a -> Maybe (a, MultiSet a)
    """  #441 (line in Coconut source)
    if ms:  #442 (line in Coconut source)
        return _coconut_tail_call_of(Just)(deleteFindMin(ms))  #442 (line in Coconut source)
    return nothing  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #438 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #445 (line in Coconut source)

@_coconut_tco  #448 (line in Coconut source)
def maxView(ms: MultiSet[_coconut_typevar_A_34]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_34, MultiSet[_coconut_typevar_A_34]])]:  #445 (line in Coconut source)
    """
    maxView :: MultiSet a -> Maybe (a, MultiSet a)
    """  #448 (line in Coconut source)
    if ms:  #449 (line in Coconut source)
        return _coconut_tail_call_of(Just)(deleteFindMax(ms))  #449 (line in Coconut source)
    return nothing  #449 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #445 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #455 (line in Coconut source)

def toList(ms: MultiSet[_coconut_typevar_A_35]) -> T.List[_coconut_typevar_A_35]:  #455 (line in Coconut source)
    """
    toList :: MultiSet a -> [a]
    -- every occurrence, in ascending order
    """  #459 (line in Coconut source)
    return list(ms)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #455 (line in Coconut source)


toAscList = toList  #463 (line in Coconut source)
elems = toList  #464 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def distinctElems(ms: MultiSet[_coconut_typevar_A_36]) -> T.List[_coconut_typevar_A_36]:  #467 (line in Coconut source)
    """
    distinctElems :: MultiSet a -> [a]
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keys)(ms.occurs)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctElems)  #467 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> MultiSet[_coconut_typevar_A_37]:  #474 (line in Coconut source)
    """
    fromList :: Ord a => [a] -> MultiSet a
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((x, 1) for x in xs))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #474 (line in Coconut source)


fromAscList = fromList  #481 (line in Coconut source)
fromDistinctAscList = fromList  #482 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #485 (line in Coconut source)

@_coconut_tco  #488 (line in Coconut source)
def toOccurList(ms: MultiSet[_coconut_typevar_A_38]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_38, int])]:  #485 (line in Coconut source)
    """
    toOccurList :: MultiSet a -> [(a, Occur)]
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(_Map.toList)(ms.occurs)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOccurList)  #485 (line in Coconut source)


toAscOccurList = toOccurList  #492 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #499 (line in Coconut source)
def fromOccurList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_39, int])]) -> MultiSet[_coconut_typevar_A_39]:  #495 (line in Coconut source)
    """
    fromOccurList :: Ord a => [(a, Occur)] -> MultiSet a
    -- (the occurrences of an element that's there more than once add up)
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.fromListWith((_coconut.operator.add), items))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOccurList)  #495 (line in Coconut source)


fromAscOccurList = fromOccurList  #503 (line in Coconut source)
fromDistinctAscOccurList = fromOccurList  #504 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #507 (line in Coconut source)

def toMap(ms: MultiSet[_coconut_typevar_A_40]) -> T.Mapping[_coconut_typevar_A_40, int]:  #507 (line in Coconut source)
    """
    toMap :: MultiSet a -> Map a Occur
    """  #510 (line in Coconut source)
    return ms.occurs  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #507 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #518 (line in Coconut source)
def fromMap(m: T.Mapping[_coconut_typevar_A_41, int]) -> MultiSet[_coconut_typevar_A_41]:  #514 (line in Coconut source)
    """
    fromMap :: Map a Occur -> MultiSet a
    -- from any mapping, which includes Coconut's multisets
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((x, n) for x, n in m.items() if n > 0))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMap)  #514 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #522 (line in Coconut source)

@_coconut_tco  #526 (line in Coconut source)
def fromOccurMap(m: T.Mapping[_coconut_typevar_A_42, int]) -> MultiSet[_coconut_typevar_A_42]:  #522 (line in Coconut source)
    """
    fromOccurMap :: Map a Occur -> MultiSet a
    -- for a Data.Map that's known to have no occurrences less than 1
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(m)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOccurMap)  #522 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #530 (line in Coconut source)

@_coconut_tco  #533 (line in Coconut source)
def toSet(ms: MultiSet[_coconut_typevar_A_43]) -> T.FrozenSet[_coconut_typevar_A_43]:  #530 (line in Coconut source)
    """
    toSet :: MultiSet a -> Set a
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keysSet)(ms.occurs)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSet)  #530 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #537 (line in Coconut source)

@_coconut_tco  #540 (line in Coconut source)
def fromSet(xs: T.AbstractSet[_coconut_typevar_A_44]) -> MultiSet[_coconut_typevar_A_44]:  #537 (line in Coconut source)
    """
    fromSet :: Set a -> MultiSet a
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(xs)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #537 (line in Coconut source)


def valid(ms: MultiSet[T.Any]) -> bool:  #544 (line in Coconut source)
    """
    valid :: Ord a => MultiSet a -> Bool
    -- whether the elements are in order and occur at least once, which is
    --  always so unless fromOccurMap was given something else
    """  #549 (line in Coconut source)
    return _Map.valid(ms.occurs) and all((n > 0 for n in ms.occurs.values()))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #544 (line in Coconut source)


__all__ = [  #553 (line in Coconut source)
    "Occur",  #554 (line in Coconut source)
    "fromMap",  #555 (line in Coconut source)
    "MultiSet",  #556 (line in Coconut source)
    "empty",  #557 (line in Coconut source)
    "null",  #558 (line in Coconut source)
    "size",  #559 (line in Coconut source)
    "distinctSize",  #560 (line in Coconut source)
    "member",  #561 (line in Coconut source)
    "notMember",  #562 (line in Coconut source)
    "occur",  #563 (line in Coconut source)
    "isSubsetOf",  #564 (line in Coconut source)
    "isProperSubsetOf",  #565 (line in Coconut source)
    "singleton",  #566 (line in Coconut source)
    "insert",  #567 (line in Coconut source)
    "insertMany",  #568 (line in Coconut source)
    "delete",  #569 (line in Coconut source)
    "deleteMany",  #570 (line in Coconut source)
    "deleteAll",  #571 (line in Coconut source)
    "union",  #572 (line in Coconut source)
    "unions",  #573 (line in Coconut source)
    "maxUnion",  #574 (line in Coconut source)
    "difference",  #575 (line in Coconut source)
    "intersection",  #576 (line in Coconut source)
    "filter",  #577 (line in Coconut source)
    "partition",  #578 (line in Coconut source)
    "split",  #579 (line in Coconut source)
    "splitOccur",  #580 (line in Coconut source)
    "map",  #581 (line in Coconut source)
    "mapMonotonic",  #582 (line in Coconut source)
    "mapMaybe",  #583 (line in Coconut source)
    "mapEither",  #584 (line in Coconut source)
    "concatMap",  #585 (line in Coconut source)
    "unionsMap",  #586 (line in Coconut source)
    "bind",  #587 (line in Coconut source)
    "join",  #588 (line in Coconut source)
    "fold",  #589 (line in Coconut source)
    "foldOccur",  #590 (line in Coconut source)
    "findMin",  #591 (line in Coconut source)
    "findMax",  #592 (line in Coconut source)
    "deleteMin",  #593 (line in Coconut source)
    "deleteMax",  #594 (line in Coconut source)
    "deleteMinAll",  #595 (line in Coconut source)
    "deleteMaxAll",  #596 (line in Coconut source)
    "deleteFindMin",  #597 (line in Coconut source)
    "deleteFindMax",  #598 (line in Coconut source)
    "minView",  #599 (line in Coconut source)
    "maxView",  #600 (line in Coconut source)
    "toList",  #601 (line in Coconut source)
    "toAscList",  #602 (line in Coconut source)
    "elems",  #603 (line in Coconut source)
    "distinctElems",  #604 (line in Coconut source)
    "fromList",  #605 (line in Coconut source)
    "fromAscList",  #606 (line in Coconut source)
    "fromDistinctAscList",  #607 (line in Coconut source)
    "toOccurList",  #608 (line in Coconut source)
    "toAscOccurList",  #609 (line in Coconut source)
    "fromOccurList",  #610 (line in Coconut source)
    "fromAscOccurList",  #611 (line in Coconut source)
    "fromDistinctAscOccurList",  #612 (line in Coconut source)
    "toMap",  #613 (line in Coconut source)
    "fromOccurMap",  #614 (line in Coconut source)
    "toSet",  #615 (line in Coconut source)
    "fromSet",  #616 (line in Coconut source)
    "valid"]  #617 (line in Coconut source)
