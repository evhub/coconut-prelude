#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c005063

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/Combinat/Tableaux/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Tableaux: partitions' pictures with something in each box, as
lists of rows.

    from prelude.Math.Combinat.Partitions import Partition
    from prelude.Math.Combinat.Tableaux import standardYoungTableaux
    standardYoungTableaux(Partition((2, 1)))     # [[[1, 3], [2]], [[1, 2], [3]]]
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



import math as _math  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.Math.Combinat.ASCII import ASCII  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiShow  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import HRight  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import HSepSpaces  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import tabulate  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import VSepEmpty  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import VTop  #13 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import factorial  #16 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import dualPartition  #17 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import elements  #17 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import Partition  #17 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import partitionWeight  #17 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import toPartition  #17 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    Tableau = _coconut.TypeAliasType("Tableau", 'T.List[T.List[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Tableau = _coconut_type_alias('Tableau', 'T.List[T.List[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #22 (line in Coconut source)



@_coconut_tco  #25 (line in Coconut source)
def asciiTableau(t: Tableau[T.Any]) -> ASCII:  #25 (line in Coconut source)
    """
    asciiTableau :: Show a => Tableau a -> ASCII
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(  #29 (line in Coconut source)
        (HRight(), VTop()),  #30 (line in Coconut source)
        (HSepSpaces(1), VSepEmpty()),  #31 (line in Coconut source)
        [list(map(asciiShow, row)) for row in t])  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiTableau)  #25 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def tableauShape(t: Tableau[T.Any]) -> Partition:  #36 (line in Coconut source)
    """
    tableauShape :: Tableau a -> Partition
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of((toPartition))(  #40 (line in Coconut source)
        (map)(len, t))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableauShape)  #36 (line in Coconut source)


def tableauWeight(t: Tableau[T.Any]) -> int:  #47 (line in Coconut source)
    """
    tableauWeight :: Tableau a -> Int
    """  #50 (line in Coconut source)
    return sum(_coconut.map(len, t))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableauWeight)  #47 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)

def dualTableau(t: Tableau[_coconut_typevar_A_1]) -> Tableau[_coconut_typevar_A_1]:  #54 (line in Coconut source)
    """
    dualTableau :: Tableau a -> Tableau a
    -- with rows for columns
    """  #58 (line in Coconut source)
    return [  #59 (line in Coconut source)
        [row[i] for row in t if i < len(row)] for i in range(max(_coconut.map(len, t), default=0))]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dualTableau)  #54 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

def tableauContent(t: Tableau[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #64 (line in Coconut source)
    """
    tableauContent :: Tableau a -> [a]
    """  #67 (line in Coconut source)
    return (  #68 (line in Coconut source)
        (list)(  #71 (line in Coconut source)
        (flatten)(t)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableauContent)  #64 (line in Coconut source)


def hooks(p: Partition) -> Tableau[(_coconut.typing.Tuple[int, int])]:  #75 (line in Coconut source)
    """
    hooks :: Partition -> Tableau (Int, Int)
    -- how many boxes there are to the right of each, and below it, both with itself
    """  #79 (line in Coconut source)
    _coconut_where_columns_0 = dualPartition(p).parts  #84 (line in Coconut source)


    return [  #80 (line in Coconut source)
        [(part - j, below - i) for j, below in enumerate(_coconut_where_columns_0[:part])]  #81 (line in Coconut source)
        for i, part in enumerate(p.parts)]  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hooks)  #75 (line in Coconut source)


def hookLengths(p: Partition) -> Tableau[int]:  #87 (line in Coconut source)
    """
    hookLengths :: Partition -> Tableau Int
    """  #90 (line in Coconut source)
    return [[right + down - 1 for right, down in row] for row in hooks(p)]  #91 (line in Coconut source)


# Words:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hookLengths)  #87 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #97 (line in Coconut source)

def rowWord(t: Tableau[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #97 (line in Coconut source)
    """
    rowWord :: Tableau a -> [a]
    -- the rows, from the last
    """  #101 (line in Coconut source)
    return (  #102 (line in Coconut source)
        (list)(  #105 (line in Coconut source)
        (flatten)(  #104 (line in Coconut source)
        t[::-1])))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowWord)  #97 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #109 (line in Coconut source)

def rowWordToTableau(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> Tableau[_coconut_typevar_A_4]:  #109 (line in Coconut source)
    """
    rowWordToTableau :: Ord a => [a] -> Tableau a
    -- with a new row wherever a word goes down
    """  #113 (line in Coconut source)
    return reduce(_add_letter, xs, [])[::-1]  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowWordToTableau)  #109 (line in Coconut source)


def _add_letter(rows: Tableau[T.Any], x: T.Any) -> Tableau[T.Any]:  #117 (line in Coconut source)
    return [*rows[:-1], rows[-1] + [x,]] if rows and rows[-1][-1] <= x else [*rows, [x,]]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_letter)  #117 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def columnWord(t: Tableau[_coconut_typevar_A_5]) -> T.List[_coconut_typevar_A_5]:  #121 (line in Coconut source)
    """
    columnWord :: Tableau a -> [a]
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of((rowWord))(  #125 (line in Coconut source)
        (dualTableau)(t))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnWord)  #121 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def columnWordToTableau(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Tableau[_coconut_typevar_A_6]:  #132 (line in Coconut source)
    """
    columnWordToTableau :: Ord a => [a] -> Tableau a
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of((dualTableau))(  #136 (line in Coconut source)
        (rowWordToTableau)(xs))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnWordToTableau)  #132 (line in Coconut source)


def isLatticeWord(xs: _coconut.typing.Iterable[int]) -> bool:  #143 (line in Coconut source)
    """
    isLatticeWord :: [Int] -> Bool
    -- whether it has no more 2s than 1s, 3s than 2s, … up to any place in it
    """  #147 (line in Coconut source)
    _coconut_where_word_0 = list(xs)  #152 (line in Coconut source)


    # Semistandard tableaux:


    return all(  #148 (line in Coconut source)
        (x == 1 or _coconut_where_word_0[:i + 1].count(x) <= _coconut_where_word_0[:i].count(x - 1)  #149 (line in Coconut source)
        for i, x in enumerate(_coconut_where_word_0)))  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLatticeWord)  #143 (line in Coconut source)


def isSemiStandardTableau(t: Tableau[int]) -> bool:  #158 (line in Coconut source)
    """
    isSemiStandardTableau :: Tableau Int -> Bool
    -- whether its rows don't decrease, and its columns increase
    """  #162 (line in Coconut source)
    return (  #163 (line in Coconut source)
        all((x <= y for row in t for x, y in windowsof(2, row)))  #164 (line in Coconut source)
        and all((x < y for column in dualTableau(t) for x, y in windowsof(2, column))))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSemiStandardTableau)  #158 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def semiStandardYoungTableaux(n: int, p: Partition) -> T.List[Tableau[int]]:  #169 (line in Coconut source)
    """
    semiStandardYoungTableaux :: Int -> Partition -> [Tableau Int]
    -- all of those of the numbers from 1 to n
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(n, p.parts, [0,] * sum(p.parts[:1]))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiStandardYoungTableaux)  #169 (line in Coconut source)


def _filled(  #177 (line in Coconut source)
    n: int,  #178 (line in Coconut source)
    parts: T.Tuple[int, ...],  #179 (line in Coconut source)
    above: T.List[int]  #180 (line in Coconut source)
    ) -> T.List[Tableau[int]]:  #181 (line in Coconut source)
    return [  #182 (line in Coconut source)
        [row, *rest]  #183 (line in Coconut source)
        for row in _rows(n, 1, above[:parts[0]])  #184 (line in Coconut source)
        for rest in _filled(n, parts[1:], row)  #185 (line in Coconut source)
        ] if parts else [[],]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #177 (line in Coconut source)


def _rows(n: int, least: int, above: T.List[int]) -> T.List[T.List[int]]:  #189 (line in Coconut source)
    """Rows that don't decrease, of numbers that are greater than those above them."""  #190 (line in Coconut source)
    return [  #191 (line in Coconut source)
        [x, *rest]  #192 (line in Coconut source)
        for x in range(max(least, above[0] + 1), n + 1)  #193 (line in Coconut source)
        for rest in _rows(n, x, above[1:])  #194 (line in Coconut source)
        ] if above else [[],]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #189 (line in Coconut source)


def countSemiStandardYoungTableaux(n: int, p: Partition) -> int:  #198 (line in Coconut source)
    """
    countSemiStandardYoungTableaux :: Int -> Partition -> Integer
    """  #201 (line in Coconut source)
    return _math.prod((n + j - i for i, j in elements(p))) // _hook_product(p)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countSemiStandardYoungTableaux)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _hook_product(p: Partition) -> int:  #205 (line in Coconut source)
    return _coconut_tail_call_of((_math.prod))(  #209 (line in Coconut source)
        (flatten)(  #208 (line in Coconut source)
        (hookLengths)(p)))  #207 (line in Coconut source)


# Standard tableaux:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hook_product)  #205 (line in Coconut source)


def isStandardTableau(t: Tableau[int]) -> bool:  #216 (line in Coconut source)
    """
    isStandardTableau :: Tableau Int -> Bool
    -- whether it's semistandard, with each number from 1 on once
    """  #220 (line in Coconut source)
    return isSemiStandardTableau(t) and (  #221 (line in Coconut source)
        sorted(tableauContent(t)) == list(range(1, tableauWeight(t) + 1)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStandardTableau)  #216 (line in Coconut source)


def standardYoungTableaux(p: Partition) -> T.List[Tableau[int]]:  #226 (line in Coconut source)
    """
    standardYoungTableaux :: Partition -> [Tableau Int]
    """  #229 (line in Coconut source)
    return [  #230 (line in Coconut source)
        # (the greatest number is in one of the corners)
        [*t[:i], (t[i] if i < len(t) else []) + [partitionWeight(p),], *t[i + 1:]]  #232 (line in Coconut source)
        for i, (part, after) in enumerate(windowsof(2, (*p.parts, 0)))  #233 (line in Coconut source)
        if part > after  #234 (line in Coconut source)
        for t in standardYoungTableaux(  #235 (line in Coconut source)
            Partition(tuple(_coconut.filter(None, (*p.parts[:i], part - 1, *p.parts[i + 1:])))))  #236 (line in Coconut source)
        ] if p.parts else [[],]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(standardYoungTableaux)  #226 (line in Coconut source)


def countStandardYoungTableaux(p: Partition) -> int:  #241 (line in Coconut source)
    """
    countStandardYoungTableaux :: Partition -> Integer
    """  #244 (line in Coconut source)
    return factorial(partitionWeight(p)) // _hook_product(p)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countStandardYoungTableaux)  #241 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "Tableau",  #249 (line in Coconut source)
    "asciiTableau",  #250 (line in Coconut source)
    "tableauShape",  #251 (line in Coconut source)
    "tableauWeight",  #252 (line in Coconut source)
    "dualTableau",  #253 (line in Coconut source)
    "tableauContent",  #254 (line in Coconut source)
    "hooks",  #255 (line in Coconut source)
    "hookLengths",  #256 (line in Coconut source)
    "rowWord",  #257 (line in Coconut source)
    "rowWordToTableau",  #258 (line in Coconut source)
    "columnWord",  #259 (line in Coconut source)
    "columnWordToTableau",  #260 (line in Coconut source)
    "isLatticeWord",  #261 (line in Coconut source)
    "isSemiStandardTableau",  #262 (line in Coconut source)
    "semiStandardYoungTableaux",  #263 (line in Coconut source)
    "countSemiStandardYoungTableaux",  #264 (line in Coconut source)
    "isStandardTableau",  #265 (line in Coconut source)
    "standardYoungTableaux",  #266 (line in Coconut source)
    "countStandardYoungTableaux"]  #267 (line in Coconut source)
