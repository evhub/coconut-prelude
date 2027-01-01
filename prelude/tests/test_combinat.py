#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff1001cf

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_combinat.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Math.Combinat, which compare its algorithms with definitions, and have
the package's own properties.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import itertools  #6 (line in Coconut source)
import math  #7 (line in Coconut source)
import random as pyrandom  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.foldable import toList  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import EQ  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.Data.Tree import Node  #15 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat")  # NOQA (all of it is tested)  #16 (line in Coconut source)
from prelude.Math.Combinat import *  # NOQA (all of it is tested)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #16 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Classes")  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Math.Combinat.Classes import *  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Multiset import partitionMultiset  #18 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Partitions.NonCrossing")  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Math.Combinat.Partitions.NonCrossing import *  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Partitions.Plane")  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Plane import *  # NOQA (all of it is tested)  #20 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (all of it is tested)  #20 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Partitions.Set")  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Set import *  # NOQA (all of it is tested)  #21 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (all of it is tested)  #21 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Partitions.Skew")  # NOQA (all of it is tested)  #22 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import *  # NOQA (all of it is tested)  #22 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (all of it is tested)  #22 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Partitions.Skew.Ribbon")  # NOQA (all of it is tested)  #23 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew.Ribbon import *  # NOQA (all of it is tested)  #23 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (all of it is tested)  #23 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Vector import vectorPartitions  #24 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Sets.VennDiagrams")  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Math.Combinat.Sets.VennDiagrams import *  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Tableaux.GelfandTsetlin")  # NOQA (all of it is tested)  #26 (line in Coconut source)
from prelude.Math.Combinat.Tableaux.GelfandTsetlin import *  # NOQA (all of it is tested)  #26 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (all of it is tested)  #26 (line in Coconut source)
_coconut_star_import_9 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Tableaux.LittlewoodRichardson")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Math.Combinat.Tableaux.LittlewoodRichardson import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_9.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_10 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Tableaux.Skew")  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Math.Combinat.Tableaux.Skew import *  # NOQA (all of it is tested)  #28 (line in Coconut source)
_coconut_star_import_10.finish()  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.System.Random import mkStdGen  #29 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def drawn(x: T.Any) -> str:  #33 (line in Coconut source)
    return _coconut_tail_call_of((str))((x if (isinstance)(x, ASCII) else ascii(x)))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #33 (line in Coconut source)


small: _coconut.typing.Sequence[Partition] = allPartitions(8)  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


# Partitions:


def test_partitions() -> None:  #42 (line in Coconut source)
    assert [p.parts for p in partitions(4)] == [  #43 (line in Coconut source)
        (1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)]  #44 (line in Coconut source)
    assert [len(partitions(n)) for n in range(12)] == [  #46 (line in Coconut source)
        countPartitions(n) for n in range(12)]  #47 (line in Coconut source)
    assert partitions(9) == sorted(partitions(9)) and len(small) == countAllPartitions(8)  #49 (line in Coconut source)
    assert countPartitions(100) == 190569292 and countPartitions(-1) == 0  #50 (line in Coconut source)
    assert countPartitions(5000) % 10**6 == 144349  #51 (line in Coconut source)
    assert partitions(0) == [emptyPartition,] and partitions(-1) == []  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_partitions)  #42 (line in Coconut source)


def test_boxes() -> None:  #55 (line in Coconut source)
    boxes = [(3, 4), (4, 3), (0, 2), (2, 0), (5, 1)]  #56 (line in Coconut source)
    assert [  #57 (line in Coconut source)
        partitions_(box, n) for box in boxes for n in range(10)  #58 (line in Coconut source)
        ] == [[  #59 (line in Coconut source)
            p  #61 (line in Coconut source)
            for p in partitions(n)  #62 (line in Coconut source)
            if partitionHeight(p) <= height and partitionWidth(p) <= width]  #63 (line in Coconut source)
        for height, width in boxes  #65 (line in Coconut source)
        for n in range(10)]  #66 (line in Coconut source)
    assert [countPartitions_((3, 4), n) for n in range(14)] == [  #68 (line in Coconut source)
        len(partitions_((3, 4), n)) for n in range(14)]  #69 (line in Coconut source)
    assert [len(allPartitions_(box)) for box in boxes] == [  #71 (line in Coconut source)
        countAllPartitions_(box) for box in boxes]  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_boxes)  #55 (line in Coconut source)


def test_kinds_of_partitions() -> None:  #76 (line in Coconut source)
    assert [partitionsWithKParts(k, n) for n in range(9) for k in range(10)] == [  #77 (line in Coconut source)
        [p for p in partitions(n) if numberOfParts(p) == k]  #78 (line in Coconut source)
        for n in range(9)  #79 (line in Coconut source)
        for k in range(10)]  #80 (line in Coconut source)
    assert [countPartitionsWithKParts(k, n) for n in range(9) for k in range(10)] == [  #82 (line in Coconut source)
        len(partitionsWithKParts(k, n)) for n in range(9) for k in range(10)]  #83 (line in Coconut source)
    assert partitionsWithOddParts(9) == [  #85 (line in Coconut source)
        p for p in partitions(9) if all((x % 2 for x in p.parts))]  #86 (line in Coconut source)
    assert partitionsWithDistinctParts(9) == [  #88 (line in Coconut source)
        p for p in partitions(9) if len(set(p.parts)) == len(p.parts)]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kinds_of_partitions)  #76 (line in Coconut source)


def test_parts_of_a_partition() -> None:  #93 (line in Coconut source)
    p = Partition((5, 4, 1))  #94 (line in Coconut source)
    assert (dualPartition(p), diffSequence(p), heightWidth(p), weight(p)) == (  #95 (line in Coconut source)
        Partition((3, 2, 2, 2, 1)), (1, 3, 1), (5, 3), 10)  #96 (line in Coconut source)
    assert all((dual(dual(q)) == q and weight(dual(q)) == weight(q) for q in small))  #98 (line in Coconut source)
    assert all(  #99 (line in Coconut source)
        (sorted(((j, i) for i, j in elements(q))) == elements(dual(q)) for q in small))  #100 (line in Coconut source)
    assert all(  #102 (line in Coconut source)
        (fromExponentialForm(toExponentialForm(q)) == q  #103 (line in Coconut source)
        and fromExponentVector(toExponentVector(q)) == q  #104 (line in Coconut source)
        for q in small))  #105 (line in Coconut source)
    assert toExponentialForm(Partition((3, 3, 1))) == [(1, 1), (3, 2)]  #107 (line in Coconut source)
    assert toExponentVector(Partition((3, 3, 1))) == [1, 0, 2]  #108 (line in Coconut source)
    assert dropTailingZeros([0, 1, 0, 0]) == [0, 1] and dropTailingZeros([0,]) == []  #109 (line in Coconut source)
    assert unionOfPartitions(p, Partition((4, 2))) == Partition((5, 4, 4, 2, 1))  #110 (line in Coconut source)
    assert sumOfPartitions(p, Partition((4, 2))) == Partition((9, 6, 1))  #111 (line in Coconut source)
    assert mkPartition([1, 0, 3]) == Partition((3, 1)) == toPartition([3, 1])  #112 (line in Coconut source)
    assert (  #113 (line in Coconut source)
        isEmpty(emptyPartition) and not isEmpty(p) and height(p) == 5 and width(p) == 3)  #114 (line in Coconut source)
    assert raised(lambda: toPartition([1, 3])) and raised(lambda: toPartition([1, 0]))  #116 (line in Coconut source)
    assert fromPartition(p) == (5, 4, 1)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_a_partition)  #93 (line in Coconut source)


def test_orders_of_partitions() -> None:  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def naive(p, q):  #121 (line in Coconut source)
        return _coconut_tail_call_of(all)(  #121 (line in Coconut source)
            (sum(p.parts[:i]) >= sum(q.parts[:i]) for i in range(1, len(q.parts) + 1)))  #122 (line in Coconut source)


    assert all((dominates(p, q) == naive(p, q) for p in small for q in small))  #125 (line in Coconut source)
    assert all(  #126 (line in Coconut source)
        (dominatedPartitions(p) == [q for q in partitions(weight(p)) if naive(p, q)]  #127 (line in Coconut source)
        and dominatingPartitions(p) == [q for q in partitions(weight(p)) if naive(q, p)]  #128 (line in Coconut source)
        for p in small))  #129 (line in Coconut source)
    p, q = Partition((3, 3)), Partition((4, 1, 1))  #131 (line in Coconut source)
    assert dominanceCompare(p, q) == nothing and dominanceCompare(p, p) == Just(EQ())  #132 (line in Coconut source)
    assert [conj.fromConjLex for conj in sorted(map(ConjLex, partitions(4)))] == sorted(  #133 (line in Coconut source)
        partitions(4), key=(lambda r: dual(r).parts), reverse=True)  #134 (line in Coconut source)
    assert conjugateLexicographicCompare(p, p) == EQ()  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_orders_of_partitions)  #120 (line in Coconut source)


def test_partitions_inside_others() -> None:  #139 (line in Coconut source)
    def naive(p, q):  #140 (line in Coconut source)
        return {*elements(p)} <= {*elements(q)}  #140 (line in Coconut source)

    assert all((isSubPartitionOf(p, q) == naive(p, q) for p in small for q in small))  #141 (line in Coconut source)
    assert all((isSuperPartitionOf(q, p) == naive(p, q) for p in small for q in small))  #142 (line in Coconut source)
    assert all(  #143 (line in Coconut source)
        (subPartitions(n, p) == [q for q in partitions(n) if naive(q, p)]  #144 (line in Coconut source)
        for p in small  #145 (line in Coconut source)
        for n in range(9)))  #146 (line in Coconut source)
    assert all((sorted(allSubPartitions(p)) == [  #148 (line in Coconut source)
        q for q in sorted(small) if naive(q, p)  #149 (line in Coconut source)
        ] for p in small))  #150 (line in Coconut source)
    assert all(  #151 (line in Coconut source)
        (superPartitions(n, p) == [q for q in partitions(n) if naive(p, q)]  #152 (line in Coconut source)
        for p in allPartitions(5)  #153 (line in Coconut source)
        for n in range(9)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_partitions_inside_others)  #139 (line in Coconut source)


def test_pieri_rules() -> None:  #158 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def strip(p, q):  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            return all(  #159 (line in Coconut source)
                (x >= y >= z for (x, z), y in zip(  #160 (line in Coconut source)
                    windowsof(2, (*p.parts, 0)), (*q.parts, *(0,) * len(p.parts))))) and isSubPartitionOf(q, p)  #161 (line in Coconut source)
        else:  #159 (line in Coconut source)
            _coconut_tail_operand_0 = all(  #159 (line in Coconut source)
                (x >= y >= z for (x, z), y in zip(  #160 (line in Coconut source)
                    windowsof(2, (*p.parts, 0)), (*q.parts, *(0,) * len(p.parts)))))  #161 (line in Coconut source)
            if not _coconut_tail_operand_0:  #163 (line in Coconut source)
                return _coconut_tail_operand_0  #163 (line in Coconut source)
            return _coconut_tail_call_of(isSubPartitionOf)(q, p)  #163 (line in Coconut source)



    cases = [(p, n) for p in allPartitions(5) for n in range(5)]  #165 (line in Coconut source)
    assert all(  #166 (line in Coconut source)
        (sorted(pieriRule(p, n)) == [q for q in partitions(weight(p) + n) if strip(q, p)]  #167 (line in Coconut source)
        for p, n in cases))  #168 (line in Coconut source)
    assert all(  #170 (line in Coconut source)
        (sorted(dualPieriRule(p, n)) == sorted(map(dual, pieriRule(dual(p), n)))  #171 (line in Coconut source)
        for p, n in cases))  #172 (line in Coconut source)
    assert pieriRule(emptyPartition, -1) == []  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pieri_rules)  #158 (line in Coconut source)


def test_random_partitions() -> None:  #177 (line in Coconut source)
    found, _ = randomPartitions(2000, 5, mkStdGen(3))  #178 (line in Coconut source)
    counts = [found.count(p) for p in partitions(5)]  #179 (line in Coconut source)
    assert sum(counts) == 2000 and min(counts) > 220  #180 (line in Coconut source)
    assert weight(randomPartition(60, mkStdGen(1))[0]) == 60  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_partitions)  #177 (line in Coconut source)


def test_ferrers_diagrams() -> None:  #184 (line in Coconut source)
    p = Partition((5, 4, 1))  #185 (line in Coconut source)
    assert drawn(p) == "@@@@@\n@@@@ \n@    "  #186 (line in Coconut source)
    assert drawn(asciiFerrersDiagram_(FrenchNotation(), "#", p)) == "#    \n#### \n#####"  #187 (line in Coconut source)
    assert drawn(asciiFerrersDiagram_(EnglishNotationCCW(), "@", p)) == (  #188 (line in Coconut source)
        "@  \n@@ \n@@ \n@@ \n@@@")  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ferrers_diagrams)  #184 (line in Coconut source)


def test_set_partitions() -> None:  #193 (line in Coconut source)
    assert [p.sets for p in setPartitions(3)] == [  #194 (line in Coconut source)
        ((1,), (2,), (3,)), ((1,), (2, 3)), ((1, 2), (3,)), ((1, 3), (2,)), ((1, 2, 3),)]  #195 (line in Coconut source)
    assert [len(set(setPartitions(n))) for n in range(8)] == [  #197 (line in Coconut source)
        countSetPartitions(n) for n in range(8)]  #198 (line in Coconut source)
    assert all(  #200 (line in Coconut source)
        (sorted(setPartitionsWithKParts(k, 6)) == sorted(  #201 (line in Coconut source)
            (p for p in setPartitions(6) if numberOfParts(p) == k))  #202 (line in Coconut source)
        and len(setPartitionsWithKParts(k, 6)) == countSetPartitionsWithKParts(k, 6)  #204 (line in Coconut source)
        for k in range(8)))  #205 (line in Coconut source)
    p = toSetPartition([[3, 1], [2,], [5, 4]])  #207 (line in Coconut source)
    assert fromSetPartition(p) == ((1, 3), (2,), (4, 5)) == toSetPartition(p.sets).sets  #208 (line in Coconut source)
    assert setPartitionShape(p) == Partition((2, 2, 1))  #209 (line in Coconut source)
    assert raised(lambda: toSetPartition([[1,], [3,]])) and raised(  #210 (line in Coconut source)
        lambda: toSetPartition([[1,], []]))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_partitions)  #193 (line in Coconut source)


def test_vector_and_multiset_partitions() -> None:  #215 (line in Coconut source)
    assert vectorPartitions([1, 2]) == [  #216 (line in Coconut source)
        [(1, 2),], [(1, 1), (0, 1)], [(1, 0), (0, 2)], [(1, 0), (0, 1), (0, 1)]]  #217 (line in Coconut source)
    assert [len(vectorPartitions([n,])) for n in range(8)] == [  #219 (line in Coconut source)
        countPartitions(n) for n in range(8)]  #220 (line in Coconut source)
    assert len(vectorPartitions([1,] * 5)) == countSetPartitions(5)  #222 (line in Coconut source)
    assert partitionMultiset("abb") == [  #223 (line in Coconut source)
        [["a", "b", "b"],],  #224 (line in Coconut source)
        [["a", "b"], ["b",]],  #225 (line in Coconut source)
        [["a",], ["b", "b"]],  #226 (line in Coconut source)
        [["a",], ["b",], ["b",]]]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_and_multiset_partitions)  #215 (line in Coconut source)


def test_non_crossing_partitions() -> None:  #231 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def crosses(sets):  #232 (line in Coconut source)
        return _coconut_tail_call_of(any)(  #232 (line in Coconut source)
            (a < b < c < d  #233 (line in Coconut source)
            for s, t in itertools.permutations(sets, 2)  #234 (line in Coconut source)
            for a, c in itertools.combinations(sorted(s), 2)  #235 (line in Coconut source)
            for b, d in itertools.combinations(sorted(t), 2)))  #236 (line in Coconut source)


    assert all(  #239 (line in Coconut source)
        ({p for p in map(setPartitionToNonCrossing, setPartitions(n)) if p != nothing}  #240 (line in Coconut source)
        == set(map(Just, nonCrossingPartitions(n)))  #241 (line in Coconut source)
        and len(nonCrossingPartitions(n)) == countNonCrossingPartitions(n)  #242 (line in Coconut source)
        for n in range(7)))  #243 (line in Coconut source)
    assert all(  #245 (line in Coconut source)
        ((setPartitionToNonCrossing(p) == nothing) == crosses(p.sets)  #246 (line in Coconut source)
        for p in setPartitions(6)))  #247 (line in Coconut source)
    assert all(  #249 (line in Coconut source)
        (sorted(nonCrossingPartitionsWithKParts(k, 6)) == sorted(  #250 (line in Coconut source)
            (p for p in nonCrossingPartitions(6) if numberOfParts(p) == k)  #251 (line in Coconut source)
        ) and countNonCrossingPartitionsWithKParts(k, 6) == len(  #252 (line in Coconut source)
            nonCrossingPartitionsWithKParts(k, 6))  #253 (line in Coconut source)
        for k in range(8)))  #255 (line in Coconut source)
    p = toNonCrossing([[1, 4, 2], [3,], [5,]])  #257 (line in Coconut source)
    assert fromNonCrossing(p) == ((3,), (4, 2, 1), (5,))  #258 (line in Coconut source)
    assert dyckPathToNonCrossingPartition(nonCrossingPartitionToDyckPath(p)) == p  #259 (line in Coconut source)
    assert raised(lambda: toNonCrossing([[1, 3], [2, 4]])) and raised(  #260 (line in Coconut source)
        lambda: toNonCrossing([[2,],]))  #261 (line in Coconut source)
    assert raised(lambda: dyckPathToNonCrossingPartition((UpStep(),)))  #263 (line in Coconut source)
    q, _ = randomNonCrossingPartition(20, mkStdGen(5))  #264 (line in Coconut source)
    assert toNonCrossing(q.sets) == q  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_non_crossing_partitions)  #231 (line in Coconut source)


def test_plane_partitions() -> None:  #268 (line in Coconut source)
    assert [len(set(planePartitions(n))) for n in range(9)] == [  #269 (line in Coconut source)
        1,  #270 (line in Coconut source)
        1,  #271 (line in Coconut source)
        3,  #272 (line in Coconut source)
        6,  #273 (line in Coconut source)
        13,  #274 (line in Coconut source)
        24,  #275 (line in Coconut source)
        48,  #276 (line in Coconut source)
        86,  #277 (line in Coconut source)
        160]  #278 (line in Coconut source)
    assert all(  #280 (line in Coconut source)
        (weight(p) == 6 and isValidPlanePart(p.rows) and stackLayers(  #281 (line in Coconut source)
            planePartLayers(p)  #282 (line in Coconut source)
        ) == p  #283 (line in Coconut source)
        for p in planePartitions(6)))  #284 (line in Coconut source)
    p = toPlanePart([[5, 4, 3, 3, 1], [4, 4, 2, 1], [3, 2], [2, 1], [1,], [1,], [0,]])  #286 (line in Coconut source)
    assert (  #287 (line in Coconut source)
        planePartShape(p) == Partition((5, 4, 2, 2, 1, 1)) and planePartZHeight(p) == 5)  #288 (line in Coconut source)
    assert planePartWeight(p) == 37 and fromPlanePart(p)[2] == (3, 2)  #290 (line in Coconut source)
    assert planePartLayers(p)[-1] == Partition((1,))  #291 (line in Coconut source)
    assert singleLayer(Partition((2, 1))) == PlanePart(((1, 1), (1,)))  #292 (line in Coconut source)
    assert isEmpty(PlanePart(())) and planePartLayers(PlanePart(())) == []  #293 (line in Coconut source)
    assert not isValidPlanePart([[1, 2],]) and not isValidPlanePart([[1,], [2,]])  #294 (line in Coconut source)
    assert not isValidPlanePart([[1,], [1, 1]])  #295 (line in Coconut source)
    assert raised(lambda: stackLayers([Partition((1,)), Partition((2,))]))  #296 (line in Coconut source)


# Skew partitions and ribbons:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plane_partitions)  #268 (line in Coconut source)


skews: _coconut.typing.Sequence[SkewPartition] = [  #302 (line in Coconut source)
    skew for p in allPartitions(6) for skew in allSkewPartitionsWithOuterShape(p)]  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)


def test_skew_partitions() -> None:  #307 (line in Coconut source)
    skew = mkSkewPartition((Partition((9, 7, 3, 2, 2, 1)), Partition((5, 3, 2, 1))))  #308 (line in Coconut source)
    assert (  #309 (line in Coconut source)
        skew.rows == ((5, 4), (3, 4), (2, 1), (1, 1), (0, 2), (0, 1))  #310 (line in Coconut source)
        and weight(skew) == 13)  #311 (line in Coconut source)
    assert all(  #313 (line in Coconut source)
        (mkSkewPartition(fromSkewPartition(s)) == s and dual(dual(s)) == s for s in skews))  #314 (line in Coconut source)
    assert all(  #316 (line in Coconut source)
        ({(j, i) for i, j in skewPartitionElements(s)} == {  #317 (line in Coconut source)
            *skewPartitionElements(dual(s))}  #318 (line in Coconut source)
        for s in skews))  #320 (line in Coconut source)
    assert outerPartition(skew).parts[0] == 9 and innerPartition(skew).parts[0] == 5  #322 (line in Coconut source)
    assert safeSkewPartition((Partition((1,)), Partition((2,)))) == nothing  #323 (line in Coconut source)
    assert raised(lambda: mkSkewPartition((Partition((1,)), Partition((2,)))))  #324 (line in Coconut source)
    assert all(  #325 (line in Coconut source)
        (skewPartitionsWithOuterShape(p, n) == [  #326 (line in Coconut source)
            mkSkewPartition((p, q))  #327 (line in Coconut source)
            for q in partitions(weight(p) - n)  #328 (line in Coconut source)
            if isSubPartitionOf(q, p)]  #329 (line in Coconut source)
        for p in allPartitions(5)  #331 (line in Coconut source)
        for n in range(weight(p) + 1)))  #332 (line in Coconut source)
    assert all(  #334 (line in Coconut source)
        (innerPartition(s) == p and weight(s) == n  #335 (line in Coconut source)
        for p in allPartitions(4)  #336 (line in Coconut source)
        for n in range(4)  #337 (line in Coconut source)
        for s in skewPartitionsWithInnerShape(p, n)))  #338 (line in Coconut source)
    assert normalizeSkewPartition(SkewPartition(((3, 0), (3, 1), (1, 2)))) == SkewPartition(  #340 (line in Coconut source)
        ((2, 1), (0, 2)))  #341 (line in Coconut source)
    other = mkSkewPartition((Partition((4, 3)), Partition((2, 1))))  #343 (line in Coconut source)
    assert drawn(other) == "..@@\n.@@ "  #344 (line in Coconut source)
    assert (  #345 (line in Coconut source)
        drawn(asciiSkewFerrersDiagram_(("#", " "), FrenchNotation(), other))  #346 (line in Coconut source)
        == " ## \n  ##")  #347 (line in Coconut source)
    assert drawn(asciiSkewFerrersDiagram_(("@", "."), EnglishNotationCCW(), other)) == (  #349 (line in Coconut source)
        "@ \n@@\n.@\n..")  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_skew_partitions)  #307 (line in Coconut source)


def test_corners() -> None:  #354 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def without(p, box):  #355 (line in Coconut source)
        return _coconut_tail_call_of((dropTailingZeros))(  #357 (line in Coconut source)
            tuple(  #355 (line in Coconut source)
            (n - (i == box[0] and n == box[1]) for i, n in enumerate(p.parts, start=1))))  #356 (line in Coconut source)


    assert all(({  #359 (line in Coconut source)
            isPartition(without(p, (i, p.parts[i - 1]))) and i  #361 (line in Coconut source)
            for i in range(1, len(p.parts) + 1)}  #362 (line in Coconut source)
        - {False} == {i for i, _ in outerCornerBoxes(p)}  #364 (line in Coconut source)
        for p in small))  #365 (line in Coconut source)
    p = Partition((5, 3, 3, 1))  #367 (line in Coconut source)
    assert outerCorners(p) == [(1, 5), (3, 3), (4, 1)]  #368 (line in Coconut source)
    assert innerCornerBoxes(p) == [(1, 3), (3, 1)]  #369 (line in Coconut source)
    assert extendedInnerCorners(p) == [(0, 5), (1, 3), (3, 1), (4, 0)]  #370 (line in Coconut source)
    assert extendedCornerSequence(p) == [  #371 (line in Coconut source)
        (0, 5), (1, 5), (1, 3), (3, 3), (3, 1), (4, 1), (4, 0)]  #372 (line in Coconut source)
    assert cornerBoxSequence(p) == [(1, 5), (1, 3), (3, 3), (3, 1), (4, 1)]  #374 (line in Coconut source)
    assert extendedCornerSequence(emptyPartition) == [(0, 0),]  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_corners)  #354 (line in Coconut source)


def test_ribbons() -> None:  #378 (line in Coconut source)
    def connected(boxes):  #379 (line in Coconut source)
        reached = reduce(  #380 (line in Coconut source)
            lambda seen, _: seen | {  #381 (line in Coconut source)
                (i + a, j + b)  #382 (line in Coconut source)
                for i, j in seen  #383 (line in Coconut source)
                for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0))  #384 (line in Coconut source)
            } & boxes,  #385 (line in Coconut source)
            boxes,  #386 (line in Coconut source)
            {min(boxes)})  #387 (line in Coconut source)
        return reached == boxes  #389 (line in Coconut source)


    def naive(skew):  #391 (line in Coconut source)
        boxes = {*skewPartitionElements(skew)}  #392 (line in Coconut source)
        return bool(boxes) and connected(boxes) and not any(  #393 (line in Coconut source)
            ({(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)} <= boxes for i, j in boxes))  #394 (line in Coconut source)


    assert all((isRibbon(s) == naive(s) for s in skews))  #397 (line in Coconut source)
    assert all(  #398 (line in Coconut source)
        (sorted((ribbon.rbShape for ribbon in innerRibbons(p))) == sorted(  #399 (line in Coconut source)
            filter(naive, allSkewPartitionsWithOuterShape(p)))  #400 (line in Coconut source)
        for p in allPartitions(7)))  #402 (line in Coconut source)
    assert all(  #404 (line in Coconut source)
        (sorted((ribbon.rbShape for ribbon in outerRibbonsOfLength(p, n))) == sorted(  #405 (line in Coconut source)
            filter(naive, skewPartitionsWithInnerShape(p, n)))  #406 (line in Coconut source)
        for p in allPartitions(5)  #408 (line in Coconut source)
        for n in range(6)))  #409 (line in Coconut source)
    assert toRibbon(mkSkewPartition((Partition((4, 3, 1)), Partition((2,))))) == Just(  #411 (line in Coconut source)
        Ribbon(SkewPartition(((2, 2), (0, 3), (0, 1))), 6, 2, 3))  #412 (line in Coconut source)
    assert toRibbon(mkSkewPartition((Partition((2, 2)), emptyPartition))) == nothing  #414 (line in Coconut source)
    assert set(listHooks(4)) == {  #415 (line in Coconut source)
        p for p in partitions(4) if isRibbon(mkSkewPartition((p, emptyPartition)))}  #416 (line in Coconut source)


# Permutations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ribbons)  #378 (line in Coconut source)


perms: _coconut.typing.Sequence[Permutation] = [p for n in range(6) for p in permutations(n)]  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)
g = mkStdGen(12345)  #424 (line in Coconut source)
big: _coconut.typing.Sequence[Permutation] = [randomPermutation(n, mkStdGen(n))[0] for n in range(1, 100, 7)]  #425 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #425 (line in Coconut source)
pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[Permutation, Permutation])] = [  #426 (line in Coconut source)
    (p, randomPermutation(permutationSize(p), mkStdGen(i))[0]) for i, p in enumerate(big)]  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)


def test_permutations() -> None:  #431 (line in Coconut source)
    assert [p.images for p in permutations(3)] == [  #432 (line in Coconut source)
        (1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]  #433 (line in Coconut source)
    assert len(perms) == sum((countPermutations(n) for n in range(6)))  #435 (line in Coconut source)
    p = toPermutation([2, 3, 1])  #436 (line in Coconut source)
    assert (  #437 (line in Coconut source)
        show(p) == "toPermutation [2,3,1]"  #438 (line in Coconut source)
        and show(Just(p)) == "Just (toPermutation [2,3,1])")  #439 (line in Coconut source)
    assert (p(1), lookupPermutation(p, 3), width(p), numberOfCycles(p)) == (2, 1, 3, 1)  #441 (line in Coconut source)
    assert raised(lambda: p(0)) and raised(lambda: toPermutation([1, 3]))  #442 (line in Coconut source)
    assert maybePermutation([1, 1]) == nothing and maybePermutation([1,]) == Just(  #443 (line in Coconut source)
        Permutation((1,)))  #444 (line in Coconut source)
    assert not isPermutation([0, 1]) and isPermutation(fromPermutation(p))  #446 (line in Coconut source)
    assert isIdentityPermutation(identityPermutation(4)) and isReversePermutation(  #447 (line in Coconut source)
        reversePermutation(4))  #448 (line in Coconut source)
    assert permuteList(cycleLeft(5), "abcde") == "bcdea"  #450 (line in Coconut source)
    assert permuteList(cycleRight(5), "abcde") == "eabcd"  #451 (line in Coconut source)
    assert cycleLeft(0) == identityPermutation(0) == cycleRight(0)  #452 (line in Coconut source)
    assert transposition(4, (2, 4)) == Permutation((1, 4, 3, 2))  #453 (line in Coconut source)
    assert (  #454 (line in Coconut source)
        transpositions(3, [(1, 2), (2, 3)])  #455 (line in Coconut source)
        == transposition(3, (1, 2)) * transposition(3, (2, 3)))  #456 (line in Coconut source)
    assert raised(lambda: transposition(3, (0, 1)))  #458 (line in Coconut source)
    assert raised(lambda: p * identityPermutation(2)) and raised(  #459 (line in Coconut source)
        lambda: productOfPermutations([]))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutations)  #431 (line in Coconut source)


def test_laws_of_permutations() -> None:  #464 (line in Coconut source)
    assert all(  #465 (line in Coconut source)
        (permuteList(q, permuteList(p, xs)) == permuteList(p * q, xs)  #466 (line in Coconut source)
        and permuteListLeft(q, permuteListLeft(p, xs)) == permuteListLeft(q * p, xs)  #467 (line in Coconut source)
        and permuteListLeft(p, permuteListRight(p, xs)) == xs  #468 (line in Coconut source)
        and (p * q)(1) == p(q(1))  #469 (line in Coconut source)
        and inversePermutation(q) * inversePermutation(p) == inversePermutation(p * q)  #470 (line in Coconut source)
        and signValueOfPermutation(p) * signValueOfPermutation(  #471 (line in Coconut source)
            q  #472 (line in Coconut source)
        ) == signValueOfPermutation(p * q)  #473 (line in Coconut source)
        and productOfPermutations([p, q, p]) == p * q * p  #474 (line in Coconut source)
        for p, q in pairs  #475 (line in Coconut source)
        for xs in (list(range(100, 100 + permutationSize(p))),)))  #476 (line in Coconut source)
    assert all(  #478 (line in Coconut source)
        (permuteList(concatPermutations(p, q), xs + ys) == permuteList(  #479 (line in Coconut source)
            p, xs  #480 (line in Coconut source)
        ) + permuteList(q, ys)  #481 (line in Coconut source)
        for p, q in windowsof(2, big)  #482 (line in Coconut source)
        for xs, ys in (  #483 (line in Coconut source)
            (list(range(permutationSize(p))), list(range(permutationSize(q)))),)))  #484 (line in Coconut source)
    assert raised(lambda: permuteList(cycleLeft(3), "ab"))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_laws_of_permutations)  #464 (line in Coconut source)


def test_cycles() -> None:  #490 (line in Coconut source)
    images = [  #491 (line in Coconut source)
        12, 15, 5, 6, 2, 7, 17, 9, 20, 3, 11, 18, 22, 21, 8, 10, 4, 19, 14, 16, 23, 1, 13]  #492 (line in Coconut source)
    cycles = DisjointCycles((  #494 (line in Coconut source)
            (1, 12, 18, 19, 14, 21, 23, 13, 22),  #496 (line in Coconut source)
            (2, 15, 8, 9, 20, 16, 10, 3, 5),  #497 (line in Coconut source)
            (4, 6, 7, 17)))  #498 (line in Coconut source)
    assert permutationToDisjointCycles(toPermutation(images)) == cycles  #501 (line in Coconut source)
    assert disjointCyclesToPermutation(23, cycles).images == tuple(images)  #502 (line in Coconut source)
    assert numberOfCycles(cycles) == 3 == len(fromDisjointCycles(cycles))  #503 (line in Coconut source)
    assert all(  #504 (line in Coconut source)
        (disjointCyclesToPermutation(  #505 (line in Coconut source)
            permutationSize(p), permutationToDisjointCycles(p)  #506 (line in Coconut source)
        ) == p  #507 (line in Coconut source)
        for p in (*perms, *big)))  #508 (line in Coconut source)
    assert [p.images for p in permutations(3) if isCyclicPermutation(p)] == [  #510 (line in Coconut source)
        (2, 3, 1),  #511 (line in Coconut source)
        (3, 1, 2)]  #512 (line in Coconut source)
    assert all((isCyclicPermutation(randomCyclicPermutation(n, g)[0]) for n in range(40)))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cycles)  #490 (line in Coconut source)


def test_inversions_and_sorting() -> None:  #517 (line in Coconut source)
    assert all(  #518 (line in Coconut source)
        (len(inversions(p)) == numberOfInversions(p) == len(bubbleSort(p))  #519 (line in Coconut source)
        == numberOfInversions(inversePermutation(p))  #520 (line in Coconut source)
        and signOfPermutation(p) == paritySign(numberOfInversions(p))  #521 (line in Coconut source)
        and isEvenPermutation(p) == (not isOddPermutation(p))  #522 (line in Coconut source)
        and adjacentTranspositions(permutationSize(p), bubbleSort(p)) == p  #523 (line in Coconut source)
        and transpositions(permutationSize(p), bubbleSort2(p)) == p  #524 (line in Coconut source)
        for p in (*perms, *big)))  #525 (line in Coconut source)
    xs = [3, 1, 4, 1, 5, 9, 2, 6]  #527 (line in Coconut source)
    assert permuteList(sortingPermutationAsc(xs), xs) == sorted(xs)  #528 (line in Coconut source)
    assert permuteList(sortingPermutationDesc(xs), xs) == sorted(xs, reverse=True)  #529 (line in Coconut source)
    assert sortingPermutationDesc([1, 1, 1]) == identityPermutation(3)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inversions_and_sorting)  #517 (line in Coconut source)


def test_multiset_permutations() -> None:  #533 (line in Coconut source)
    assert permuteMultiset("aba") == [("a", "a", "b"), ("a", "b", "a"), ("b", "a", "a")]  #534 (line in Coconut source)
    assert [len(permuteMultiset(xs)) for xs in ("", "aabbc", "aaaa")] == [  #535 (line in Coconut source)
        countPermuteMultiset(xs) for xs in ("", "aabbc", "aaaa")  #536 (line in Coconut source)
        ] == [1, 30, 1]  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiset_permutations)  #533 (line in Coconut source)


def test_random_permutations() -> None:  #540 (line in Coconut source)
    found = [randomPermutation(3, mkStdGen(i))[0] for i in range(3000)]  #541 (line in Coconut source)
    assert (  #542 (line in Coconut source)
        min(collectby(ident, found, reduce_func=(_coconut.operator.add), value_func=const(1)).values()) > 420)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_permutations)  #540 (line in Coconut source)


def test_pictures_of_permutations() -> None:  #547 (line in Coconut source)
    p = toPermutation([2, 4, 1, 3, 10, 5, 6, 7, 8, 9])  #548 (line in Coconut source)
    assert drawn(p) == "( 1 2 3 4  5 6 7 8 9 10 )\n( 2 4 1 3 10 5 6 7 8  9 )"  #549 (line in Coconut source)
    assert (  #550 (line in Coconut source)
        drawn(inverseTwoLineNotation(toPermutation([2, 3, 1]))) == "( 3 1 2 )\n( 1 2 3 )")  #551 (line in Coconut source)
    assert drawn(permutationToDisjointCycles(toPermutation([2, 1, 3, 5, 4]))) == (  #553 (line in Coconut source)
        "( 1 2 ) ( 4 5 )\n( 2 1 ) ( 5 4 )")  #554 (line in Coconut source)


# Trees and paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pictures_of_permutations)  #547 (line in Coconut source)


def test_nested_parentheses() -> None:  #561 (line in Coconut source)
    assert list(map(parenthesesToString, nestedParentheses(3))) == [  #562 (line in Coconut source)
        "()()()", "()(())", "(())()", "(()())", "((()))"]  #563 (line in Coconut source)
    assert all(  #565 (line in Coconut source)
        ([nthNestedParentheses(n, i) for i in range(1, countNestedParentheses(n) + 1)]  #566 (line in Coconut source)
        == nestedParentheses(n)  #567 (line in Coconut source)
        and len(nestedParentheses(n)) == countNestedParentheses(n)  #568 (line in Coconut source)
        for n in range(8)))  #569 (line in Coconut source)
    assert raised(lambda: nthNestedParentheses(3, 6)) and raised(  #571 (line in Coconut source)
        lambda: nthNestedParentheses(3, 0))  #572 (line in Coconut source)
    assert raised(lambda: stringToParentheses("a")) and raised(  #574 (line in Coconut source)
        lambda: nestedParenthesesToForestUnsafe(stringToParentheses(")(")))  #575 (line in Coconut source)
    assert nestedParenthesesToForest(stringToParentheses("(")) == nothing  #577 (line in Coconut source)
    parens = stringToParentheses("(()())()")  #578 (line in Coconut source)
    forest = [Node((), [Node((), []), Node((), [])]), Node((), [])]  #579 (line in Coconut source)
    assert nestedParenthesesToForestUnsafe(parens) == forest  #580 (line in Coconut source)
    assert forestToNestedParentheses(forest) == parens  #581 (line in Coconut source)
    assert all(  #582 (line in Coconut source)
        (binaryTreeToNestedParentheses(nestedParenthesesToBinaryTreeUnsafe(p)) == p  #583 (line in Coconut source)
        and forestToNestedParentheses(  #584 (line in Coconut source)
            binaryTreeToForest(nestedParenthesesToBinaryTreeUnsafe(p))  #585 (line in Coconut source)
        ) == p  #586 (line in Coconut source)
        for p in nestedParentheses(6)))  #587 (line in Coconut source)
    assert nestedParenthesesToBinaryTree(parens) == Just(forestToBinaryTree(forest))  #589 (line in Coconut source)
    random_, _ = randomNestedParentheses(50, g)  #590 (line in Coconut source)
    assert isDyckPath(nestedParensToDyckPath(random_)) and len(random_) == 100  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested_parentheses)  #561 (line in Coconut source)


def test_binary_trees() -> None:  #594 (line in Coconut source)
    assert [len(set(binaryTrees(n))) for n in range(8)] == [  #595 (line in Coconut source)
        countBinaryTrees(n) for n in range(8)]  #596 (line in Coconut source)
    tree: BinTree[str] = Branch(Branch(Leaf("a"), Leaf("b")), Leaf("c"))  #598 (line in Coconut source)
    assert numberOfNodes(tree) == 2 and numberOfLeaves(tree) == 3  #599 (line in Coconut source)
    assert list(toList(enumerateLeaves(tree))) == [("a", 0), ("b", 1), ("c", 2)]  #600 (line in Coconut source)
    assert enumerateLeaves1_(tree)[0] == 3  #601 (line in Coconut source)
    assert enumerateLeaves_(tree) == Branch(Branch(Leaf(0), Leaf(1)), Leaf(2))  #602 (line in Coconut source)

    @_coconut_tco  #604 (line in Coconut source)
    def doubled(x: str) -> BinTree[str]:  #604 (line in Coconut source)
        if x == "a":  #605 (line in Coconut source)
            return _coconut_tail_call_of(Branch)(Leaf(x), Leaf(x))  #605 (line in Coconut source)
        return _coconut_tail_call_of(Leaf)(x)  #605 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubled, None, lambda: {"str": lambda: str, "BinTree": lambda: BinTree})  #604 (line in Coconut source)


    assert graft(tree.__fmap__(doubled)) == tree.__bind__(doubled) == Branch(  #608 (line in Coconut source)
        Branch(Branch(Leaf("a"), Leaf("a")), Leaf("b")), Leaf("c"))  #609 (line in Coconut source)
    assert toRoseTree(tree).subForest[1] == Node(Just("c"), [])  #611 (line in Coconut source)
    labelled: BinTree_[str, int] = Branch_(Leaf_("a"), 7, Leaf_("b"))  #612 (line in Coconut source)
    assert toRoseTree_(labelled).rootLabel == Left(7)  #613 (line in Coconut source)
    assert toRoseTree_(labelled).subForest == [  #614 (line in Coconut source)
        Node(Right("a"), []),  #615 (line in Coconut source)
        Node(Right("b"), [])]  #616 (line in Coconut source)
    assert forgetNodeDecorations(labelled) == Branch(Leaf("a"), Leaf("b"))  #618 (line in Coconut source)
    assert numberOfNodes(labelled) == 1 and numberOfLeaves(labelled) == 2  #619 (line in Coconut source)
    assert numberOfNodes(randomBinaryTree(30, g)[0]) == 30  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_trees)  #594 (line in Coconut source)


def test_pictures_of_binary_trees() -> None:  #623 (line in Coconut source)
    # (every line continues a branch, and the bottom of each is where its children start)
    assert drawn(Branch(leaf, leaf)) == "/\\"  #625 (line in Coconut source)
    assert (list)((map)(((lambda _coconut_obj: _coconut_obj.rstrip()) if TYPE_CHECKING else _coconut.operator.methodcaller("rstrip")), drawn(Branch(Branch(leaf, leaf), leaf)).split("\n"))) == [  #626 (line in Coconut source)
        " /\\", "/\\"]  #627 (line in Coconut source)
    assert all(  #629 (line in Coconut source)
        (drawn(tree).count("/") == drawn(tree).count("\\") >= 5 for tree in binaryTrees(5)))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pictures_of_binary_trees)  #623 (line in Coconut source)


def test_nary_trees() -> None:  #634 (line in Coconut source)
    assert [len(regularNaryTrees(3, n)) for n in range(6)] == [  #635 (line in Coconut source)
        countTernaryTrees(n) for n in range(6)]  #636 (line in Coconut source)
    assert len(ternaryTrees(4)) == countRegularNaryTrees(3, 4) == 55  #638 (line in Coconut source)
    assert [len(semiRegularTrees([1, 2], n)) for n in range(6)] == [1, 2, 6, 22, 90, 394]  #639 (line in Coconut source)
    assert all(  #640 (line in Coconut source)
        (countTreeNodes(tree) == 3 and set((toList)(labelNChildrenTree_(tree))) <= {  #641 (line in Coconut source)
            0,  #642 (line in Coconut source)
            2,  #643 (line in Coconut source)
            3,}  #644 (line in Coconut source)
        for tree in semiRegularTrees([2, 3], 3)))  #646 (line in Coconut source)
    assert raised(lambda: semiRegularTrees([0,], 2))  #648 (line in Coconut source)
    # (those with n leaves at height 2 are the partitions of n, by how the leaves are together)
    assert [len(derivTrees([2,] * n)) for n in range(1, 8)] == [  #650 (line in Coconut source)
        countPartitions(n) for n in range(1, 8)]  #651 (line in Coconut source)
    assert derivTrees([1, 2]) == [Node((), [Node((), []), Node((), [Node((), []),])]),]  #653 (line in Coconut source)
    assert derivTrees([0, 1]) == [] == derivTrees([])  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nary_trees)  #634 (line in Coconut source)


def test_parts_of_trees() -> None:  #657 (line in Coconut source)
    tree = Node(  #658 (line in Coconut source)
        1, [Node(2, [Node(3, []), Node(4, [])]), Node(5, []), Node(6, [Node(7, []),])])  #659 (line in Coconut source)
    assert numberOfNodes(tree) == 3 and numberOfLeaves(tree) == 4  #661 (line in Coconut source)
    assert classifyTreeNode(tree) == Right(1) and classifyTreeNode(Node(1, [])) == Left(  #662 (line in Coconut source)
        1)  #663 (line in Coconut source)
    assert isTreeLeaf(tree) == nothing and isTreeNode(tree) == Just(1)  #665 (line in Coconut source)
    assert isTreeLeaf(Node(1, [])) == Just(1) and isTreeNode(Node(1, [])) == nothing  #666 (line in Coconut source)
    assert treeNodeNumberOfChildren(tree) == 3 and countTreeLabelsWith((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), tree) == 5  #667 (line in Coconut source)
    assert (leftSpine(tree), rightSpine(tree)) == (([1, 2], 3), ([1, 6], 7))  #668 (line in Coconut source)
    assert (leftSpine_(tree), rightSpine_(tree)) == ([1, 2], [1, 6])  #669 (line in Coconut source)
    assert (leftSpineLength(tree), rightSpineLength(Node(1, []))) == (2, 0)  #670 (line in Coconut source)
    assert toList(labelDepthTree_(tree)) == [0, 1, 2, 2, 1, 1, 2]  #671 (line in Coconut source)
    assert toList(labelNChildrenTree_(tree)) == [3, 2, 0, 0, 0, 1, 0]  #672 (line in Coconut source)
    assert toList(addUniqueLabelsTree_(tree)) == [1, 2, 3, 4, 5, 6, 7]  #673 (line in Coconut source)
    two = [tree, tree]  #674 (line in Coconut source)
    assert addUniqueLabelsForest(two)[1].rootLabel == (1, 8)  #675 (line in Coconut source)
    assert addUniqueLabelsForest_(two)[1].rootLabel == 8  #676 (line in Coconut source)
    assert labelDepthForest(two)[1] == labelDepthTree(tree)  #677 (line in Coconut source)
    assert labelDepthForest_(two)[1] == labelDepthTree_(tree)  #678 (line in Coconut source)
    assert labelNChildrenForest(two)[1] == labelNChildrenTree(tree)  #679 (line in Coconut source)
    assert labelNChildrenForest_(two)[1] == labelNChildrenTree_(tree)  #680 (line in Coconut source)
    assert addUniqueLabelsTree(tree) == addUniqueLabelsForest([tree,])[0]  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_trees)  #657 (line in Coconut source)


def test_pictures_of_trees() -> None:  #684 (line in Coconut source)
    tree = Node(1, [Node(22, [Node(3, []),]), Node(4, []), Node(5, [])])  #685 (line in Coconut source)
    assert (list)((map)(((lambda _coconut_obj: _coconut_obj.rstrip()) if TYPE_CHECKING else _coconut.operator.methodcaller("rstrip")), drawn(tree).split("\n"))) == [  #686 (line in Coconut source)
        "@-@--*", "|", "+--*", "|", "\\--*"]  #687 (line in Coconut source)
    assert (list)((map)(((lambda _coconut_obj: _coconut_obj.rstrip()) if TYPE_CHECKING else _coconut.operator.methodcaller("rstrip")), drawn(asciiTreeVertical(tree)).split("\n"))) == [  #689 (line in Coconut source)
        "-(1)--(22)--- 3", " |", " +----- 4", " |", " \\----- 5"]  #690 (line in Coconut source)
    assert drawn(asciiTreeVerticalLeavesOnly(tree)).split("\n")[0] == "@-@-- 3"  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pictures_of_trees)  #684 (line in Coconut source)


paths: _coconut.typing.Sequence[LatticePath] = dyckPaths(6)  #695 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #695 (line in Coconut source)


def test_dyck_paths() -> None:  #698 (line in Coconut source)
    assert sorted(paths) == paths[::-1] and len(paths) == countDyckPaths(6)  #699 (line in Coconut source)
    assert all((isDyckPath(p) and dyckPaths(6)[0].count(UpStep()) == 6 for p in paths))  #700 (line in Coconut source)
    assert all((nestedParensToDyckPath(dyckPathToNestedParens(p)) == p for p in paths))  #701 (line in Coconut source)
    assert all(  #702 (line in Coconut source)
        (sorted(boundedDyckPaths(h, 6)) == sorted((p for p in paths if pathHeight(p) <= h))  #703 (line in Coconut source)
        and sorted(touchingDyckPaths(h, 6)) == sorted(  #704 (line in Coconut source)
            (p for p in paths if pathNumberOfZeroTouches(p) == h))  #705 (line in Coconut source)
        and countTouchingDyckPaths(h, 6) == len(touchingDyckPaths(h, 6))  #707 (line in Coconut source)
        and sorted(peakingDyckPaths(h, 6)) == sorted(  #708 (line in Coconut source)
            (p for p in paths if pathNumberOfPeaks(p) == h))  #709 (line in Coconut source)
        and countPeakingDyckPaths(h, 6) == len(peakingDyckPaths(h, 6))  #711 (line in Coconut source)
        for h in range(8)))  #712 (line in Coconut source)
    assert (  #714 (line in Coconut source)
        [f(0, 0) for f in (boundedDyckPaths, touchingDyckPaths, peakingDyckPaths)]  #715 (line in Coconut source)
        == [[(),],] * 3)  #716 (line in Coconut source)
    assert isDyckPath(randomDyckPath(40, g)[0])  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dyck_paths)  #698 (line in Coconut source)


def test_lattice_paths() -> None:  #721 (line in Coconut source)
    def naive(x, y):  #722 (line in Coconut source)
        return [p for p in cartesian_product((UpStep(), DownStep()), repeat=x)  #723 (line in Coconut source)
            if isValidPath(p) and pathEndpoint(p) == (x, y)]  #724 (line in Coconut source)


    assert all(  #727 (line in Coconut source)
        (sorted(latticePaths((x, y))) == sorted(naive(x, y))  #728 (line in Coconut source)
        and countLatticePaths((x, y)) == len(naive(x, y))  #729 (line in Coconut source)
        for x in range(9)  #730 (line in Coconut source)
        for y in range(-1, 10)))  #731 (line in Coconut source)
    path = (UpStep(), UpStep(), DownStep(), UpStep(), DownStep(), DownStep())  #733 (line in Coconut source)
    assert drawn(asciiPath(path)) == " /\\/\\ \n/    \\"  #734 (line in Coconut source)
    assert pathCoordinates(path) == [(1, 1), (2, 2), (3, 1), (4, 2), (5, 1), (6, 0)]  #735 (line in Coconut source)
    assert pathNumberOfUpDownSteps(path) == (3, 3) and pathNumberOfTouches_(2, path) == 2  #736 (line in Coconut source)
    assert not isValidPath((DownStep(), UpStep())) and not isDyckPath((UpStep(),))  #737 (line in Coconut source)


# Tableaux:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lattice_paths)  #721 (line in Coconut source)


def test_tableaux() -> None:  #743 (line in Coconut source)
    p = Partition((5, 4, 1))  #744 (line in Coconut source)
    assert hookLengths(p) == [[7, 5, 4, 3, 1], [5, 3, 2, 1], [1,]] and hooks(p)[0][0] == (  #745 (line in Coconut source)
        5,  #746 (line in Coconut source)
        3)  #747 (line in Coconut source)
    assert standardYoungTableaux(Partition((2, 1))) == [[[1, 3], [2,]], [[1, 2], [3,]]]  #749 (line in Coconut source)
    assert all(  #750 (line in Coconut source)
        (len(found) == countStandardYoungTableaux(q) and all(  #751 (line in Coconut source)
            map(isStandardTableau, found))  #752 (line in Coconut source)
        and len(set(map(str, found))) == len(found)  #754 (line in Coconut source)
        for q in small  #755 (line in Coconut source)
        for found in (standardYoungTableaux(q),)))  #756 (line in Coconut source)
    assert all(  #758 (line in Coconut source)
        (len(found) == countSemiStandardYoungTableaux(n, q)  #759 (line in Coconut source)
        and all(map(isSemiStandardTableau, found))  #760 (line in Coconut source)
        for q in allPartitions(5)  #761 (line in Coconut source)
        for n in range(4)  #762 (line in Coconut source)
        for found in (semiStandardYoungTableaux(n, q),)))  #763 (line in Coconut source)
    # (as many pairs of standard tableaux of the same shape as permutations)
    assert (  #766 (line in Coconut source)
        sum((countStandardYoungTableaux(q)**2 for q in partitions(9)))  #767 (line in Coconut source)
        == math.factorial(9))  #768 (line in Coconut source)
    t = [[1, 1, 2], [3, 4], [10,]]  #770 (line in Coconut source)
    assert tableauShape(t) == Partition((3, 2, 1)) and tableauWeight(t) == 6  #771 (line in Coconut source)
    assert dualTableau(t) == [[1, 3, 10], [1, 4], [2,]] and tableauContent(t) == [  #772 (line in Coconut source)
        1,  #773 (line in Coconut source)
        1,  #774 (line in Coconut source)
        2,  #775 (line in Coconut source)
        3,  #776 (line in Coconut source)
        4,  #777 (line in Coconut source)
        10]  #778 (line in Coconut source)
    assert rowWord(t) == [10, 3, 4, 1, 1, 2] and columnWord(t) == [2, 1, 4, 1, 3, 10]  #780 (line in Coconut source)
    assert rowWordToTableau(rowWord(t)) == t and columnWordToTableau(columnWord(t)) == t  #781 (line in Coconut source)
    assert drawn(asciiTableau(t)) == " 1 1 2\n 3 4  \n10    "  #782 (line in Coconut source)
    assert isLatticeWord([1, 1, 2, 1, 3, 2]) and not isLatticeWord([1, 2, 2])  #783 (line in Coconut source)
    assert not isLatticeWord([2,]) and not isStandardTableau([[2, 1],])  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tableaux)  #743 (line in Coconut source)


def test_skew_tableaux() -> None:  #787 (line in Coconut source)
    rng = pyrandom.Random(5)  #788 (line in Coconut source)
    ts = [  #789 (line in Coconut source)
        fillSkewPartitionWithRowWord(  #790 (line in Coconut source)
            s, [rng.randrange(1, 1000) for _ in range(weight(s))])  #791 (line in Coconut source)
        for s in skews]  #793 (line in Coconut source)
    assert all(  #795 (line in Coconut source)
        (dual(dual(t)) == t  #796 (line in Coconut source)
        and shape(t) == s  #797 (line in Coconut source)
        and weight(t) == weight(s)  #798 (line in Coconut source)
        and shape(dual(t)) == dual(s)  #799 (line in Coconut source)
        and fillSkewPartitionWithRowWord(s, skewTableauRowWord(t)) == t  #800 (line in Coconut source)
        and fillSkewPartitionWithColumnWord(s, skewTableauColumnWord(t)) == t  #801 (line in Coconut source)
        for s, t in zip(skews, ts)))  #802 (line in Coconut source)
    assert raised(lambda: fillSkewPartitionWithRowWord(skews[-1], []))  #804 (line in Coconut source)
    straight = mkSkewPartition((Partition((2, 1)), emptyPartition))  #805 (line in Coconut source)
    assert [  #806 (line in Coconut source)
        [list(row) for _, row in t.rows] for t in semiStandardSkewTableaux(3, straight)  #807 (line in Coconut source)
        ] == semiStandardYoungTableaux(3, Partition((2, 1)))  #808 (line in Coconut source)
    skew = mkSkewPartition((Partition((3, 2)), Partition((1,))))  #809 (line in Coconut source)
    found = semiStandardSkewTableaux(4, skew)  #810 (line in Coconut source)
    assert all(map(isSemiStandardSkewTableau, found)) and len(set(found)) == len(found)  #811 (line in Coconut source)
    assert len(found) == sum(  #812 (line in Coconut source)
        (isSemiStandardSkewTableau(fillSkewPartitionWithRowWord(skew, xs))  #813 (line in Coconut source)
        for xs in cartesian_product(range(1, 5), repeat=4)))  #814 (line in Coconut source)
    # (as many as there are fillings of a 2x2 square's halves that are off by one)
    assert sum(map(isStandardSkewTableau, found)) == 5  #817 (line in Coconut source)
    t = SkewTableau(((1, (1, 1)), (0, (10, 2))))  #818 (line in Coconut source)
    assert drawn(t) == " . 1 1\n10 2  "  #819 (line in Coconut source)
    assert drawn(asciiSkewTableau_("x", FrenchNotation(), t)) == "10 2  \n x 1 1"  #820 (line in Coconut source)
    assert skewTableauRowContent(SkewTableau(((1, (1, 1)), (0, (1, 2))))) == Just(  #821 (line in Coconut source)
        Partition((3, 1)))  #822 (line in Coconut source)
    assert skewTableauRowContent(t) == nothing  #824 (line in Coconut source)
    assert t.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).rows[1] == (0, (11, 3))  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_skew_tableaux)  #787 (line in Coconut source)


def test_kostka_numbers() -> None:  #828 (line in Coconut source)
    @_coconut_tco  #829 (line in Coconut source)
    def naive(p, q):  #829 (line in Coconut source)
        return _coconut_tail_call_of(sum)(  #829 (line in Coconut source)
            (sorted(tableauContent(t)) == [  #830 (line in Coconut source)
                i for i, n in enumerate(q.parts, start=1) for _ in range(n)]  #831 (line in Coconut source)
            for t in semiStandardYoungTableaux(len(q.parts), p)))  #833 (line in Coconut source)


    table = {  #836 (line in Coconut source)
        (p, q): naive(p, q)  #837 (line in Coconut source)
        for n in range(6)  #838 (line in Coconut source)
        for p in partitions(n)  #839 (line in Coconut source)
        for q in partitions(n)}  #840 (line in Coconut source)
    assert all((kostkaNumber(p, q) == n for (p, q), n in table.items()))  #842 (line in Coconut source)
    assert all(  #843 (line in Coconut source)
        (len(kostkaGelfandTsetlinPatterns(p, q)) == n for (p, q), n in table.items()))  #844 (line in Coconut source)
    assert all(  #846 (line in Coconut source)
        (kostkaNumbersWithGivenLambda(p) == {  #847 (line in Coconut source)
            q: table[p, q] for q in partitions(n) if table[p, q]  #848 (line in Coconut source)
        } and kostkaNumbersWithGivenMu(p) == {  #849 (line in Coconut source)
            q: table[q, p] for q in partitions(n) if table[q, p]}  #850 (line in Coconut source)
        for n in range(6)  #852 (line in Coconut source)
        for p in partitions(n)))  #853 (line in Coconut source)
    assert kostkaNumber(Partition((1,)), Partition((2,))) == 0  #855 (line in Coconut source)
    assert kostkaNumber(Partition((6, 4, 2)), Partition((1,) * 12)) == countStandardYoungTableaux(  #856 (line in Coconut source)
        Partition((6, 4, 2)))  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kostka_numbers)  #828 (line in Coconut source)


def test_gelfand_tsetlin_patterns() -> None:  #861 (line in Coconut source)
    p = Partition((3, 2))  #862 (line in Coconut source)
    found = kostkaGelfandTsetlinPatterns(p, Partition((2, 1, 1, 1)))  #863 (line in Coconut source)
    assert [[3,], [3, 2], [3, 1, 0], [2, 0, 0, 0]] in found  #864 (line in Coconut source)
    assert all(  #865 (line in Coconut source)
        ([row[-1] for row in gt] == [3, 2, 0, 0]  #866 (line in Coconut source)
        and [sum((gt[i + k][i] for i in range(4 - k))) for k in range(4)] == [5, 4, 3, 2]  #867 (line in Coconut source)
        and all(  #868 (line in Coconut source)
            (x >= y  #869 (line in Coconut source)
            for row in (*gt, *dualTableau(gt[::-1]))  #870 (line in Coconut source)
            for x, y in windowsof(2, row[:1])))  #871 (line in Coconut source)
        for gt in found))  #873 (line in Coconut source)
    assert found == sorted(found, key=_coconut.operator.itemgetter((_coconut.slice(None, None, -1))))  #875 (line in Coconut source)
    assert len(kostkaGelfandTsetlinPatterns_(p, [1, 2, 0, 1, 1])) == len(found)  #876 (line in Coconut source)
    assert drawn(asciiGT(found[0])).startswith("3")  #877 (line in Coconut source)
    assert kostkaGelfandTsetlinPatterns(p, Partition((3, 1))) == []  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gelfand_tsetlin_patterns)  #861 (line in Coconut source)


def test_iterated_pieri_rules() -> None:  #881 (line in Coconut source)
    one = Partition((1,))  #882 (line in Coconut source)
    assert iteratedPieriRule([1,] * 6) == {  #883 (line in Coconut source)
        p: countStandardYoungTableaux(p) for p in partitions(6)  #884 (line in Coconut source)
        } == iteratedDualPieriRule([1,] * 6)  #885 (line in Coconut source)
    assert iteratedPieriRule_(one, [2,]) == dict.fromkeys(pieriRule(one, 2), 1)  #886 (line in Coconut source)
    assert iteratedDualPieriRule_(one, [2,]) == dict.fromkeys(dualPieriRule(one, 2), 1)  #887 (line in Coconut source)
    assert iteratedPieriRule2_((one, 5), [1,]) == {  #888 (line in Coconut source)
        Partition((2,)): 5,  #889 (line in Coconut source)
        Partition((1, 1)): 5}  #890 (line in Coconut source)
    assert iteratedDualPieriRule2_((one, 5), []) == {one: 5}  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_iterated_pieri_rules)  #881 (line in Coconut source)


def test_littlewood_richardson() -> None:  #895 (line in Coconut source)
    @_coconut_tco  #896 (line in Coconut source)
    def naive(skew):  #896 (line in Coconut source)
        return _coconut_tail_call_of(collectby)(  #896 (line in Coconut source)
            ident, [  #897 (line in Coconut source)
                found  #899 (line in Coconut source)
                for t in semiStandardSkewTableaux(weight(skew), skew)  #900 (line in Coconut source)
                for found in (toList)(skewTableauRowContent(t))],  #901 (line in Coconut source)
            value_func=const(1),  #903 (line in Coconut source)
            reduce_func=(_coconut.operator.add))  #904 (line in Coconut source)


    chosen = [skew for skew in skews if weight(skew) <= 4]  #907 (line in Coconut source)
    assert all((lrRule(skew) == naive(skew) for skew in chosen))  #908 (line in Coconut source)
    factors = [(p, q) for p in allPartitions(4) for q in allPartitions(4)]  #909 (line in Coconut source)
    assert all(  #910 (line in Coconut source)
        (product == lrMult(q, p) and all(  #911 (line in Coconut source)
            (lrCoeff(r, (p, q)) == product.get(r, 0)  #912 (line in Coconut source)
            for r in partitions(weight(p) + weight(q))))  #913 (line in Coconut source)
        for p, q in factors  #915 (line in Coconut source)
        for product in (lrMult(p, q),)))  #916 (line in Coconut source)
    p, q = Partition((4, 3, 2, 1)), Partition((3, 2, 1))  #918 (line in Coconut source)
    assert sum(  #919 (line in Coconut source)
        (n * countStandardYoungTableaux(r) for r, n in lrMult(p, q).items())  #920 (line in Coconut source)
        ) == math.comb(16, 6) * countStandardYoungTableaux(p) * countStandardYoungTableaux(q)  #921 (line in Coconut source)
    assert all(  #922 (line in Coconut source)
        (lrScalar(s, t) == sum((n * lrRule(t).get(r, 0) for r, n in lrRule(s).items()))  #923 (line in Coconut source)
        for s in chosen[::7]  #924 (line in Coconut source)
        for t in chosen[::5]))  #925 (line in Coconut source)
    assert lrCoeff_(mkSkewPartition((p, q)), Partition((2, 2))) == 2  #927 (line in Coconut source)
    assert lrCoeff(Partition((2,)), (Partition((1,)), Partition((1, 1)))) == 0  #928 (line in Coconut source)


# Choosing, and Venn diagrams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_littlewood_richardson)  #895 (line in Coconut source)


def test_sets_and_tuples() -> None:  #934 (line in Coconut source)
    assert choose_(2, 3) == [(1, 2), (1, 3), (2, 3)] and choose(0, "ab") == [(),]  #935 (line in Coconut source)
    assert choose1_(1, "abc")[1] == (("b",), ("a", "c"))  #936 (line in Coconut source)
    assert choose2_(1, [(1, "a"), (2, "b")]) == [((1,), ("b",)), ((2,), ("a",))]  #937 (line in Coconut source)
    assert chooseTagged(1, "ab") == [(Right("a"), Left("b")), (Left("a"), Right("b"))]  #938 (line in Coconut source)
    assert combine(2, "ab") == [("a", "a"), ("a", "b"), ("b", "b")] == compose(2, "ab")  #939 (line in Coconut source)
    assert tuplesFromList(2, "ab") == [("a", "a"), ("b", "a"), ("a", "b"), ("b", "b")]  #940 (line in Coconut source)
    assert listTensor([[1, 2], [3,]]) == [(1, 3), (2, 3)] and listTensor([]) == [(),]  #941 (line in Coconut source)
    assert len(kSublists(3, range(7))) == countKSublists(3, 7)  #942 (line in Coconut source)
    assert sorted(sublists("abc")) == sorted(  #943 (line in Coconut source)
        (found for k in range(4) for found in choose(k, "abc"))  #944 (line in Coconut source)
        ) and countSublists(3) == 8  #945 (line in Coconut source)
    picked = [randomChoice(2, 4, mkStdGen(i))[0] for i in range(1200)]  #946 (line in Coconut source)
    assert all((picked.count(pair) > 130 for pair in choose_(2, 4)))  #947 (line in Coconut source)
    assert raised(lambda: randomChoice(3, 2, g)) and raised(lambda: choose_(-1, 2))  #948 (line in Coconut source)
    assert tuples_([1, 2]) == [(i, j) for i in range(2) for j in range(3)]  #949 (line in Coconut source)
    assert tuples1_([1, 2]) == [(1, 1), (1, 2)]  #950 (line in Coconut source)
    assert (countTuples_([1, 2]), countTuples1_([1, 2])) == (6, 2)  #951 (line in Coconut source)
    assert len(tuples(3, 2)) == countTuples(3, 2) == 27  #952 (line in Coconut source)
    assert len(tuples1(3, 2)) == countTuples1(3, 2) == 8 and len(binaryTuples(3)) == 8  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sets_and_tuples)  #934 (line in Coconut source)


def test_compositions() -> None:  #956 (line in Coconut source)
    assert compositions(2, 2) == [(0, 2), (1, 1), (2, 0)] and compositions1(2, 3) == [  #957 (line in Coconut source)
        (1, 2),  #958 (line in Coconut source)
        (2, 1)]  #959 (line in Coconut source)
    assert all(  #961 (line in Coconut source)
        (len(compositions(k, n)) == countCompositions(k, n)  #962 (line in Coconut source)
        and len(compositions1(k, n)) == countCompositions1(k, n)  #963 (line in Coconut source)
        for k in range(5)  #964 (line in Coconut source)
        for n in range(6)))  #965 (line in Coconut source)
    assert (  #967 (line in Coconut source)
        compositions_([1, 3], 3) == [(0, 3), (1, 2)]  #968 (line in Coconut source)
        and countCompositions_([1, 3], 3) == 2)  #969 (line in Coconut source)
    assert sum(map(len, allCompositions1(5))) == 16  #971 (line in Coconut source)
    assert [len(found) for found in allCompositions_([1, 2])] == [1, 2, 2, 1]  #972 (line in Coconut source)
    found = [randomComposition(3, 2, mkStdGen(i))[0] for i in range(1200)]  #973 (line in Coconut source)
    assert all((found.count(xs) > 140 for xs in compositions(3, 2)))  #974 (line in Coconut source)
    xs, _ = randomComposition1(4, 9, g)  #975 (line in Coconut source)
    assert sum(xs) == 9 and min(xs) >= 1 and raised(lambda: randomComposition1(3, 2, g))  #976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compositions)  #956 (line in Coconut source)


def test_venn_diagrams(capsys: T.Any) -> None:  #979 (line in Coconut source)
    found = enumerateVennDiagrams([2, 1])  #980 (line in Coconut source)
    assert len(found) == 2 and all(  #981 (line in Coconut source)
        (vennDiagramSetCardinalities(venn) == [2, 1] for venn in found))  #982 (line in Coconut source)
    assert list(map(isTrivialVennDiagram, found)) == [True, False]  #984 (line in Coconut source)
    unIO(printVennDiagram(found[1]))  #985 (line in Coconut source)
    assert capsys.readouterr().out == "{ B} -> 0\n{A } -> 1\n{AB} -> 1\n"  #986 (line in Coconut source)
    assert (  #987 (line in Coconut source)
        vennDiagramNumberOfZones(found[1]) == 4  #988 (line in Coconut source)
        and vennDiagramNumberOfNonemptyZones(found[1]) == 2)  #989 (line in Coconut source)
    many = enumerateVennDiagrams([3, 2, 2])  #991 (line in Coconut source)
    assert all((vennDiagramSetCardinalities(venn) == [3, 2, 2] for venn in many))  #992 (line in Coconut source)
    assert len({str(venn) for venn in many}) == len(many)  #993 (line in Coconut source)
    assert drawn(unsafeMakeVennDiagram([((True,), 1),]).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))) == "{A} -> 2"  #994 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_venn_diagrams)  #979 (line in Coconut source)
