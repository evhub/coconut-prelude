#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fe954fc

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Math/Combinat/Tableaux/Skew.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Tableaux.Skew: skew partitions with something in each box.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.deriving import Foldable  #7 (line in Coconut source)
from prelude.base.deriving import Ord  #7 (line in Coconut source)
from prelude.base.deriving import Traversable  #7 (line in Coconut source)
from prelude.base.types import error  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Math.Combinat.ASCII import ASCII  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiFromString  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiShow  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import HRight  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import HSepSpaces  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import tabulate  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import VSepEmpty  #9 (line in Coconut source)
from prelude.Math.Combinat.ASCII import VTop  #9 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import EnglishNotation  #12 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import Partition  #12 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import PartitionConvention  #12 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import turned  #12 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import dualSkewPartition  #15 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import SkewPartition  #15 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import skewPartitionWeight  #15 (line in Coconut source)
from prelude.Math.Combinat.Tableaux import isLatticeWord  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_SkewTableau(_coconut.typing.Tuple['T.Tuple[(_coconut.typing.Tuple[int, T.Tuple[_coconut_typevar_A_0, ...]]), ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('rows',)  #22 (line in Coconut source)
        def __new__(cls, rows: 'T.Tuple[(_coconut.typing.Tuple[int, T.Tuple[_coconut_typevar_A_0, ...]]), ...]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def rows(self) -> 'T.Tuple[(_coconut.typing.Tuple[int, T.Tuple[_coconut_typevar_A_0, ...]]), ...]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_SkewTableau(_coconut.NamedTuple("SkewTableau", [("rows", 'T.Tuple[(_coconut.typing.Tuple[int, T.Tuple[_coconut_typevar_A_0, ...]]), ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
@deriving(Ord, Foldable, Traversable)  #21 (line in Coconut source)
class SkewTableau(_coconut_data_fields_SkewTableau[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    newtype SkewTableau a = SkewTableau [(Int, [a])]
    -- how many boxes of each row are cut out, and what's in the rest of it
    """  #26 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('rows',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        rows: T.Tuple[(_coconut.typing.Tuple[int, T.Tuple[_coconut_typevar_A_0, ...]]), ...]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    @_coconut_tco  #28 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SkewTableau[_coconut_typevar_B_0]:  #28 (line in Coconut source)
        return _coconut_tail_call_of(SkewTableau)(tuple(((cut, tuple(map(func, row))) for cut, row in self.rows)))  #29 (line in Coconut source)


    @_coconut_tco  #31 (line in Coconut source)
    def __shape__(self) -> SkewPartition:  #31 (line in Coconut source)
        return _coconut_tail_call_of(skewTableauShape)(self)  #31 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __weight__(self) -> int:  #32 (line in Coconut source)
        return _coconut_tail_call_of(skewTableauWeight)(self)  #32 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __dual__(self) -> SkewTableau[_coconut_typevar_A_0]:  #33 (line in Coconut source)
        return _coconut_tail_call_of(dualSkewTableau)(self)  #33 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __ascii__(self) -> ASCII:  #34 (line in Coconut source)
        return _coconut_tail_call_of(asciiSkewTableau)(self)  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows',))  #34 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def skewTableauShape(t: SkewTableau[T.Any]) -> SkewPartition:  #37 (line in Coconut source)
    """
    skewTableauShape :: SkewTableau a -> SkewPartition
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(SkewPartition)(tuple(((cut, len(row)) for cut, row in t.rows)))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewTableauShape)  #37 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def skewTableauWeight(t: SkewTableau[T.Any]) -> int:  #44 (line in Coconut source)
    """
    skewTableauWeight :: SkewTableau a -> Int
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((skewPartitionWeight))(  #48 (line in Coconut source)
        (skewTableauShape)(t))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewTableauWeight)  #44 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def dualSkewTableau(t: SkewTableau[_coconut_typevar_A_1]) -> SkewTableau[_coconut_typevar_A_1]:  #55 (line in Coconut source)
    """
    dualSkewTableau :: SkewTableau a -> SkewTableau a
    -- with rows for columns
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(SkewTableau)(tuple((  #60 (line in Coconut source)
            (sum((cut > column for cut, _ in t.rows)),  #62 (line in Coconut source)
            tuple(  #63 (line in Coconut source)
                (row[column - cut]  #64 (line in Coconut source)
                for cut, row in t.rows  #65 (line in Coconut source)
                if cut <= column < cut + len(row))))  #66 (line in Coconut source)
        for column in range(max((cut + len(row) for cut, row in t.rows), default=0)))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dualSkewTableau)  #55 (line in Coconut source)


def isSemiStandardSkewTableau(t: SkewTableau[int]) -> bool:  #73 (line in Coconut source)
    """
    isSemiStandardSkewTableau :: SkewTableau Int -> Bool
    -- whether its rows don't decrease, and its columns increase
    """  #77 (line in Coconut source)
    return (  #78 (line in Coconut source)
        all((x <= y for _, row in t.rows for x, y in windowsof(2, row)))  #79 (line in Coconut source)
        and all(  #80 (line in Coconut source)
            (x < y  #81 (line in Coconut source)
            for _, column in dualSkewTableau(t).rows  #82 (line in Coconut source)
            for x, y in windowsof(2, column))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSemiStandardSkewTableau)  #73 (line in Coconut source)


def isStandardSkewTableau(t: SkewTableau[int]) -> bool:  #88 (line in Coconut source)
    """
    isStandardSkewTableau :: SkewTableau Int -> Bool
    """  #91 (line in Coconut source)
    return isSemiStandardSkewTableau(t) and (  #92 (line in Coconut source)
        sorted(skewTableauRowWord(t)) == list(range(1, skewTableauWeight(t) + 1)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStandardSkewTableau)  #88 (line in Coconut source)


def semiStandardSkewTableaux(n: int, skew: SkewPartition) -> T.List[SkewTableau[int]]:  #97 (line in Coconut source)
    """
    semiStandardSkewTableaux :: Int -> SkewPartition -> [SkewTableau Int]
    -- all of those of the numbers from 1 to n
    """  #101 (line in Coconut source)
    return [SkewTableau(rows) for rows in _filled(n, skew.rows, {})]  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiStandardSkewTableaux)  #97 (line in Coconut source)


def _filled(  #105 (line in Coconut source)
    n: int,  #106 (line in Coconut source)
    rows: T.Tuple[(_coconut.typing.Tuple[int, int]), ...],  #107 (line in Coconut source)
    above: T.Mapping[int, int]  #108 (line in Coconut source)
    ) -> T.List[T.Tuple[(_coconut.typing.Tuple[int, T.Tuple[int, ...]]), ...]]:  #109 (line in Coconut source)
    return [  #110 (line in Coconut source)
        ((rows[0][0], row), *rest)  #111 (line in Coconut source)
        for row in _rows_below(n, 1, [  #112 (line in Coconut source)
            above.get(column, 0) for column in range(rows[0][0], sum(rows[0]))])  #113 (line in Coconut source)
        for rest in _filled(n, rows[1:], dict(enumerate(row, start=rows[0][0])))  #115 (line in Coconut source)
        ] if rows else [(),]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #105 (line in Coconut source)


def _rows_below(n: int, least: int, above: T.List[int]) -> T.List[T.Tuple[int, ...]]:  #119 (line in Coconut source)
    return [  #120 (line in Coconut source)
        (x, *rest)  #121 (line in Coconut source)
        for x in range(max(least, above[0] + 1), n + 1)  #122 (line in Coconut source)
        for rest in _rows_below(n, x, above[1:])  #123 (line in Coconut source)
        ] if above else [(),]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_below)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def asciiSkewTableau(t: SkewTableau[T.Any]) -> ASCII:  #127 (line in Coconut source)
    """
    asciiSkewTableau :: Show a => SkewTableau a -> ASCII
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(asciiSkewTableau_)(".", EnglishNotation(), t)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiSkewTableau)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def asciiSkewTableau_(  #134 (line in Coconut source)
    cut_out: str,  #135 (line in Coconut source)
    convention: PartitionConvention,  #136 (line in Coconut source)
    t: SkewTableau[T.Any]  #137 (line in Coconut source)
    ) -> ASCII:  #138 (line in Coconut source)
    """
    asciiSkewTableau' ::
        Show a => String -> PartitionConvention -> SkewTableau a -> ASCII
    -- with a string for each box that's cut out
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(  #144 (line in Coconut source)
        (HRight(), VTop()),  #145 (line in Coconut source)
        (HSepSpaces(1), VSepEmpty()),  #146 (line in Coconut source)
        turned(convention, [  #147 (line in Coconut source)
            [asciiFromString(cut_out),] * cut + list(map(asciiShow, row))  #148 (line in Coconut source)
            for cut, row in t.rows]))  #149 (line in Coconut source)


# Words:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiSkewTableau_)  #134 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #157 (line in Coconut source)

def skewTableauRowWord(t: SkewTableau[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #157 (line in Coconut source)
    """
    skewTableauRowWord :: SkewTableau a -> [a]
    -- each row backwards, from the first
    """  #161 (line in Coconut source)
    return [x for _, row in t.rows for x in row[::-1]]  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewTableauRowWord)  #157 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def skewTableauColumnWord(t: SkewTableau[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #165 (line in Coconut source)
    """
    skewTableauColumnWord :: SkewTableau a -> [a]
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of((skewTableauRowWord))(  #169 (line in Coconut source)
        (dualSkewTableau)(t))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewTableauColumnWord)  #165 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def fillSkewPartitionWithRowWord(skew: SkewPartition, xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> SkewTableau[_coconut_typevar_A_4]:  #176 (line in Coconut source)
    """
    fillSkewPartitionWithRowWord :: SkewPartition -> [a] -> SkewTableau a
    -- the tableau whose skewTableauRowWord this is (which can go on after it)
    """  #180 (line in Coconut source)
    word = iter(xs)  #181 (line in Coconut source)
    rows = tuple(((cut, tuple(_coconut_iter_getitem(word, _coconut.slice(None, size)))[::-1]) for cut, size in skew.rows))  #182 (line in Coconut source)
    if [len(row) for _, row in rows] != [size for _, size in skew.rows]:  #183 (line in Coconut source)
        error("fillSkewPartitionWithRowWord: the word is too short")  #184 (line in Coconut source)
    return _coconut_tail_call_of(SkewTableau)(rows)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSkewPartitionWithRowWord)  #176 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def fillSkewPartitionWithColumnWord(skew: SkewPartition, xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> SkewTableau[_coconut_typevar_A_5]:  #188 (line in Coconut source)
    """
    fillSkewPartitionWithColumnWord :: SkewPartition -> [a] -> SkewTableau a
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of((dualSkewTableau))(fillSkewPartitionWithRowWord(dualSkewPartition(skew), xs))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSkewPartitionWithColumnWord)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def skewTableauRowContent(t: SkewTableau[int]) -> Maybe[Partition]:  #195 (line in Coconut source)
    """
    skewTableauRowContent :: SkewTableau Int -> Maybe Partition
    -- how many there are of each number, if the row word is a lattice word
    """  #199 (line in Coconut source)
    _coconut_where_word_0 = skewTableauRowWord(t)  #205 (line in Coconut source)


    if isLatticeWord(_coconut_where_word_0):  #202 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Partition(tuple((_coconut_where_word_0.count(i) for i in range(1, max(_coconut_where_word_0, default=0) + 1)))))  #201 (line in Coconut source)
    return nothing  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewTableauRowContent)  #195 (line in Coconut source)


__all__ = [  #208 (line in Coconut source)
    "SkewTableau",  #209 (line in Coconut source)
    "skewTableauShape",  #210 (line in Coconut source)
    "skewTableauWeight",  #211 (line in Coconut source)
    "dualSkewTableau",  #212 (line in Coconut source)
    "isSemiStandardSkewTableau",  #213 (line in Coconut source)
    "isStandardSkewTableau",  #214 (line in Coconut source)
    "semiStandardSkewTableaux",  #215 (line in Coconut source)
    "asciiSkewTableau",  #216 (line in Coconut source)
    "asciiSkewTableau_",  #217 (line in Coconut source)
    "skewTableauRowWord",  #218 (line in Coconut source)
    "skewTableauColumnWord",  #219 (line in Coconut source)
    "fillSkewPartitionWithRowWord",  #220 (line in Coconut source)
    "fillSkewPartitionWithColumnWord",  #221 (line in Coconut source)
    "skewTableauRowContent"]  #222 (line in Coconut source)
