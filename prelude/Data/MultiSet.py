#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac85252b

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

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
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_MultiSet(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('occurs',)  #33 (line in Coconut source)
        def __new__(cls, occurs: 'T.Any') -> 'MultiSet[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def occurs(self) -> 'T.Any':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_MultiSet(_coconut.typing.NamedTuple("MultiSet", [("occurs", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (occurs,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #39 (line in Coconut source)
        return (x for x, n in self.occurs.items() for _ in range(n))  #39 (line in Coconut source)


    def __len__(self) -> int:  #41 (line in Coconut source)
        return sum(self.occurs.values())  #41 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #43 (line in Coconut source)
        return list(self)[i]  #43 (line in Coconut source)


    def __bool__(self) -> bool:  #45 (line in Coconut source)
        return bool(self.occurs)  #45 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #47 (line in Coconut source)
        return x in self.occurs  #47 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #49 (line in Coconut source)
        return (isinstance)(other, MultiSet) and self.occurs == other.occurs  #49 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #51 (line in Coconut source)
        return not self == other  #51 (line in Coconut source)


    def __hash__(self) -> int:  #53 (line in Coconut source)
        return hash(self.occurs)  #53 (line in Coconut source)

# (as in Haskell, these compare the occurrences in order; isSubsetOf is
#  the comparison that Python's sets use < for)


    def __lt__(self, other: T.Any) -> bool:  #58 (line in Coconut source)
        return toOccurList(self) < toOccurList(other)  #58 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #60 (line in Coconut source)
        return toOccurList(self) <= toOccurList(other)  #60 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #62 (line in Coconut source)
        return toOccurList(self) > toOccurList(other)  #62 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #64 (line in Coconut source)
        return toOccurList(self) >= toOccurList(other)  #64 (line in Coconut source)


    def __repr__(self) -> str:  #66 (line in Coconut source)
        return f"fromOccurList({toOccurList(self)!r})"  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #68 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(showsPrec(11, toOccurList(self)), (showString("fromOccurList "), 0, False)))  #69 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #71 (line in Coconut source)
        return list(self)  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __mappend__(self, other: MultiSet[_coconut_typevar_A_0]) -> MultiSet[_coconut_typevar_A_0]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(union)(self, other)  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    def __mempty__() -> MultiSet[T.Any]:  #76 (line in Coconut source)
        return empty  #76 (line in Coconut source)


#: empty :: MultiSet a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('occurs',))  #76 (line in Coconut source)

empty: MultiSet[T.Any] = MultiSet(_coconut_frozendict())  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


# Querying:


def null(ms: MultiSet[T.Any]) -> bool:  #86 (line in Coconut source)
    """
    null :: MultiSet a -> Bool
    """  #89 (line in Coconut source)
    return not ms.occurs  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #86 (line in Coconut source)


def size(ms: MultiSet[T.Any]) -> int:  #93 (line in Coconut source)
    """
    size :: MultiSet a -> Occur
    -- counting every occurrence
    """  #97 (line in Coconut source)
    return len(ms)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #93 (line in Coconut source)


def distinctSize(ms: MultiSet[T.Any]) -> int:  #101 (line in Coconut source)
    """
    distinctSize :: MultiSet a -> Occur
    -- the number of different elements
    """  #105 (line in Coconut source)
    return len(ms.occurs)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctSize)  #101 (line in Coconut source)


def member(x: T.Any, ms: MultiSet[T.Any]) -> bool:  #109 (line in Coconut source)
    """
    member :: Ord a => a -> MultiSet a -> Bool
    """  #112 (line in Coconut source)
    return x in ms  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #109 (line in Coconut source)


def notMember(x: T.Any, ms: MultiSet[T.Any]) -> bool:  #116 (line in Coconut source)
    """
    notMember :: Ord a => a -> MultiSet a -> Bool
    """  #119 (line in Coconut source)
    return x not in ms  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def occur(x: T.Any, ms: MultiSet[T.Any]) -> int:  #123 (line in Coconut source)
    """
    occur :: Ord a => a -> MultiSet a -> Occur
    -- how many times x occurs, which is 0 if it isn't there
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(ms.occurs.get)(x, 0)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(occur)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def isSubsetOf(ms1: MultiSet[T.Any], ms2: MultiSet[T.Any]) -> bool:  #131 (line in Coconut source)
    """
    isSubsetOf :: Ord a => MultiSet a -> MultiSet a -> Bool
    -- whether everything in ms1 occurs at least as many times in ms2
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_Map.isSubmapOfBy)((_coconut.operator.le), ms1.occurs, ms2.occurs)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def isProperSubsetOf(ms1: MultiSet[T.Any], ms2: MultiSet[T.Any]) -> bool:  #139 (line in Coconut source)
    """
    isProperSubsetOf :: Ord a => MultiSet a -> MultiSet a -> Bool
    -- isSubsetOf for two MultiSets that aren't equal
    """  #143 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        return ms1 != ms2 and (isSubsetOf)(ms1, ms2)  #144 (line in Coconut source)
    else:  #144 (line in Coconut source)
        _coconut_tail_operand_0 = ms1 != ms2  #144 (line in Coconut source)
        if not _coconut_tail_operand_0:  #144 (line in Coconut source)
            return _coconut_tail_operand_0  #144 (line in Coconut source)
        return _coconut_tail_call_of((isSubsetOf))(ms1, ms2)  #144 (line in Coconut source)



# Changing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #139 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def singleton(x: _coconut_typevar_A_1) -> MultiSet[_coconut_typevar_A_1]:  #150 (line in Coconut source)
    """
    singleton :: a -> MultiSet a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_coconut_frozendict({x: 1}))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #150 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def insert(x: _coconut_typevar_A_2, ms: MultiSet[_coconut_typevar_A_2]) -> MultiSet[_coconut_typevar_A_2]:  #157 (line in Coconut source)
    """
    insert :: Ord a => a -> MultiSet a -> MultiSet a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(insertMany)(x, 1, ms)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #157 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def insertMany(x: _coconut_typevar_A_3, n: int, ms: MultiSet[_coconut_typevar_A_3]) -> MultiSet[_coconut_typevar_A_3]:  #164 (line in Coconut source)
    """
    insertMany :: Ord a => a -> Occur -> MultiSet a -> MultiSet a
    -- inserts x n times, or deletes it -n times if n is negative
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.alter(lambda old: _positive(maybe(0, ident, old) + n), x, ms.occurs))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMany)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _positive(n: int) -> Maybe[int]:  #172 (line in Coconut source)
    if n > 0:  #172 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n)  #172 (line in Coconut source)
    return nothing  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positive)  #172 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def delete(x: T.Any, ms: MultiSet[_coconut_typevar_A_4]) -> MultiSet[_coconut_typevar_A_4]:  #175 (line in Coconut source)
    """
    delete :: Ord a => a -> MultiSet a -> MultiSet a
    -- deletes one occurrence of x, if there is one
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(deleteMany)(x, 1, ms)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #175 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def deleteMany(x: T.Any, n: int, ms: MultiSet[_coconut_typevar_A_5]) -> MultiSet[_coconut_typevar_A_5]:  #183 (line in Coconut source)
    """
    deleteMany :: Ord a => a -> Occur -> MultiSet a -> MultiSet a
    -- deletes up to n occurrences of x
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(insertMany)(x, -n, ms)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMany)  #183 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def deleteAll(x: T.Any, ms: MultiSet[_coconut_typevar_A_6]) -> MultiSet[_coconut_typevar_A_6]:  #191 (line in Coconut source)
    """
    deleteAll :: Ord a => a -> MultiSet a -> MultiSet a
    -- deletes every occurrence of x
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.delete(x, ms.occurs))  #196 (line in Coconut source)


# Combining:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAll)  #191 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def union(ms1: MultiSet[_coconut_typevar_A_7], ms2: MultiSet[_coconut_typevar_A_7]) -> MultiSet[_coconut_typevar_A_7]:  #202 (line in Coconut source)
    """
    union :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- adds up the occurrences: something in ms1 and in ms2 is there twice
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.unionWith((_coconut.operator.add), ms1.occurs, ms2.occurs))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #202 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def unions(mss: _coconut.typing.Iterable[MultiSet[_coconut_typevar_A_8]]) -> MultiSet[_coconut_typevar_A_8]:  #210 (line in Coconut source)
    """
    unions :: Ord a => [MultiSet a] -> MultiSet a
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)((item for ms in mss for item in ms.occurs.items()))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #210 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def maxUnion(ms1: MultiSet[_coconut_typevar_A_9], ms2: MultiSet[_coconut_typevar_A_9]) -> MultiSet[_coconut_typevar_A_9]:  #217 (line in Coconut source)
    """
    maxUnion :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- each element as many times as in the one where it occurs the most
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.unionWith(max, ms1.occurs, ms2.occurs))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxUnion)  #217 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def difference(ms1: MultiSet[_coconut_typevar_A_10], ms2: MultiSet[T.Any]) -> MultiSet[_coconut_typevar_A_10]:  #225 (line in Coconut source)
    """
    difference :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- deletes each occurrence in ms2 from ms1 (\\\\ can't be a Coconut operator)
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.differenceWith(lambda n, m: _positive(n - m), ms1.occurs, ms2.occurs))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #225 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def intersection(ms1: MultiSet[_coconut_typevar_A_11], ms2: MultiSet[T.Any]) -> MultiSet[_coconut_typevar_A_11]:  #233 (line in Coconut source)
    """
    intersection :: Ord a => MultiSet a -> MultiSet a -> MultiSet a
    -- each element as many times as in the one where it occurs the least
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.intersectionWith(min, ms1.occurs, ms2.occurs))  #238 (line in Coconut source)


# Filtering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #233 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], ms: MultiSet[_coconut_typevar_A_12]) -> MultiSet[_coconut_typevar_A_12]:  #244 (line in Coconut source)
    """
    filter :: (a -> Bool) -> MultiSet a -> MultiSet a
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.filterKeys(pred, ms.occurs))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #244 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #251 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], ms: MultiSet[_coconut_typevar_A_13]) -> (_coconut.typing.Tuple[MultiSet[_coconut_typevar_A_13], MultiSet[_coconut_typevar_A_13]]):  #251 (line in Coconut source)
    """
    partition :: (a -> Bool) -> MultiSet a -> (MultiSet a, MultiSet a)
    """  #254 (line in Coconut source)
    return (filter(pred, ms), filter(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), ms))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #251 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #258 (line in Coconut source)

def split(x: T.Any, ms: MultiSet[_coconut_typevar_A_14]) -> (_coconut.typing.Tuple[MultiSet[_coconut_typevar_A_14], MultiSet[_coconut_typevar_A_14]]):  #258 (line in Coconut source)
    """
    split :: Ord a => a -> MultiSet a -> (MultiSet a, MultiSet a)
    -- the elements less than x, and the elements greater than x
    """  #262 (line in Coconut source)
    _coconut_where_less_0, _coconut_where___0, _coconut_where_greater_0 = splitOccur(x, ms)  #264 (line in Coconut source)


    return (_coconut_where_less_0, _coconut_where_greater_0)  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #258 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #267 (line in Coconut source)

def splitOccur(x: T.Any, ms: MultiSet[_coconut_typevar_A_15]) -> (_coconut.typing.Tuple[MultiSet[_coconut_typevar_A_15], int, MultiSet[_coconut_typevar_A_15]]):  #267 (line in Coconut source)
    """
    splitOccur :: Ord a => a -> MultiSet a -> (MultiSet a, Occur, MultiSet a)
    -- split, with how many times x occurs
    """  #271 (line in Coconut source)
    _coconut_where_less_1, _coconut_where_greater_1 = _Map.split(x, ms.occurs)  #273 (line in Coconut source)


# Mapping (each of these calls func once for each different element):


    return (MultiSet(_coconut_where_less_1), occur(x, ms), MultiSet(_coconut_where_greater_1))  #272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOccur)  #267 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_B_0], ms: MultiSet[_coconut_typevar_A_16]) -> MultiSet[_coconut_typevar_B_0]:  #279 (line in Coconut source)
    """
    map :: Ord b => (a -> b) -> MultiSet a -> MultiSet b
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((func(x), n) for x, n in ms.occurs.items()))  #283 (line in Coconut source)


#: mapMonotonic :: (a -> b) -> MultiSet a -> MultiSet b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #279 (line in Coconut source)


mapMonotonic = map  #287 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_17], Maybe[_coconut_typevar_B_1]], ms: MultiSet[_coconut_typevar_A_17]) -> MultiSet[_coconut_typevar_B_1]:  #290 (line in Coconut source)
    """
    mapMaybe :: Ord b => (a -> Maybe b) -> MultiSet a -> MultiSet b
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((y.x, n) for x, n in ms.occurs.items() for y in (func(x),) if (isinstance)(y, Just)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #290 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #297 (line in Coconut source)

def mapEither(func: _coconut.typing.Callable[[_coconut_typevar_A_18], Either[_coconut_typevar_B_2, _coconut_typevar_C_0]], ms: MultiSet[_coconut_typevar_A_18]) -> (_coconut.typing.Tuple[MultiSet[_coconut_typevar_B_2], MultiSet[_coconut_typevar_C_0]]):  #297 (line in Coconut source)
    """
    mapEither :: (Ord b, Ord c) => (a -> Either b c) -> MultiSet a -> (MultiSet b, MultiSet c)
    """  #300 (line in Coconut source)
    _coconut_where_results_0 = [(func(x), n) for x, n in ms.occurs.items()]  #305 (line in Coconut source)


    return (  #301 (line in Coconut source)
        fromOccurList(((y.x, n) for y, n in _coconut_where_results_0 if (isinstance)(y, Left))),  #302 (line in Coconut source)
        fromOccurList(((y.x, n) for y, n in _coconut_where_results_0 if (isinstance)(y, Right))))  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #297 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #308 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #308 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut.typing.Iterable[_coconut_typevar_B_3]], ms: MultiSet[_coconut_typevar_A_19]) -> MultiSet[_coconut_typevar_B_3]:  #308 (line in Coconut source)
    """
    concatMap :: Ord b => (a -> [b]) -> MultiSet a -> MultiSet b
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((y, n) for x, n in ms.occurs.items() for y in func(x)))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #308 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def unionsMap(func: _coconut.typing.Callable[[_coconut_typevar_A_20], MultiSet[_coconut_typevar_B_4]], ms: MultiSet[_coconut_typevar_A_20]) -> MultiSet[_coconut_typevar_B_4]:  #315 (line in Coconut source)
    """
    unionsMap :: Ord b => (a -> MultiSet b) -> MultiSet a -> MultiSet b
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((y, n * m) for x, n in ms.occurs.items() for y, m in func(x).occurs.items()))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsMap)  #315 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #322 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def bind(ms: MultiSet[_coconut_typevar_A_21], func: _coconut.typing.Callable[[_coconut_typevar_A_21], MultiSet[_coconut_typevar_B_5]]) -> MultiSet[_coconut_typevar_B_5]:  #322 (line in Coconut source)
    """
    bind :: Ord b => MultiSet a -> (a -> MultiSet b) -> MultiSet b
    -- (it can't be a Monad in Haskell, as b has to be an Ord)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(unionsMap)(func, ms)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind)  #322 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def join(mss: MultiSet[MultiSet[_coconut_typevar_A_22]]) -> MultiSet[_coconut_typevar_A_22]:  #330 (line in Coconut source)
    """
    join :: Ord a => MultiSet (MultiSet a) -> MultiSet a
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(unionsMap)(ident, mss)  #334 (line in Coconut source)


# Folding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #330 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #340 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_A_23, _coconut_typevar_B_6], _coconut_typevar_B_6], z: _coconut_typevar_B_6, ms: MultiSet[_coconut_typevar_A_23]) -> _coconut_typevar_B_6:  #340 (line in Coconut source)
    """
    fold :: (a -> b -> b) -> b -> MultiSet a -> b
    -- a right fold over every occurrence
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_foldr)(func, z, list(ms))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #340 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #348 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def foldOccur(func: _coconut.typing.Callable[[_coconut_typevar_A_24, int, _coconut_typevar_B_7], _coconut_typevar_B_7], z: _coconut_typevar_B_7, ms: MultiSet[_coconut_typevar_A_24]) -> _coconut_typevar_B_7:  #348 (line in Coconut source)
    """
    foldOccur :: (a -> Occur -> b -> b) -> b -> MultiSet a -> b
    -- a right fold over the different elements
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(_Map.foldrWithKey)(func, z, ms.occurs)  #353 (line in Coconut source)


# The smallest and largest elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOccur)  #348 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def findMin(ms: MultiSet[_coconut_typevar_A_25]) -> _coconut_typevar_A_25:  #359 (line in Coconut source)
    """
    findMin :: MultiSet a -> a
    """  #362 (line in Coconut source)
    if ms:  #363 (line in Coconut source)
        return _Map.findMin(ms.occurs)[0]  #363 (line in Coconut source)
    return _coconut_tail_call_of(error)("MultiSet.findMin: empty multiset has no minimal element")  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #359 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #366 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def findMax(ms: MultiSet[_coconut_typevar_A_26]) -> _coconut_typevar_A_26:  #366 (line in Coconut source)
    """
    findMax :: MultiSet a -> a
    """  #369 (line in Coconut source)
    if ms:  #370 (line in Coconut source)
        return _Map.findMax(ms.occurs)[0]  #370 (line in Coconut source)
    return _coconut_tail_call_of(error)("MultiSet.findMax: empty multiset has no maximal element")  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #366 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def deleteMin(ms: MultiSet[_coconut_typevar_A_27]) -> MultiSet[_coconut_typevar_A_27]:  #373 (line in Coconut source)
    """
    deleteMin :: MultiSet a -> MultiSet a
    -- deletes one occurrence of the smallest element
    """  #377 (line in Coconut source)
    if ms:  #378 (line in Coconut source)
        return _coconut_tail_call_of(delete)(findMin(ms), ms)  #378 (line in Coconut source)
    return ms  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #373 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #381 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def deleteMax(ms: MultiSet[_coconut_typevar_A_28]) -> MultiSet[_coconut_typevar_A_28]:  #381 (line in Coconut source)
    """
    deleteMax :: MultiSet a -> MultiSet a
    """  #384 (line in Coconut source)
    if ms:  #385 (line in Coconut source)
        return _coconut_tail_call_of(delete)(findMax(ms), ms)  #385 (line in Coconut source)
    return ms  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #381 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def deleteMinAll(ms: MultiSet[_coconut_typevar_A_29]) -> MultiSet[_coconut_typevar_A_29]:  #388 (line in Coconut source)
    """
    deleteMinAll :: MultiSet a -> MultiSet a
    -- deletes every occurrence of the smallest element
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.deleteMin(ms.occurs))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMinAll)  #388 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def deleteMaxAll(ms: MultiSet[_coconut_typevar_A_30]) -> MultiSet[_coconut_typevar_A_30]:  #396 (line in Coconut source)
    """
    deleteMaxAll :: MultiSet a -> MultiSet a
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.deleteMax(ms.occurs))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMaxAll)  #396 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #403 (line in Coconut source)

def deleteFindMin(ms: MultiSet[_coconut_typevar_A_31]) -> (_coconut.typing.Tuple[_coconut_typevar_A_31, MultiSet[_coconut_typevar_A_31]]):  #403 (line in Coconut source)
    """
    deleteFindMin :: MultiSet a -> (a, MultiSet a)
    """  #406 (line in Coconut source)
    return (findMin(ms), deleteMin(ms))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #403 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #410 (line in Coconut source)

def deleteFindMax(ms: MultiSet[_coconut_typevar_A_32]) -> (_coconut.typing.Tuple[_coconut_typevar_A_32, MultiSet[_coconut_typevar_A_32]]):  #410 (line in Coconut source)
    """
    deleteFindMax :: MultiSet a -> (a, MultiSet a)
    """  #413 (line in Coconut source)
    return (findMax(ms), deleteMax(ms))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #410 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def minView(ms: MultiSet[_coconut_typevar_A_33]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_33, MultiSet[_coconut_typevar_A_33]])]:  #417 (line in Coconut source)
    """
    minView :: MultiSet a -> Maybe (a, MultiSet a)
    """  #420 (line in Coconut source)
    if ms:  #421 (line in Coconut source)
        return _coconut_tail_call_of(Just)(deleteFindMin(ms))  #421 (line in Coconut source)
    return nothing  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #417 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def maxView(ms: MultiSet[_coconut_typevar_A_34]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_34, MultiSet[_coconut_typevar_A_34]])]:  #424 (line in Coconut source)
    """
    maxView :: MultiSet a -> Maybe (a, MultiSet a)
    """  #427 (line in Coconut source)
    if ms:  #428 (line in Coconut source)
        return _coconut_tail_call_of(Just)(deleteFindMax(ms))  #428 (line in Coconut source)
    return nothing  #428 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #424 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #434 (line in Coconut source)

def toList(ms: MultiSet[_coconut_typevar_A_35]) -> T.List[_coconut_typevar_A_35]:  #434 (line in Coconut source)
    """
    toList :: MultiSet a -> [a]
    -- every occurrence, in ascending order
    """  #438 (line in Coconut source)
    return list(ms)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #434 (line in Coconut source)


toAscList = toList  #442 (line in Coconut source)
elems = toList  #443 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def distinctElems(ms: MultiSet[_coconut_typevar_A_36]) -> T.List[_coconut_typevar_A_36]:  #446 (line in Coconut source)
    """
    distinctElems :: MultiSet a -> [a]
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keys)(ms.occurs)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctElems)  #446 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> MultiSet[_coconut_typevar_A_37]:  #453 (line in Coconut source)
    """
    fromList :: Ord a => [a] -> MultiSet a
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((x, 1) for x in xs))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #453 (line in Coconut source)


fromAscList = fromList  #460 (line in Coconut source)
fromDistinctAscList = fromList  #461 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def toOccurList(ms: MultiSet[_coconut_typevar_A_38]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_38, int])]:  #464 (line in Coconut source)
    """
    toOccurList :: MultiSet a -> [(a, Occur)]
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(_Map.toList)(ms.occurs)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOccurList)  #464 (line in Coconut source)


toAscOccurList = toOccurList  #471 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def fromOccurList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_39, int])]) -> MultiSet[_coconut_typevar_A_39]:  #474 (line in Coconut source)
    """
    fromOccurList :: Ord a => [(a, Occur)] -> MultiSet a
    -- (the occurrences of an element that's there more than once add up)
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(_Map.fromListWith((_coconut.operator.add), items))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOccurList)  #474 (line in Coconut source)


fromAscOccurList = fromOccurList  #482 (line in Coconut source)
fromDistinctAscOccurList = fromOccurList  #483 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #486 (line in Coconut source)

def toMap(ms: MultiSet[_coconut_typevar_A_40]) -> T.Mapping[_coconut_typevar_A_40, int]:  #486 (line in Coconut source)
    """
    toMap :: MultiSet a -> Map a Occur
    """  #489 (line in Coconut source)
    return ms.occurs  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #486 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #493 (line in Coconut source)

@_coconut_tco  #493 (line in Coconut source)
def fromMap(m: T.Mapping[_coconut_typevar_A_41, int]) -> MultiSet[_coconut_typevar_A_41]:  #493 (line in Coconut source)
    """
    fromMap :: Map a Occur -> MultiSet a
    -- from any mapping, which includes Coconut's multisets
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(fromOccurList)(((x, n) for x, n in m.items() if n > 0))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMap)  #493 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #501 (line in Coconut source)

@_coconut_tco  #501 (line in Coconut source)
def fromOccurMap(m: T.Mapping[_coconut_typevar_A_42, int]) -> MultiSet[_coconut_typevar_A_42]:  #501 (line in Coconut source)
    """
    fromOccurMap :: Map a Occur -> MultiSet a
    -- for a Data.Map that's known to have no occurrences less than 1
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(MultiSet)(m)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOccurMap)  #501 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #509 (line in Coconut source)

@_coconut_tco  #509 (line in Coconut source)
def toSet(ms: MultiSet[_coconut_typevar_A_43]) -> T.FrozenSet[_coconut_typevar_A_43]:  #509 (line in Coconut source)
    """
    toSet :: MultiSet a -> Set a
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keysSet)(ms.occurs)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSet)  #509 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #516 (line in Coconut source)
def fromSet(xs: T.AbstractSet[_coconut_typevar_A_44]) -> MultiSet[_coconut_typevar_A_44]:  #516 (line in Coconut source)
    """
    fromSet :: Set a -> MultiSet a
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(xs)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #516 (line in Coconut source)


def valid(ms: MultiSet[T.Any]) -> bool:  #523 (line in Coconut source)
    """
    valid :: Ord a => MultiSet a -> Bool
    -- whether the elements are in order and occur at least once, which is
    --  always so unless fromOccurMap was given something else
    """  #528 (line in Coconut source)
    return _Map.valid(ms.occurs) and all((n > 0 for n in ms.occurs.values()))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #523 (line in Coconut source)


__all__ = [  #532 (line in Coconut source)
    "Occur",  #533 (line in Coconut source)
    "fromMap",  #534 (line in Coconut source)
    "MultiSet",  #535 (line in Coconut source)
    "empty",  #536 (line in Coconut source)
    "null",  #537 (line in Coconut source)
    "size",  #538 (line in Coconut source)
    "distinctSize",  #539 (line in Coconut source)
    "member",  #540 (line in Coconut source)
    "notMember",  #541 (line in Coconut source)
    "occur",  #542 (line in Coconut source)
    "isSubsetOf",  #543 (line in Coconut source)
    "isProperSubsetOf",  #544 (line in Coconut source)
    "singleton",  #545 (line in Coconut source)
    "insert",  #546 (line in Coconut source)
    "insertMany",  #547 (line in Coconut source)
    "delete",  #548 (line in Coconut source)
    "deleteMany",  #549 (line in Coconut source)
    "deleteAll",  #550 (line in Coconut source)
    "union",  #551 (line in Coconut source)
    "unions",  #552 (line in Coconut source)
    "maxUnion",  #553 (line in Coconut source)
    "difference",  #554 (line in Coconut source)
    "intersection",  #555 (line in Coconut source)
    "filter",  #556 (line in Coconut source)
    "partition",  #557 (line in Coconut source)
    "split",  #558 (line in Coconut source)
    "splitOccur",  #559 (line in Coconut source)
    "map",  #560 (line in Coconut source)
    "mapMonotonic",  #561 (line in Coconut source)
    "mapMaybe",  #562 (line in Coconut source)
    "mapEither",  #563 (line in Coconut source)
    "concatMap",  #564 (line in Coconut source)
    "unionsMap",  #565 (line in Coconut source)
    "bind",  #566 (line in Coconut source)
    "join",  #567 (line in Coconut source)
    "fold",  #568 (line in Coconut source)
    "foldOccur",  #569 (line in Coconut source)
    "findMin",  #570 (line in Coconut source)
    "findMax",  #571 (line in Coconut source)
    "deleteMin",  #572 (line in Coconut source)
    "deleteMax",  #573 (line in Coconut source)
    "deleteMinAll",  #574 (line in Coconut source)
    "deleteMaxAll",  #575 (line in Coconut source)
    "deleteFindMin",  #576 (line in Coconut source)
    "deleteFindMax",  #577 (line in Coconut source)
    "minView",  #578 (line in Coconut source)
    "maxView",  #579 (line in Coconut source)
    "toList",  #580 (line in Coconut source)
    "toAscList",  #581 (line in Coconut source)
    "elems",  #582 (line in Coconut source)
    "distinctElems",  #583 (line in Coconut source)
    "fromList",  #584 (line in Coconut source)
    "fromAscList",  #585 (line in Coconut source)
    "fromDistinctAscList",  #586 (line in Coconut source)
    "toOccurList",  #587 (line in Coconut source)
    "toAscOccurList",  #588 (line in Coconut source)
    "fromOccurList",  #589 (line in Coconut source)
    "fromAscOccurList",  #590 (line in Coconut source)
    "fromDistinctAscOccurList",  #591 (line in Coconut source)
    "toMap",  #592 (line in Coconut source)
    "fromOccurMap",  #593 (line in Coconut source)
    "toSet",  #594 (line in Coconut source)
    "fromSet",  #595 (line in Coconut source)
    "valid"]  #596 (line in Coconut source)
