#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae34522a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/Combinat/Tableaux/GelfandTsetlin.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Tableaux.GelfandTsetlin: Kostka numbers, which count the
semistandard tableaux with a shape and so many of each number, and the triangles of numbers that
stand for those tableaux.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Math.Combinat.ASCII import ASCII  #9 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import dominates  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import dualPieriRule  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import mkPartition  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import Partition  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import partitionWeight  #10 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import pieriRule  #10 (line in Coconut source)
from prelude.Math.Combinat.Tableaux import asciiTableau  #13 (line in Coconut source)


if TYPE_CHECKING:  #16 (line in Coconut source)
    Parts = _coconut.TypeAliasType("Parts", 'T.Tuple[int, ...]')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Parts = _coconut_type_alias('Parts', 'T.Tuple[int, ...]', _coconut.globals())  #16 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)

@_coconut_tco  #20 (line in Coconut source)
def _counted(counts: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]) -> T.Mapping[_coconut_typevar_A_0, T.Any]:  #19 (line in Coconut source)
    """The sums of the counts for each key."""  #20 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(collectby(_coconut.operator.itemgetter((0)), counts, value_func=_coconut.operator.itemgetter((1)), reduce_func=(_coconut.operator.add)))  #21 (line in Coconut source)


# Kostka numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counted)  #19 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def kostkaNumber(shape: Partition, content: Partition) -> int:  #27 (line in Coconut source)
    """
    kostkaNumber :: Partition -> Partition -> Int
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(countKostkaGelfandTsetlinPatterns)(shape, content)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kostkaNumber)  #27 (line in Coconut source)


def _without_strips(parts: Parts) -> T.List[Parts]:  #34 (line in Coconut source)
    """
    What's left of a partition without the boxes with the greatest number, no two of which can be
    in the same column: each part is at least the next one before.
    """  #38 (line in Coconut source)
    return [  #39 (line in Coconut source)
        tuple(_coconut.filter(None, found))  #40 (line in Coconut source)
        for found in cartesian_product(  #41 (line in Coconut source)
            *(range(after, part + 1) for part, after in windowsof(2, (*parts, 0))))]  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_strips)  #34 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def kostkaNumbersWithGivenLambda(shape: Partition) -> T.Mapping[Partition, int]:  #47 (line in Coconut source)
    """
    kostkaNumbersWithGivenLambda :: Num coeff => Partition -> Map Partition coeff
    -- those that aren't 0, by their content
    """  #51 (line in Coconut source)
    # (each count is by what's left of the shape, and the content of what was taken from it)
    return _coconut_tail_call_of(_contents)({(shape.parts, ()): 1})  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kostkaNumbersWithGivenLambda)  #47 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _contents(counts: T.Mapping[(_coconut.typing.Tuple[Parts, Parts]), int]) -> T.Mapping[Partition, int]:  #56 (line in Coconut source)
    if (not any((left for left, _ in counts))):  #58 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)({Partition(content): n for (_, content), n in counts.items()})  #57 (line in Coconut source)
    return _coconut_tail_call_of(_contents)(_counted(  #59 (line in Coconut source)
        (((rest, taken), n)  #60 (line in Coconut source)
        for (left, content), n in counts.items()  #61 (line in Coconut source)
        for rest in (_without_strips(left) if left else [left,])  #62 (line in Coconut source)
        for taken in (_taken(content, sum(left) - sum(rest)),)  #63 (line in Coconut source)
        if taken is not None and (taken != content or not left))))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #56 (line in Coconut source)


def _taken(content: Parts, n: int) -> _coconut.typing.Optional[Parts]:  #68 (line in Coconut source)
    """A content with another number, or None if there's more of that than of the last one."""  #69 (line in Coconut source)
    return content if n == 0 else (*content, n) if not content or n <= content[-1] else None  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taken)  #68 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def kostkaNumbersWithGivenMu(content: Partition) -> T.Mapping[Partition, int]:  #73 (line in Coconut source)
    """
    kostkaNumbersWithGivenMu :: Partition -> Map Partition Int
    -- those that aren't 0, by their shape
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(iteratedPieriRule)(content.parts)  #78 (line in Coconut source)


# Gelfand-Tsetlin patterns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kostkaNumbersWithGivenMu)  #73 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    GT = _coconut.TypeAliasType("GT", 'T.List[T.List[int]]')  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    GT = _coconut_type_alias('GT', 'T.List[T.List[int]]', _coconut.globals())  #84 (line in Coconut source)



@_coconut_tco  #87 (line in Coconut source)
def asciiGT(pattern: GT) -> ASCII:  #87 (line in Coconut source)
    """
    asciiGT :: GT -> ASCII
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(asciiTableau)(pattern)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiGT)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def kostkaGelfandTsetlinPatterns(shape: Partition, content: Partition) -> T.List[GT]:  #94 (line in Coconut source)
    """
    kostkaGelfandTsetlinPatterns :: Partition -> Partition -> [GT]
    -- triangles whose rows and columns don't increase. The last numbers of the rows are the shape,
    -- the ones before those the shape of the tableau without its greatest number, and so on
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(kostkaGelfandTsetlinPatterns_)(shape, content.parts)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kostkaGelfandTsetlinPatterns)  #94 (line in Coconut source)


def kostkaGelfandTsetlinPatterns_(shape: Partition, content: _coconut.typing.Iterable[int]) -> T.List[GT]:  #103 (line in Coconut source)
    """
    kostkaGelfandTsetlinPatterns' :: Partition -> [Int] -> [GT]
    -- for a content that can be in any order
    """  #107 (line in Coconut source)
    _coconut_where_sizes_0 = tuple(content)  #114 (line in Coconut source)
    _coconut_where_size_0 = max(len(_coconut_where_sizes_0), len(shape.parts))  #115 (line in Coconut source)


    return ([] if not _is_possible(shape, _coconut_where_sizes_0) else [[],] if not shape.parts else sorted(([  #108 (line in Coconut source)
            [chain[_coconut_where_size_0 - i + j][j] for j in range(i + 1)] for i in range(_coconut_where_size_0)  #110 (line in Coconut source)
        ] for chain in _chains(shape.parts + (0,) * (_coconut_where_size_0 - len(shape.parts)), _coconut_where_sizes_0)),  #111 (line in Coconut source)
        key=_coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kostkaGelfandTsetlinPatterns_)  #103 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _is_possible(shape: Partition, sizes: Parts) -> bool:  #118 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        return min(sizes, default=0) >= 0 and sum(sizes) == partitionWeight(shape) and (  #119 (line in Coconut source)
            dominates(shape, mkPartition(sizes)))  #120 (line in Coconut source)
    else:  #119 (line in Coconut source)
        _coconut_tail_operand_0 = min(sizes, default=0) >= 0  #119 (line in Coconut source)
        if not _coconut_tail_operand_0:  #119 (line in Coconut source)
            return _coconut_tail_operand_0  #119 (line in Coconut source)
        _coconut_tail_operand_0 = sum(sizes) == partitionWeight(shape)  #119 (line in Coconut source)
        if not _coconut_tail_operand_0:  #120 (line in Coconut source)
            return _coconut_tail_operand_0  #120 (line in Coconut source)
        return _coconut_tail_call_of(dominates)(shape, mkPartition(sizes))  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_possible)  #118 (line in Coconut source)


def _interlaced(parts: Parts, total: int) -> T.List[Parts]:  #124 (line in Coconut source)
    """Numbers with a sum between those of a list, and so one fewer."""  #125 (line in Coconut source)
    return [  #126 (line in Coconut source)
        (x, *rest)  #127 (line in Coconut source)
        for x in range(  #128 (line in Coconut source)
            # (the others are at least all but the first two parts, and at most all but the first
            #  and the last)
            max(parts[1], total - sum(parts[1:-1])),  #131 (line in Coconut source)
            min(parts[0], total - sum(parts[2:])) + 1)  #132 (line in Coconut source)
        for rest in _interlaced(parts[1:], total - x)  #134 (line in Coconut source)
        ] if len(parts) > 1 else [(),] if total == 0 else []  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interlaced)  #124 (line in Coconut source)


def _chains(parts: Parts, sizes: Parts) -> T.List[T.List[Parts]]:  #138 (line in Coconut source)
    """The shapes with only the first number, the first two, … up to these parts, after an empty one."""  #139 (line in Coconut source)
    return [  #140 (line in Coconut source)
        [*chain, parts]  #141 (line in Coconut source)
        for before in _interlaced(parts, sum(sizes[:len(parts) - 1]))  #142 (line in Coconut source)
        for chain in _chains(before, sizes)  #143 (line in Coconut source)
        ] if parts else [[(),],]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chains)  #138 (line in Coconut source)


def countKostkaGelfandTsetlinPatterns(shape: Partition, content: Partition) -> int:  #147 (line in Coconut source)
    """
    countKostkaGelfandTsetlinPatterns :: Partition -> Partition -> Int
    """  #150 (line in Coconut source)
    _coconut_where_size_1 = max(len(content.parts), len(shape.parts))  #156 (line in Coconut source)


    return sum(reduce(  #151 (line in Coconut source)
        _coconut_partial(_count_before, content.parts),  #152 (line in Coconut source)
        range(_coconut_where_size_1 - 1, -1, -1),  #153 (line in Coconut source)
        {shape.parts + (0,) * (_coconut_where_size_1 - len(shape.parts)): 1}  #154 (line in Coconut source)
        ).values()) if _is_possible(shape, content.parts) else 0  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(countKostkaGelfandTsetlinPatterns)  #147 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _count_before(  #159 (line in Coconut source)
    sizes: Parts,  #160 (line in Coconut source)
    counts: T.Mapping[Parts, int],  #161 (line in Coconut source)
    length: int  #162 (line in Coconut source)
    ) -> T.Mapping[Parts, int]:  #163 (line in Coconut source)
    return _coconut_tail_call_of(_counted)(  #164 (line in Coconut source)
        ((before, n)  #165 (line in Coconut source)
        for parts, n in counts.items()  #166 (line in Coconut source)
        for before in _interlaced(parts, sum(sizes[:length]))))  #167 (line in Coconut source)


# The iterated Pieri rule:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count_before)  #159 (line in Coconut source)


def _iterated(  #174 (line in Coconut source)
    rule: _coconut.typing.Callable[[Partition, int], T.List[Partition]],  #175 (line in Coconut source)
    start: (_coconut.typing.Tuple[Partition, T.Any]),  #176 (line in Coconut source)
    ns: _coconut.typing.Iterable[int]  #177 (line in Coconut source)
    ) -> T.Mapping[Partition, T.Any]:  #178 (line in Coconut source)
    return reduce(  #179 (line in Coconut source)
        lambda counts, n: _counted(((q, c) for p, c in counts.items() for q in rule(p, n))),  #180 (line in Coconut source)
        ns,  #181 (line in Coconut source)
        frozendict([start,]))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterated)  #174 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def iteratedPieriRule(ns: _coconut.typing.Iterable[int]) -> T.Mapping[Partition, int]:  #186 (line in Coconut source)
    """
    iteratedPieriRule :: Num coeff => [Int] -> Map Partition coeff
    -- the Schur functions whose sum is the product of h[n] for each n
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(iteratedPieriRule_)(Partition(()), ns)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iteratedPieriRule)  #186 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def iteratedPieriRule_(p: Partition, ns: _coconut.typing.Iterable[int]) -> T.Mapping[Partition, int]:  #194 (line in Coconut source)
    """
    iteratedPieriRule' :: Num coeff => Partition -> [Int] -> Map Partition coeff
    -- the same times s[p]
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(iteratedPieriRule2_)((p, 1), ns)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iteratedPieriRule_)  #194 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def iteratedPieriRule2_(  #202 (line in Coconut source)
    start: (_coconut.typing.Tuple[Partition, T.Any]),  #203 (line in Coconut source)
    ns: _coconut.typing.Iterable[int]  #204 (line in Coconut source)
    ) -> T.Mapping[Partition, T.Any]:  #205 (line in Coconut source)
    """
    iteratedPieriRule'' :: Num coeff => (Partition, coeff) -> [Int] -> Map Partition coeff
    -- the same times s[p] and a coefficient
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_iterated)(pieriRule, start, ns)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iteratedPieriRule2_)  #202 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def iteratedDualPieriRule(ns: _coconut.typing.Iterable[int]) -> T.Mapping[Partition, int]:  #213 (line in Coconut source)
    """
    iteratedDualPieriRule :: Num coeff => [Int] -> Map Partition coeff
    -- the Schur functions whose sum is the product of e[n] for each n
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(iteratedDualPieriRule_)(Partition(()), ns)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iteratedDualPieriRule)  #213 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def iteratedDualPieriRule_(p: Partition, ns: _coconut.typing.Iterable[int]) -> T.Mapping[Partition, int]:  #221 (line in Coconut source)
    """
    iteratedDualPieriRule' :: Num coeff => Partition -> [Int] -> Map Partition coeff
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(iteratedDualPieriRule2_)((p, 1), ns)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iteratedDualPieriRule_)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def iteratedDualPieriRule2_(  #228 (line in Coconut source)
    start: (_coconut.typing.Tuple[Partition, T.Any]),  #229 (line in Coconut source)
    ns: _coconut.typing.Iterable[int]  #230 (line in Coconut source)
    ) -> T.Mapping[Partition, T.Any]:  #231 (line in Coconut source)
    """
    iteratedDualPieriRule'' :: Num coeff => (Partition, coeff) -> [Int] -> Map Partition coeff
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_iterated)(dualPieriRule, start, ns)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iteratedDualPieriRule2_)  #228 (line in Coconut source)


__all__ = [  #238 (line in Coconut source)
    "kostkaNumber",  #239 (line in Coconut source)
    "kostkaNumbersWithGivenLambda",  #240 (line in Coconut source)
    "kostkaNumbersWithGivenMu",  #241 (line in Coconut source)
    "GT",  #242 (line in Coconut source)
    "asciiGT",  #243 (line in Coconut source)
    "kostkaGelfandTsetlinPatterns",  #244 (line in Coconut source)
    "kostkaGelfandTsetlinPatterns_",  #245 (line in Coconut source)
    "countKostkaGelfandTsetlinPatterns",  #246 (line in Coconut source)
    "iteratedPieriRule",  #247 (line in Coconut source)
    "iteratedPieriRule_",  #248 (line in Coconut source)
    "iteratedPieriRule2_",  #249 (line in Coconut source)
    "iteratedDualPieriRule",  #250 (line in Coconut source)
    "iteratedDualPieriRule_",  #251 (line in Coconut source)
    "iteratedDualPieriRule2_"]  #252 (line in Coconut source)
