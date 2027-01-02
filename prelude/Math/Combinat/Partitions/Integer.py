#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcfa47a98

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/Combinat/Partitions/Integer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Partitions.Integer: ways to write a number as a sum, in which
the order doesn't matter.

    from prelude.Math.Combinat.Partitions import Partition, partitions
    len(partitions(5))              # 7
    Partition((5, 4, 1))            # with ascii, a picture of 5, 4, and 1 @s

A Partition holds a tuple of positive ints that don't increase. Its height is
the first (greatest) one, and its width is how many there are, as in the package.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
from functools import lru_cache  #14 (line in Coconut source)

from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)
from prelude.base.types import compare  #17 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Ordering  #17 (line in Coconut source)
from prelude.Math.Combinat.ASCII import ASCII  #18 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiFromLines  #18 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import binomial  #19 (line in Coconut source)
from prelude.System.Random import randomR  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    Parts = _coconut.TypeAliasType("Parts", 'T.Tuple[int, ...]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Parts = _coconut_type_alias('Parts', 'T.Tuple[int, ...]', _coconut.globals())  #23 (line in Coconut source)



@deriving(Ord, Read)  #26 (line in Coconut source)
class Partition(_coconut.NamedTuple("Partition", [("parts", 'Parts')])):  #27 (line in Coconut source)
    """
    newtype Partition = Partition [Int]
    -- toPartition checks what it's made from
    """  #31 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('parts',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        parts: Parts  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __isEmpty__(self) -> bool:  #33 (line in Coconut source)
        return not self.parts  #33 (line in Coconut source)

    def __numberOfParts__(self) -> int:  #34 (line in Coconut source)
        return len(self.parts)  #34 (line in Coconut source)

    @_coconut_tco  #35 (line in Coconut source)
    def __width__(self) -> int:  #35 (line in Coconut source)
        return _coconut_tail_call_of(partitionWidth)(self)  #35 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def __height__(self) -> int:  #36 (line in Coconut source)
        return _coconut_tail_call_of(partitionHeight)(self)  #36 (line in Coconut source)

    @_coconut_tco  #37 (line in Coconut source)
    def __weight__(self) -> int:  #37 (line in Coconut source)
        return _coconut_tail_call_of(partitionWeight)(self)  #37 (line in Coconut source)

    @_coconut_tco  #38 (line in Coconut source)
    def __dual__(self) -> Partition:  #38 (line in Coconut source)
        return _coconut_tail_call_of(dualPartition)(self)  #38 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def __ascii__(self) -> ASCII:  #39 (line in Coconut source)
        return _coconut_tail_call_of(asciiFerrersDiagram)(self)  #39 (line in Coconut source)


    # emptyPartition :: Partition

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #39 (line in Coconut source)

emptyPartition = Partition(())  #43 (line in Coconut source)


def isPartition(xs: _coconut.typing.Iterable[int]) -> bool:  #46 (line in Coconut source)
    """
    isPartition :: [Int] -> Bool
    -- whether they're positive, and don't increase
    """  #50 (line in Coconut source)
    _coconut_where_parts_0 = tuple(xs)  #52 (line in Coconut source)


    return all((x >= y for x, y in windowsof(2, (*_coconut_where_parts_0, 1))))  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPartition)  #46 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def toPartition(xs: _coconut.typing.Iterable[int]) -> Partition:  #55 (line in Coconut source)
    """
    toPartition :: [Int] -> Partition
    """  #58 (line in Coconut source)
    _coconut_where_parts_1 = tuple(xs)  #62 (line in Coconut source)


    if isPartition(_coconut_where_parts_1):  #60 (line in Coconut source)
        return _coconut_tail_call_of(Partition)(_coconut_where_parts_1)  #60 (line in Coconut source)
    return _coconut_tail_call_of(error)("toPartition: not a partition")  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPartition)  #55 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def mkPartition(xs: _coconut.typing.Iterable[int]) -> Partition:  #65 (line in Coconut source)
    """
    mkPartition :: [Int] -> Partition
    -- in any order, and without the zeros
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(Partition)(tuple(sorted([_coconut_obj for _coconut_obj in xs if _coconut_obj > 0], reverse=True)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPartition)  #65 (line in Coconut source)


def fromPartition(p: Partition) -> Parts:  #73 (line in Coconut source)
    """
    fromPartition :: Partition -> [Int]
    """  #76 (line in Coconut source)
    return p.parts  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPartition)  #73 (line in Coconut source)


def partitionHeight(p: Partition) -> int:  #80 (line in Coconut source)
    """
    partitionHeight :: Partition -> Int
    """  #83 (line in Coconut source)
    return p.parts[0] if p.parts else 0  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionHeight)  #80 (line in Coconut source)


def partitionWidth(p: Partition) -> int:  #87 (line in Coconut source)
    """
    partitionWidth :: Partition -> Int
    """  #90 (line in Coconut source)
    return len(p.parts)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWidth)  #87 (line in Coconut source)


def heightWidth(p: Partition) -> (_coconut.typing.Tuple[int, int]):  #94 (line in Coconut source)
    """
    heightWidth :: Partition -> (Int, Int)
    """  #97 (line in Coconut source)
    return (partitionHeight(p), partitionWidth(p))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heightWidth)  #94 (line in Coconut source)


def partitionWeight(p: Partition) -> int:  #101 (line in Coconut source)
    """
    partitionWeight :: Partition -> Int
    -- the number that it's a partition of
    """  #105 (line in Coconut source)
    return sum(p.parts)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWeight)  #101 (line in Coconut source)


def _dual(parts: Parts) -> Parts:  #109 (line in Coconut source)
    return (tuple)((flatten)((reversed)([  #110 (line in Coconut source)
        # (i parts are greater than each of these)
        (i,) * n for i, n in enumerate(_differences(parts), start=1)])))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dual)  #109 (line in Coconut source)


def _differences(parts: Parts) -> Parts:  #116 (line in Coconut source)
    return tuple((x - y for x, y in windowsof(2, (*parts, 0))))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_differences)  #116 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def dualPartition(p: Partition) -> Partition:  #120 (line in Coconut source)
    """
    dualPartition :: Partition -> Partition
    -- the conjugate, whose picture is this one's with rows for columns
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of((Partition))(  #125 (line in Coconut source)
        (_dual)(  #127 (line in Coconut source)
        p.parts))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dualPartition)  #120 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def diffSequence(p: Partition) -> Parts:  #132 (line in Coconut source)
    """
    diffSequence :: Partition -> [Int]
    -- by how much each part is greater than the next
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_differences)(p.parts)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffSequence)  #132 (line in Coconut source)


def elements(p: Partition) -> T.List[(_coconut.typing.Tuple[int, int])]:  #140 (line in Coconut source)
    """
    elements :: Partition -> [(Int, Int)]
    -- the row and column of each box in its picture, starting with 1
    """  #144 (line in Coconut source)
    return [(i, j) for i, n in enumerate(p.parts, start=1) for j in range(1, n + 1)]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #140 (line in Coconut source)


def toExponentialForm(p: Partition) -> T.List[(_coconut.typing.Tuple[int, int])]:  #148 (line in Coconut source)
    """
    toExponentialForm :: Partition -> [(Int, Int)]
    -- each different part, from the least, with how many there are of it
    """  #152 (line in Coconut source)
    return sorted(collectby(ident, p.parts, value_func=const(1), reduce_func=(_coconut.operator.add)).items())  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toExponentialForm)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def fromExponentialForm(counts: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> Partition:  #156 (line in Coconut source)
    """
    fromExponentialForm :: [(Int, Int)] -> Partition
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(mkPartition)(flatten(([part,] * n for part, n in counts)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExponentialForm)  #156 (line in Coconut source)


def toExponentVector(p: Partition) -> T.List[int]:  #163 (line in Coconut source)
    """
    toExponentVector :: Partition -> [Int]
    -- how many parts there are of 1, 2, …
    """  #167 (line in Coconut source)
    _coconut_where_counts_0 = dict(toExponentialForm(p))  #169 (line in Coconut source)


    return [_coconut_where_counts_0.get(part, 0) for part in range(1, partitionHeight(p) + 1)]  #168 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toExponentVector)  #163 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def fromExponentVector(counts: _coconut.typing.Iterable[int]) -> Partition:  #172 (line in Coconut source)
    """
    fromExponentVector :: [Int] -> Partition
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(fromExponentialForm)(enumerate(counts, start=1))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExponentVector)  #172 (line in Coconut source)


def dropTailingZeros(xs: _coconut.typing.Iterable[int]) -> T.List[int]:  #179 (line in Coconut source)
    """
    dropTailingZeros :: [Int] -> [Int]
    """  #182 (line in Coconut source)
    return (  #183 (line in Coconut source)
        (list)(  #190 (line in Coconut source)
        (reversed)(  #189 (line in Coconut source)
        (list)(  #188 (line in Coconut source)
        (dropwhile)(_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ()),  #187 (line in Coconut source)
        (reversed)(  #186 (line in Coconut source)
        (list)(xs)))))))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTailingZeros)  #179 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def unionOfPartitions(p: Partition, q: Partition) -> Partition:  #194 (line in Coconut source)
    """
    unionOfPartitions :: Partition -> Partition -> Partition
    -- all of the parts of both
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(mkPartition)(p.parts + q.parts)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionOfPartitions)  #194 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def sumOfPartitions(p: Partition, q: Partition) -> Partition:  #202 (line in Coconut source)
    """
    sumOfPartitions :: Partition -> Partition -> Partition
    -- the sums of their first parts, of their second parts, …
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(Partition)(tuple(_coconut.map(sum, zip_longest(p.parts, q.parts, fillvalue=0))))  #207 (line in Coconut source)


# Generating partitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumOfPartitions)  #202 (line in Coconut source)


def _parts(  #213 (line in Coconut source)
    limit: int,  #214 (line in Coconut source)
    total: int,  #215 (line in Coconut source)
    next_: _coconut.typing.Callable[[int], int]=ident,  #216 (line in Coconut source)
    step: int=1  #217 (line in Coconut source)
    ) -> T.List[Parts]:  #218 (line in Coconut source)
    """Those with parts up to a limit (and the ones after a part x up to next_(x))."""  #219 (line in Coconut source)
    return [  #220 (line in Coconut source)
        (x, *xs)  #221 (line in Coconut source)
        for x in range(1, min(limit, total) + 1, step)  #222 (line in Coconut source)
        for xs in _parts(next_(x), total - x, next_, step)  #223 (line in Coconut source)
        ] if total else [(),]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #213 (line in Coconut source)


def partitions(n: int) -> T.List[Partition]:  #227 (line in Coconut source)
    """
    partitions :: Int -> [Partition]
    -- those of a number, in order
    """  #231 (line in Coconut source)
    return list(map(Partition, _parts(n, n)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitions)  #227 (line in Coconut source)


def _boxed(limit: int, length: int, total: int) -> T.List[Parts]:  #235 (line in Coconut source)
    return [  #236 (line in Coconut source)
        (x, *xs)  #237 (line in Coconut source)
        for x in range(1, min(limit, total) + 1)  #238 (line in Coconut source)
        for xs in _boxed(x, length - 1, total - x)  #239 (line in Coconut source)
        ] if total and length else [] if total else [(),]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boxed)  #235 (line in Coconut source)


def partitions_(box: (_coconut.typing.Tuple[int, int]), n: int) -> T.List[Partition]:  #243 (line in Coconut source)
    """
    partitions' :: (Int, Int) -> Int -> [Partition]
    -- those with a (height, width) that's at most this
    """  #247 (line in Coconut source)
    return list(map(Partition, _boxed(*box, n)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitions_)  #243 (line in Coconut source)


def allPartitions(n: int) -> T.List[Partition]:  #251 (line in Coconut source)
    """
    allPartitions :: Int -> [Partition]
    -- those of the numbers from 0 to n
    """  #255 (line in Coconut source)
    return (  #256 (line in Coconut source)
        (list)(  #260 (line in Coconut source)
        (flatten)(  #259 (line in Coconut source)
        (allPartitionsGrouped)(n))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPartitions)  #251 (line in Coconut source)


def allPartitionsGrouped(n: int) -> T.List[T.List[Partition]]:  #264 (line in Coconut source)
    """
    allPartitionsGrouped :: Int -> [[Partition]]
    """  #267 (line in Coconut source)
    return [partitions(i) for i in range(n + 1)]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPartitionsGrouped)  #264 (line in Coconut source)


def allPartitions_(box: (_coconut.typing.Tuple[int, int])) -> T.List[Partition]:  #271 (line in Coconut source)
    """
    allPartitions' :: (Int, Int) -> [Partition]
    -- all of those with a (height, width) that's at most this
    """  #275 (line in Coconut source)
    return (  #276 (line in Coconut source)
        (list)(  #280 (line in Coconut source)
        (flatten)(  #279 (line in Coconut source)
        (allPartitionsGrouped_)(box))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPartitions_)  #271 (line in Coconut source)


def allPartitionsGrouped_(box: (_coconut.typing.Tuple[int, int])) -> T.List[T.List[Partition]]:  #284 (line in Coconut source)
    """
    allPartitionsGrouped' :: (Int, Int) -> [[Partition]]
    """  #287 (line in Coconut source)
    return [partitions_(box, n) for n in range(box[0] * box[1] + 1)]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPartitionsGrouped_)  #284 (line in Coconut source)


def partitionsWithKParts(k: int, n: int) -> T.List[Partition]:  #291 (line in Coconut source)
    """
    partitionsWithKParts :: Int -> Int -> [Partition]
    """  #294 (line in Coconut source)
    return list(map(Partition, _with_length(n, k, n)))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionsWithKParts)  #291 (line in Coconut source)


if TYPE_CHECKING:  #298 (line in Coconut source)
    def _with_length(limit: int, k: int, total: int) -> T.List[Parts]:  #298 (line in Coconut source)

        if k == 0:  #300 (line in Coconut source)
            return [(),] if total == 0 else []  #300 (line in Coconut source)
        if total < k or k < 0:  #301 (line in Coconut source)
            return []  #301 (line in Coconut source)
        return [  #302 (line in Coconut source)
            (x, *xs)  #303 (line in Coconut source)
            for x in range(1, min(limit, total - k + 1) + 1)  #304 (line in Coconut source)
            for xs in _with_length(x, k - 1, total - x)]  #305 (line in Coconut source)


else:  #298 (line in Coconut source)
    @_coconut_match_params('0 limit, k, total', {"limit": 'int', "k": 'int', "total": 'int', "return": 'T.List[Parts]'})  #298 (line in Coconut source)
    def _with_length(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #298 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #298 (line in Coconut source)
        if not _coconut_match_check_0:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("total" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #300 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("total")  #300 (line in Coconut source)
                    _coconut_match_set_name_total = _coconut_match_temp_0  #300 (line in Coconut source)
                    if not _coconut_match_kwargs:  #300 (line in Coconut source)
                        _coconut_match_check_0 = True  #300 (line in Coconut source)
            if _coconut_match_check_0:  #300 (line in Coconut source)
                total = _coconut_match_set_name_total  #300 (line in Coconut source)

                return [(),] if total == 0 else []  #300 (line in Coconut source)

        if not _coconut_match_check_0:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("total" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #301 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("total")  #301 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_1  #301 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_match_temp_2  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_0 = True  #301 (line in Coconut source)
            if _coconut_match_check_0:  #301 (line in Coconut source)
                k = _coconut_match_set_name_k  #301 (line in Coconut source)
                total = _coconut_match_set_name_total  #301 (line in Coconut source)
                if total < k or k < 0:  #301 (line in Coconut source)

                    return []  #301 (line in Coconut source)
                else:  #301 (line in Coconut source)
                    _coconut_match_check_0 = False  #301 (line in Coconut source)

        if not _coconut_match_check_0:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("total" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #302 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #302 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("total")  #302 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_3  #302 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_4  #302 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_match_temp_5  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_match_check_0:  #302 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #302 (line in Coconut source)
                k = _coconut_match_set_name_k  #302 (line in Coconut source)
                total = _coconut_match_set_name_total  #302 (line in Coconut source)

                return [(x, *xs)  #303 (line in Coconut source)
                    for x in range(1, min(limit, total - k + 1) + 1)  #304 (line in Coconut source)
                    for xs in _with_length(x, k - 1, total - x)]  #305 (line in Coconut source)



        if _coconut_match_check_0 is False:  #298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_length', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)




def partitionsWithOddParts(n: int) -> T.List[Partition]:  #309 (line in Coconut source)
    """
    partitionsWithOddParts :: Int -> [Partition]
    """  #312 (line in Coconut source)
    return list(map(Partition, _parts(n, n, step=2)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionsWithOddParts)  #309 (line in Coconut source)


def partitionsWithDistinctParts(n: int) -> T.List[Partition]:  #316 (line in Coconut source)
    """
    partitionsWithDistinctParts :: Int -> [Partition]
    -- of which there are as many as with odd parts
    """  #320 (line in Coconut source)
    return list(map(Partition, _parts(n, n, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))))  #321 (line in Coconut source)


# Counting them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionsWithDistinctParts)  #316 (line in Coconut source)


@memoize()  #327 (line in Coconut source)
@_coconut_lazy_annotated  #328 (line in Coconut source)
def _count(n: int) -> int:  #328 (line in Coconut source)
    """Euler's recurrence, for which all smaller numbers must have been counted."""  #329 (line in Coconut source)
    return int(n == 0) if n <= 0 else sum(  #330 (line in Coconut source)
        ((1 if k % 2 else -1) * (  #331 (line in Coconut source)
            _count(n - k * (3 * k - 1) // 2) + _count(n - k * (3 * k + 1) // 2))  #332 (line in Coconut source)
        for k in takewhile(lambda k: k * (3 * k - 1) // 2 <= n, count(1))))  #334 (line in Coconut source)



def countPartitions(n: int) -> int:  #338 (line in Coconut source)
    """
    countPartitions :: Int -> Integer
    """  #341 (line in Coconut source)
    return 0 if n < 0 else ((consume)(map(_count, range(n + 1)), keep_last=1))[0]  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countPartitions)  #338 (line in Coconut source)


def countAllPartitions(n: int) -> int:  #345 (line in Coconut source)
    """
    countAllPartitions :: Int -> Integer
    """  #348 (line in Coconut source)
    return sum(map(countPartitions, range(n + 1)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countAllPartitions)  #345 (line in Coconut source)


@lru_cache(maxsize=None)  #352 (line in Coconut source)
@_coconut_lazy_annotated  #353 (line in Coconut source)
def _count_boxed(limit: int, length: int, total: int) -> int:  #353 (line in Coconut source)
    """Those with a part of the limit's size, and those without."""  #354 (line in Coconut source)
    return int(total == 0) if total <= 0 or not limit or not length else (  #355 (line in Coconut source)
        _count_boxed(limit, length - 1, total - limit)  #356 (line in Coconut source)
        + _count_boxed(limit - 1, length, total))  #357 (line in Coconut source)



@_coconut_tco  #361 (line in Coconut source)
def countPartitions_(box: (_coconut.typing.Tuple[int, int]), n: int) -> int:  #361 (line in Coconut source)
    """
    countPartitions' :: (Int, Int) -> Int -> Integer
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(_count_boxed)(*box, n)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countPartitions_)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def countAllPartitions_(box: (_coconut.typing.Tuple[int, int])) -> int:  #368 (line in Coconut source)
    """
    countAllPartitions' :: (Int, Int) -> Integer
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(binomial)(sum(box), min(box))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countAllPartitions_)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def countPartitionsWithKParts(k: int, n: int) -> int:  #375 (line in Coconut source)
    """
    countPartitionsWithKParts :: Int -> Int -> Integer
    """  #378 (line in Coconut source)
    # (without 1 of each part, there are at most k of them)
    if k <= 0:  #380 (line in Coconut source)
        return int(n == 0)  #380 (line in Coconut source)
    return _coconut_tail_call_of(_count_boxed)(n - k, k, n - k)  #380 (line in Coconut source)


# Random ones:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countPartitionsWithKParts)  #375 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def randomPartition(n: int, g: T.Any) -> (_coconut.typing.Tuple[Partition, T.Any]):  #386 (line in Coconut source)
    """
    randomPartition :: RandomGen g => Int -> g -> (Partition, g)
    -- in which every partition of n is equally likely
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(_random_parts)(n, (), g)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomPartition)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _random_parts(left: int, parts: Parts, g: T.Any) -> (_coconut.typing.Tuple[Partition, T.Any]):  #394 (line in Coconut source)
    # (this is the algorithm of Nijenhuis and Wilf)
    if left <= 0:  #396 (line in Coconut source)
        return (mkPartition(parts), g)  #397 (line in Coconut source)
    picked, rest = randomR((0, left * countPartitions(left) - 1), g)  #398 (line in Coconut source)
    choices = (  #399 (line in Coconut source)
        (part, times)  #400 (line in Coconut source)
        for part in range(1, left + 1)  #401 (line in Coconut source)
        for times in range(1, left // part + 1))  #402 (line in Coconut source)
    part, times = _find_choice(left, picked, choices)  #404 (line in Coconut source)
    return _coconut_tail_call_of(_random_parts)(left - part * times, parts + (part,) * times, rest)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_parts)  #394 (line in Coconut source)


def _find_choice(left: int, picked: int, choices: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> (_coconut.typing.Tuple[int, int]):  #408 (line in Coconut source)
    """The choice that a number picks, if part * countPartitions(what's left) numbers pick each."""  #409 (line in Coconut source)
    if TYPE_CHECKING:  #410 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(before >= 0) for [_coconut_wildcard, before] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #416 (line in Coconut source)
    else:  #410 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #410 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)
            if TYPE_CHECKING:  #410 (line in Coconut source)
                _coconut_match_set_name_before = _coconut.unmatched  #410 (line in Coconut source)
                before = _coconut.unmatched  #410 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, before))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #410 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, before))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_6[1]  #410 (line in Coconut source)
            if _coconut_match_kwargs:  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, before))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            before = _coconut_match_set_name_before  #410 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #410 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, before))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #410 (line in Coconut source)
            return before >= 0  #416 (line in Coconut source)

    if TYPE_CHECKING:  #410 (line in Coconut source)
        _coconut_lambda_1 = (  #412 (line in Coconut source)
            lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((  #411 (line in Coconut source)
                (part, times), before - part * countPartitions(left - part * times))) for  #412 (line in Coconut source)
            [_coconut_wildcard, before] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [part, times] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #411 (line in Coconut source)
    else:  #410 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #410 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)
            if TYPE_CHECKING:  #410 (line in Coconut source)
                _coconut_match_set_name_before = _coconut.unmatched  #410 (line in Coconut source)
                _coconut_match_set_name_part = _coconut.unmatched  #410 (line in Coconut source)
                _coconut_match_set_name_times = _coconut.unmatched  #410 (line in Coconut source)
                before = _coconut.unmatched  #410 (line in Coconut source)
                part = _coconut.unmatched  #410 (line in Coconut source)
                times = _coconut.unmatched  #410 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, before), (part, times))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #410 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[1]  #410 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, before), (part, times))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, before), (part, times))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_7[1]  #410 (line in Coconut source)
            _coconut_match_set_name_part = _coconut_match_temp_8[0]  #410 (line in Coconut source)
            _coconut_match_set_name_times = _coconut_match_temp_8[1]  #410 (line in Coconut source)
            if _coconut_match_kwargs:  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, before), (part, times))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            before = _coconut_match_set_name_before  #410 (line in Coconut source)
            part = _coconut_match_set_name_part  #410 (line in Coconut source)
            times = _coconut_match_set_name_times  #410 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #410 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, before), (part, times))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #410 (line in Coconut source)
            return ((part, times), before - part * countPartitions(left - part * times))  #412 (line in Coconut source)

    return (_coconut_iter_getitem(((dropwhile)((((lambda _coconut_lambda_arg_0: ([(before >= 0) for  #416 (line in Coconut source)
        [_coconut_wildcard, before] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #411 (line in Coconut source)
        (scan)(  #410 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((  #411 (line in Coconut source)
            (part, times), before - part * countPartitions(left - part * times))) for [_coconut_wildcard, before] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #412 (line in Coconut source)
        [part, times] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), choices,  #411 (line in Coconut source)
        ((1, 1), picked)))),  #415 (line in Coconut source)
        (0)))[0]  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_choice)  #408 (line in Coconut source)


def randomPartitions(size: int, n: int, g: T.Any) -> (_coconut.typing.Tuple[T.List[Partition], T.Any]):  #419 (line in Coconut source)
    """
    randomPartitions :: RandomGen g => Int -> Int -> g -> ([Partition], g)
    -- a number of partitions of n
    """  #423 (line in Coconut source)
    return reduce(_coconut_partial(_one_more, n), range(size), ([], g))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomPartitions)  #419 (line in Coconut source)


@_coconut_match_params('3 n, _coconut_match_arg_1, _coconut_match_arg_2')  #427 (line in Coconut source)
def _one_more(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #427 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #427 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #427 (line in Coconut source)
        _coconut_match_set_name_g = _coconut.unmatched  #427 (line in Coconut source)
        n = _coconut.unmatched  #427 (line in Coconut source)
        found = _coconut.unmatched  #427 (line in Coconut source)
        g = _coconut.unmatched  #427 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
    if not (_coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs)):  #427 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _one_more(n, (found, g), _)', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
    _coconut_match_set_name_n = _coconut_match_args[0]  #427 (line in Coconut source)
    _coconut_match_temp_9 = _coconut_match_args[1]  #427 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #427 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _one_more(n, (found, g), _)', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
    _coconut_match_set_name_found = _coconut_match_temp_9[0]  #427 (line in Coconut source)
    _coconut_match_set_name_g = _coconut_match_temp_9[1]  #427 (line in Coconut source)
    if _coconut_match_kwargs:  #427 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _one_more(n, (found, g), _)', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
    n = _coconut_match_set_name_n  #427 (line in Coconut source)
    found = _coconut_match_set_name_found  #427 (line in Coconut source)
    g = _coconut_match_set_name_g  #427 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #427 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _one_more(n, (found, g), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #427 (line in Coconut source)

    _coconut_where_p_0, _coconut_where_rest_0 = randomPartition(n, g)  #429 (line in Coconut source)


    # Orders:


    return (found + [_coconut_where_p_0,], _coconut_where_rest_0)  #428 (line in Coconut source)

if TYPE_CHECKING:  #427 (line in Coconut source)
    @_coconut_match_signature(_one_more)  # type: ignore  #427 (line in Coconut source)
    def _one_more(n: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, _coconut_match_arg_2: _coconut.typing.Any, /): ...  #427 (line in Coconut source)


def _prefix_sums(parts: _coconut.typing.Iterable[int]) -> T.List[int]:  #435 (line in Coconut source)
    return list(scan((_coconut.operator.add), parts, 0))[1:]  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_sums)  #435 (line in Coconut source)


def dominates(p: Partition, q: Partition) -> bool:  #438 (line in Coconut source)
    """
    dominates :: Partition -> Partition -> Bool
    -- whether the sum of p's first i parts is at least that of q's, for every i
    """  #442 (line in Coconut source)
    return all(  #443 (line in Coconut source)
        (x >= y  #444 (line in Coconut source)
        for x, y in zip(  #445 (line in Coconut source)
            _prefix_sums(p.parts + (0,) * len(q.parts)), _prefix_sums(q.parts))))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominates)  #438 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def dominanceCompare(p: Partition, q: Partition) -> Maybe[Ordering]:  #451 (line in Coconut source)
    """
    dominanceCompare :: Partition -> Partition -> Maybe Ordering
    -- a partial order: Nothing if neither dominates the other
    """  #455 (line in Coconut source)
    _coconut_where_above_0, _coconut_where_below_0 = dominates(p, q), dominates(q, p)  #457 (line in Coconut source)


    if _coconut_where_above_0 or _coconut_where_below_0:  #456 (line in Coconut source)
        return _coconut_tail_call_of(Just)(compare(_coconut_where_above_0, _coconut_where_below_0))  #456 (line in Coconut source)
    return nothing  #456 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominanceCompare)  #451 (line in Coconut source)


def _with_sums(  #460 (line in Coconut source)
    bounds: _coconut.typing.Callable[[int, int], (_coconut.typing.Tuple[int, int])],  #461 (line in Coconut source)
    limit: int,  #462 (line in Coconut source)
    sums: T.List[int],  #463 (line in Coconut source)
    before: int,  #464 (line in Coconut source)
    left: int  #465 (line in Coconut source)
    ) -> T.List[Parts]:  #466 (line in Coconut source)
    """Partitions whose next part is between bounds that come from the sum of another's parts."""  #467 (line in Coconut source)
    return [  #468 (line in Coconut source)
        (x, *xs)  #469 (line in Coconut source)
        for low, high in (bounds((sums[0] if sums else before + left) - before, left),)  #470 (line in Coconut source)
        for x in range(max(low, 1), min(limit, high) + 1)  #471 (line in Coconut source)
        for xs in _with_sums(bounds, x, sums[1:], before + x, left - x)  #472 (line in Coconut source)
        ] if left else [(),]  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_sums)  #460 (line in Coconut source)


def dominatedPartitions(p: Partition) -> T.List[Partition]:  #476 (line in Coconut source)
    """
    dominatedPartitions :: Partition -> [Partition]
    -- those of the same weight that p dominates, itself included
    """  #480 (line in Coconut source)
    _coconut_where_weight_0 = partitionWeight(p)  #484 (line in Coconut source)


    return list(map(Partition, _with_sums(  #481 (line in Coconut source)
        lambda most, _: (1, most), _coconut_where_weight_0, _prefix_sums(p.parts), 0, _coconut_where_weight_0)))  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominatedPartitions)  #476 (line in Coconut source)


def dominatingPartitions(p: Partition) -> T.List[Partition]:  #487 (line in Coconut source)
    """
    dominatingPartitions :: Partition -> [Partition]
    -- those of the same weight that dominate p, itself included
    """  #491 (line in Coconut source)
    _coconut_where_weight_1 = partitionWeight(p)  #495 (line in Coconut source)


    return list(map(Partition, _with_sums(  #492 (line in Coconut source)
        lambda least, left: (least, left), _coconut_where_weight_1, _prefix_sums(p.parts), 0, _coconut_where_weight_1)))  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominatingPartitions)  #487 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def conjugateLexicographicCompare(p: Partition, q: Partition) -> Ordering:  #498 (line in Coconut source)
    """
    conjugateLexicographicCompare :: Partition -> Partition -> Ordering
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_dual(q.parts), _dual(p.parts))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjugateLexicographicCompare)  #498 (line in Coconut source)


if TYPE_CHECKING:  #506 (line in Coconut source)
    class _coconut_data_fields_ConjLex(_coconut.data_own.lt, _coconut.NamedTuple("ConjLex", [("fromConjLex", 'Partition')])):  #506 (line in Coconut source)
        pass  #506 (line in Coconut source)
else:  #506 (line in Coconut source)
    _coconut_data_fields_ConjLex = _coconut.NamedTuple("ConjLex", [("fromConjLex", 'Partition')])  #506 (line in Coconut source)
@derive_data_methods  #505 (line in Coconut source)
class ConjLex(_coconut_data_fields_ConjLex):  #506 (line in Coconut source)
    """
    newtype ConjLex = ConjLex Partition
    -- a Partition whose order is conjugateLexicographicCompare
    """  #510 (line in Coconut source)

    __slots__ = ()  #506 (line in Coconut source)
    _coconut_is_data = True  #506 (line in Coconut source)
    __match_args__ = ('fromConjLex',)  #506 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #506 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #506 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #506 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #506 (line in Coconut source)
    def __eq__(self, other):  #506 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #506 (line in Coconut source)
    def __hash__(self):  #506 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #506 (line in Coconut source)
    if not TYPE_CHECKING:  #506 (line in Coconut source)
        fromConjLex: Partition  #506 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #506 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #506 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #506 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #506 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #506 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromConjLex,) = _coconut.data_field_getters(1)  #506 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #506 (line in Coconut source)

    def __lt__(self, other: ConjLex) -> bool:  # type: ignore  #512 (line in Coconut source)
        return _dual(other.fromConjLex.parts) < _dual(self.fromConjLex.parts)  #513 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromConjLex',))  #513 (line in Coconut source)

def isSubPartitionOf(p: Partition, q: Partition) -> bool:  #516 (line in Coconut source)
    """
    isSubPartitionOf :: Partition -> Partition -> Bool
    -- whether p's picture is inside of q's
    """  #520 (line in Coconut source)
    return len(p.parts) <= len(q.parts) and all(map((_coconut.operator.le), p.parts, q.parts))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubPartitionOf)  #516 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def isSuperPartitionOf(q: Partition, p: Partition) -> bool:  #524 (line in Coconut source)
    """
    isSuperPartitionOf :: Partition -> Partition -> Bool
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(isSubPartitionOf)(p, q)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuperPartitionOf)  #524 (line in Coconut source)


if TYPE_CHECKING:  #531 (line in Coconut source)
    def _inside(limit: int, parts: Parts, left: _coconut.typing.Optional[int]) -> T.List[Parts]:  #531 (line in Coconut source)
        """Partitions inside of another, of a weight if there is one."""  #531 (line in Coconut source)

        if left == 0:  #534 (line in Coconut source)
            return [(),]  #534 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #535 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #535 (line in Coconut source)
            return [(),] if left is None else []  #535 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #536 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) >= 1:  #536 (line in Coconut source)
            part = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #536 (line in Coconut source)
            rest = _coconut.tuple(parts)[1:]  #536 (line in Coconut source)
            return ([(),] if left is None else []) + [  #536 (line in Coconut source)
                (x, *xs)  #537 (line in Coconut source)
                for x in range(1, min(limit, part, part if left is None else left) + 1)  #538 (line in Coconut source)
                for xs in _inside(x, rest, None if left is None else left - x)]  #539 (line in Coconut source)


        raise _coconut.NotImplementedError  #531 (line in Coconut source)
else:  #531 (line in Coconut source)
    @_coconut_match_params('2 limit, parts, left', {"limit": 'int', "parts": 'Parts', "left": '_coconut.typing.Optional[int]', "return": 'T.List[Parts]'})  #531 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #531 (line in Coconut source)
        """Partitions inside of another, of a weight if there is one."""  #531 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #531 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #531 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #531 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #531 (line in Coconut source)
        if not _coconut_match_check_1:  #534 (line in Coconut source)
            if _coconut_match_args_len == 3:  #534 (line in Coconut source)
                if _coconut_match_args[2] == 0:  #534 (line in Coconut source)
                    if not _coconut_match_kwargs:  #534 (line in Coconut source)
                        _coconut_match_check_1 = True  #534 (line in Coconut source)
            if _coconut_match_check_1:  #534 (line in Coconut source)

                return [(),]  #534 (line in Coconut source)

        if not _coconut_match_check_1:  #535 (line in Coconut source)
            if not TYPE_CHECKING:  #535 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #535 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #535 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #535 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #535 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #535 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #535 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_11  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_1 = True  #535 (line in Coconut source)
                if _coconut_match_check_1:  #535 (line in Coconut source)
                    left = _coconut_match_set_name_left  #535 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #535 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (), left)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #535 (line in Coconut source)

                    return [(),] if left is None else []  #535 (line in Coconut source)

        if not _coconut_match_check_1:  #536 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #536 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #536 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("limit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_args[0]  #536 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #536 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #536 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) >= 1):  #536 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_12[0]  #536 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_13  #536 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.tuple(_coconut_match_temp_12)[1:]  #536 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_1 = True  #536 (line in Coconut source)
                if _coconut_match_check_1:  #536 (line in Coconut source)
                    limit = _coconut_match_set_name_limit  #536 (line in Coconut source)
                    part = _coconut_match_set_name_part  #536 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #536 (line in Coconut source)
                    left = _coconut_match_set_name_left  #536 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #536 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(limit, (part,) + rest, left)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #536 (line in Coconut source)

                    return ([(),] if left is None else []) + [  #536 (line in Coconut source)
                        (x, *xs)  #537 (line in Coconut source)
                        for x in range(1, min(limit, part, part if left is None else left) + 1)  #538 (line in Coconut source)
                        for xs in _inside(x, rest, None if left is None else left - x)]  #539 (line in Coconut source)



        if _coconut_match_check_1 is False:  #531 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inside', _coconut_match_args, _coconut_match_kwargs)  #531 (line in Coconut source)




def subPartitions(n: int, p: Partition) -> T.List[Partition]:  #543 (line in Coconut source)
    """
    subPartitions :: Int -> Partition -> [Partition]
    -- those of n that are inside of p
    """  #547 (line in Coconut source)
    return list(map(Partition, _inside(partitionHeight(p), p.parts, n))) if n >= 0 else []  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subPartitions)  #543 (line in Coconut source)


def allSubPartitions(p: Partition) -> T.List[Partition]:  #551 (line in Coconut source)
    """
    allSubPartitions :: Partition -> [Partition]
    """  #554 (line in Coconut source)
    return list(map(Partition, _inside(partitionHeight(p), p.parts, None)))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allSubPartitions)  #551 (line in Coconut source)


def _outside(limit: int, parts: Parts, left: int) -> T.List[Parts]:  #558 (line in Coconut source)
    """Partitions of a weight that another is inside of, whose first part is up to a limit."""  #559 (line in Coconut source)
    return [  #560 (line in Coconut source)
        (x, *xs)  #561 (line in Coconut source)
        for x in range(max(1, sum(parts[:1])), min(limit, left - sum(parts[1:])) + 1)  #562 (line in Coconut source)
        for xs in _outside(x, parts[1:], left - x)  #563 (line in Coconut source)
        ] if left > 0 else [(),] if not parts else []  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outside)  #558 (line in Coconut source)


def superPartitions(n: int, p: Partition) -> T.List[Partition]:  #567 (line in Coconut source)
    """
    superPartitions :: Int -> Partition -> [Partition]
    -- those of n that p is inside of
    """  #571 (line in Coconut source)
    return list(map(Partition, _outside(n, p.parts, n))) if n >= partitionWeight(p) else []  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(superPartitions)  #567 (line in Coconut source)


def pieriRule(p: Partition, n: int) -> T.List[Partition]:  #575 (line in Coconut source)
    """
    pieriRule :: Partition -> Int -> [Partition]
    -- those that you get by adding n boxes to p's picture, no two in the same column. (The
    -- product of the Schur function s[p] and h[n] is the sum of these)
    """  #580 (line in Coconut source)
    return [  #581 (line in Coconut source)
        Partition(tuple(_coconut.filter(None, found)))  #582 (line in Coconut source)
        for found in _pieri(p.parts + (0,), (n,) + _differences(p.parts), n)  #583 (line in Coconut source)
        ] if n >= 0 else []  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pieriRule)  #575 (line in Coconut source)


if TYPE_CHECKING:  #587 (line in Coconut source)
    def _pieri(parts: Parts, room: Parts, n: int) -> T.List[Parts]:  #587 (line in Coconut source)
        """Adds n to parts, but no more than its room to each."""  #587 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #590 (line in Coconut source)
        _coconut_case_item_0 = parts  #590 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((room,)))  #590 (line in Coconut source)
        _coconut_case_item_1 = room  #590 (line in Coconut source)
        if _coconut.bool():  #590 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #590 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #590 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #590 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #590 (line in Coconut source)
            _coconut_case_part_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #590 (line in Coconut source)
            _coconut_case_most_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #590 (line in Coconut source)
            return [(_coconut_case_part_0 + n,),] if n <= _coconut_case_most_0 else []  #590 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #591 (line in Coconut source)
        _coconut_case_item_2 = parts  #591 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((room,)))  #591 (line in Coconut source)
        _coconut_case_item_3 = room  #591 (line in Coconut source)
        if _coconut.bool():  #591 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #591 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 1  #591 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #591 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #591 (line in Coconut source)
            _coconut_case_part_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #591 (line in Coconut source)
            _coconut_case_parts_0 = _coconut.tuple(_coconut_case_item_2)[1:]  #591 (line in Coconut source)
            _coconut_case_most_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #591 (line in Coconut source)
            _coconut_case_room_0 = _coconut.tuple(_coconut_case_item_3)[1:]  #592 (line in Coconut source)
            return [(_coconut_case_part_1 + x, *xs)  #592 (line in Coconut source)
                for x in range(max(0, n - sum(_coconut_case_room_0)), min(_coconut_case_most_1, n) + 1)  #593 (line in Coconut source)
                for xs in _pieri(_coconut_case_parts_0, _coconut_case_room_0, n - x)]  #594 (line in Coconut source)
        return []  #596 (line in Coconut source)


else:  #587 (line in Coconut source)
    @_coconut_match_params('2 parts, room, n', {"parts": 'Parts', "room": 'Parts', "n": 'int', "return": 'T.List[Parts]'})  #587 (line in Coconut source)
    def _pieri(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #587 (line in Coconut source)
        """Adds n to parts, but no more than its room to each."""  #587 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #587 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #587 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #587 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #587 (line in Coconut source)
        if not _coconut_match_check_2:  #590 (line in Coconut source)
            if not TYPE_CHECKING:  #590 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #590 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #590 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #590 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #590 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #590 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #590 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #590 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 1) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 1):  #590 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_15[0]  #590 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_temp_16[0]  #590 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_17  #590 (line in Coconut source)
                        if not _coconut_match_kwargs:  #590 (line in Coconut source)
                            _coconut_match_check_2 = True  #590 (line in Coconut source)
                if _coconut_match_check_2:  #590 (line in Coconut source)
                    part = _coconut_match_set_name_part  #590 (line in Coconut source)
                    most = _coconut_match_set_name_most  #590 (line in Coconut source)
                    n = _coconut_match_set_name_n  #590 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #590 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((part,), (most,), n)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #590 (line in Coconut source)

                    return [(part + n,),] if n <= most else []  #590 (line in Coconut source)

        if not _coconut_match_check_2:  #591 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #591 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #591 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #591 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #591 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #591 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #591 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) >= 1) and ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) >= 1):  #591 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_18[0]  #591 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_temp_19[0]  #591 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_20  #591 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.tuple(_coconut_match_temp_18)[1:]  #591 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut.tuple(_coconut_match_temp_19)[1:]  #591 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_21  #591 (line in Coconut source)
                        _coconut_match_set_name_room = _coconut_match_temp_22  #591 (line in Coconut source)
                        if not _coconut_match_kwargs:  #591 (line in Coconut source)
                            _coconut_match_check_2 = True  #591 (line in Coconut source)
                if _coconut_match_check_2:  #591 (line in Coconut source)
                    part = _coconut_match_set_name_part  #591 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #591 (line in Coconut source)
                    most = _coconut_match_set_name_most  #591 (line in Coconut source)
                    room = _coconut_match_set_name_room  #591 (line in Coconut source)
                    n = _coconut_match_set_name_n  #591 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #591 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((part,) + parts, (most,) + room, n)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #591 (line in Coconut source)

                    return [(part + x, *xs)  #592 (line in Coconut source)
                        for x in range(max(0, n - sum(room)), min(most, n) + 1)  #593 (line in Coconut source)
                        for xs in _pieri(parts, room, n - x)]  #594 (line in Coconut source)

        if not _coconut_match_check_2:  #596 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #596 (line in Coconut source)
            if _coconut_match_args_len == 3:  #596 (line in Coconut source)
                if not _coconut_match_kwargs:  #596 (line in Coconut source)
                    _coconut_match_check_2 = True  #596 (line in Coconut source)
            if _coconut_match_check_2:  #596 (line in Coconut source)

                return []  #596 (line in Coconut source)



        if _coconut_match_check_2 is False:  #587 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pieri', _coconut_match_args, _coconut_match_kwargs)  #587 (line in Coconut source)




def dualPieriRule(p: Partition, n: int) -> T.List[Partition]:  #599 (line in Coconut source)
    """
    dualPieriRule :: Partition -> Int -> [Partition]
    -- those that you get by adding n boxes, no two in the same row
    """  #603 (line in Coconut source)
    return list(map(dualPartition, pieriRule(dualPartition(p), n)))  #604 (line in Coconut source)


# Pictures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dualPieriRule)  #599 (line in Coconut source)


@deriving(Ord)  #610 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('PartitionConvention'))  #611 (line in Coconut source)
class _coconut_union_PartitionConvention(_coconut.union_base):  #611 (line in Coconut source)
    """
    data PartitionConvention = EnglishNotation | EnglishNotationCCW | FrenchNotation
    -- how to draw a partition: with the first part at the top, the same turned by 90 degrees
    -- counterclockwise, or with the first part at the bottom
    """  #616 (line in Coconut source)
    __slots__ = ()  #611 (line in Coconut source)
    if TYPE_CHECKING:  #611 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EnglishNotation], _coconut.typing.Type[EnglishNotationCCW], _coconut.typing.Type[FrenchNotation]], ...]]'  #611 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PartitionConvention]]'  #611 (line in Coconut source)
    else:  #611 (line in Coconut source)
        _coconut_union_variants = ('EnglishNotation', 'EnglishNotationCCW', 'FrenchNotation')  #611 (line in Coconut source)
class EnglishNotation(_coconut_union_PartitionConvention, _coconut.collections.namedtuple("EnglishNotation", ()), _coconut.union_variant):  #617 (line in Coconut source)
    __slots__ = ()  #617 (line in Coconut source)
    _coconut_is_data = True  #617 (line in Coconut source)
    __match_args__ = ()  #617 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #617 (line in Coconut source)
    def __eq__(self, other):  #617 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #617 (line in Coconut source)
    def __hash__(self):  #617 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #617 (line in Coconut source)
    if not TYPE_CHECKING:  #617 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #617 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #617 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #617 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #617 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #617 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #617 (line in Coconut source)

class EnglishNotationCCW(_coconut_union_PartitionConvention, _coconut.collections.namedtuple("EnglishNotationCCW", ()), _coconut.union_variant):  #618 (line in Coconut source)
    __slots__ = ()  #618 (line in Coconut source)
    _coconut_is_data = True  #618 (line in Coconut source)
    __match_args__ = ()  #618 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #618 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #618 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #618 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #618 (line in Coconut source)
    def __eq__(self, other):  #618 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #618 (line in Coconut source)
    def __hash__(self):  #618 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #618 (line in Coconut source)
    if not TYPE_CHECKING:  #618 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #618 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #618 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #618 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #618 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #618 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #618 (line in Coconut source)

class FrenchNotation(_coconut_union_PartitionConvention, _coconut.collections.namedtuple("FrenchNotation", ()), _coconut.union_variant):  #619 (line in Coconut source)
    __slots__ = ()  #619 (line in Coconut source)
    _coconut_is_data = True  #619 (line in Coconut source)
    __match_args__ = ()  #619 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #619 (line in Coconut source)
    def __eq__(self, other):  #619 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #619 (line in Coconut source)
    def __hash__(self):  #619 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #619 (line in Coconut source)
    if not TYPE_CHECKING:  #619 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #619 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #619 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #619 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #619 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #619 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #619 (line in Coconut source)



if TYPE_CHECKING:  #611 (line in Coconut source)
    PartitionConvention: _coconut.typing.TypeAlias = EnglishNotation | EnglishNotationCCW | FrenchNotation  #611 (line in Coconut source)
else:  #611 (line in Coconut source)
    _coconut_union_PartitionConvention.__union_variants__ = (EnglishNotation, EnglishNotationCCW, FrenchNotation)  #611 (line in Coconut source)
    _coconut_union_PartitionConvention.__union__ = _coconut_union_PartitionConvention  #611 (line in Coconut source)
    PartitionConvention = _coconut_union_PartitionConvention  #611 (line in Coconut source)

if TYPE_CHECKING:  #622 (line in Coconut source)
    def turned(convention: PartitionConvention, rows: T.List[T.Any]) -> T.List[T.Any]:  #622 (line in Coconut source)
        """The rows of a picture in English notation, drawn in another."""  #622 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #622 (line in Coconut source)
            if _coconut.isinstance(convention, EnglishNotation) or _coconut.isinstance(convention, FrenchNotation) or _coconut.isinstance(convention, EnglishNotationCCW):  #622 (line in Coconut source)
                pass  #622 (line in Coconut source)
            else:  #622 (line in Coconut source)
                _coconut.match_must_be_total(convention)  #622 (line in Coconut source)
        if _coconut.isinstance(convention, EnglishNotation):  #625 (line in Coconut source)
            return rows  #625 (line in Coconut source)
        if _coconut.isinstance(convention, FrenchNotation):  #626 (line in Coconut source)
            return rows[::-1]  #626 (line in Coconut source)
        if _coconut.isinstance(convention, EnglishNotationCCW):  #627 (line in Coconut source)
            return [[cell for cell in column if cell is not None] for column in zip_longest(*rows)  #628 (line in Coconut source)
                ][::-1]  #629 (line in Coconut source)


        raise _coconut.NotImplementedError  #622 (line in Coconut source)
else:  #622 (line in Coconut source)
    @_coconut_match_params('1 convention, rows', {"convention": 'PartitionConvention', "rows": 'T.List[T.Any]', "return": 'T.List[T.Any]'})  #622 (line in Coconut source)
    def turned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #622 (line in Coconut source)
        """The rows of a picture in English notation, drawn in another."""  #622 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #622 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #622 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #622 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #622 (line in Coconut source)
        if not _coconut_match_check_3:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #625 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rows" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #625 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rows")  #625 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, EnglishNotation):  #625 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, EnglishNotation, 'EnglishNotation', 0)  #625 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_24  #625 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #625 (line in Coconut source)
                        if not _coconut_match_kwargs:  #625 (line in Coconut source)
                            _coconut_match_check_3 = True  #625 (line in Coconut source)
            if _coconut_match_check_3:  #625 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #625 (line in Coconut source)

                return rows  #625 (line in Coconut source)

        if not _coconut_match_check_3:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #626 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rows" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #626 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rows")  #626 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, FrenchNotation):  #626 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_26, FrenchNotation, 'FrenchNotation', 0)  #626 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_27  #626 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #626 (line in Coconut source)
                        if not _coconut_match_kwargs:  #626 (line in Coconut source)
                            _coconut_match_check_3 = True  #626 (line in Coconut source)
            if _coconut_match_check_3:  #626 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #626 (line in Coconut source)

                return rows[::-1]  #626 (line in Coconut source)

        if not _coconut_match_check_3:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #627 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rows" in _coconut_match_kwargs)):  #627 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #627 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rows")  #627 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, EnglishNotationCCW):  #627 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, EnglishNotationCCW, 'EnglishNotationCCW', 0)  #627 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_30  #627 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #627 (line in Coconut source)
                        if not _coconut_match_kwargs:  #627 (line in Coconut source)
                            _coconut_match_check_3 = True  #627 (line in Coconut source)
            if _coconut_match_check_3:  #627 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #627 (line in Coconut source)

                return [[cell for cell in column if cell is not None] for column in zip_longest(*rows)  #628 (line in Coconut source)
                    ][::-1]  #629 (line in Coconut source)



        if _coconut_match_check_3 is False:  #622 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def turned', _coconut_match_args, _coconut_match_kwargs)  #622 (line in Coconut source)




@_coconut_tco  #632 (line in Coconut source)
def asciiFerrersDiagram(p: Partition) -> ASCII:  #632 (line in Coconut source)
    """
    asciiFerrersDiagram :: Partition -> ASCII
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(asciiFerrersDiagram_)(EnglishNotation(), "@", p)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiFerrersDiagram)  #632 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def asciiFerrersDiagram_(  #639 (line in Coconut source)
    convention: PartitionConvention,  #640 (line in Coconut source)
    c: str,  #641 (line in Coconut source)
    p: Partition  #642 (line in Coconut source)
    ) -> ASCII:  #643 (line in Coconut source)
    """
    asciiFerrersDiagram' :: PartitionConvention -> Char -> Partition -> ASCII
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of((asciiFromLines))(  #647 (line in Coconut source)
        (map)("".join,  #650 (line in Coconut source)
        (turned)(convention,  #649 (line in Coconut source)
        [c * part for part in p.parts])))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiFerrersDiagram_)  #639 (line in Coconut source)


__all__ = [  #655 (line in Coconut source)
    "Partition",  #656 (line in Coconut source)
    "emptyPartition",  #657 (line in Coconut source)
    "isPartition",  #658 (line in Coconut source)
    "toPartition",  #659 (line in Coconut source)
    "mkPartition",  #660 (line in Coconut source)
    "fromPartition",  #661 (line in Coconut source)
    "partitionHeight",  #662 (line in Coconut source)
    "partitionWidth",  #663 (line in Coconut source)
    "heightWidth",  #664 (line in Coconut source)
    "partitionWeight",  #665 (line in Coconut source)
    "dualPartition",  #666 (line in Coconut source)
    "diffSequence",  #667 (line in Coconut source)
    "elements",  #668 (line in Coconut source)
    "toExponentialForm",  #669 (line in Coconut source)
    "fromExponentialForm",  #670 (line in Coconut source)
    "toExponentVector",  #671 (line in Coconut source)
    "fromExponentVector",  #672 (line in Coconut source)
    "dropTailingZeros",  #673 (line in Coconut source)
    "unionOfPartitions",  #674 (line in Coconut source)
    "sumOfPartitions",  #675 (line in Coconut source)
    "partitions",  #676 (line in Coconut source)
    "partitions_",  #677 (line in Coconut source)
    "allPartitions",  #678 (line in Coconut source)
    "allPartitionsGrouped",  #679 (line in Coconut source)
    "allPartitions_",  #680 (line in Coconut source)
    "allPartitionsGrouped_",  #681 (line in Coconut source)
    "partitionsWithKParts",  #682 (line in Coconut source)
    "partitionsWithOddParts",  #683 (line in Coconut source)
    "partitionsWithDistinctParts",  #684 (line in Coconut source)
    "countPartitions",  #685 (line in Coconut source)
    "countAllPartitions",  #686 (line in Coconut source)
    "countPartitions_",  #687 (line in Coconut source)
    "countAllPartitions_",  #688 (line in Coconut source)
    "countPartitionsWithKParts",  #689 (line in Coconut source)
    "randomPartition",  #690 (line in Coconut source)
    "randomPartitions",  #691 (line in Coconut source)
    "dominates",  #692 (line in Coconut source)
    "dominanceCompare",  #693 (line in Coconut source)
    "dominatedPartitions",  #694 (line in Coconut source)
    "dominatingPartitions",  #695 (line in Coconut source)
    "conjugateLexicographicCompare",  #696 (line in Coconut source)
    "ConjLex",  #697 (line in Coconut source)
    "isSubPartitionOf",  #698 (line in Coconut source)
    "isSuperPartitionOf",  #699 (line in Coconut source)
    "subPartitions",  #700 (line in Coconut source)
    "allSubPartitions",  #701 (line in Coconut source)
    "superPartitions",  #702 (line in Coconut source)
    "pieriRule",  #703 (line in Coconut source)
    "dualPieriRule",  #704 (line in Coconut source)
    "PartitionConvention",  #705 (line in Coconut source)
    "EnglishNotation",  #706 (line in Coconut source)
    "EnglishNotationCCW",  #707 (line in Coconut source)
    "FrenchNotation",  #708 (line in Coconut source)
    "turned",  #709 (line in Coconut source)
    "asciiFerrersDiagram",  #710 (line in Coconut source)
    "asciiFerrersDiagram_"]  #711 (line in Coconut source)
