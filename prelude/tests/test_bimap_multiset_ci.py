#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d2d3d6a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_bimap_multiset_ci.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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

if TYPE_CHECKING:  #1 (line in Coconut source)
    import typing as T  #1 (line in Coconut source)
else:  #1 (line in Coconut source)
    try:  #1 (line in Coconut source)
        T = _coconut.typing  #1 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #1 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #1 (line in Coconut source)
from itertools import product  #2 (line in Coconut source)

from prelude import Just  #4 (line in Coconut source)
from prelude import nothing  #4 (line in Coconut source)
from prelude import Left  #4 (line in Coconut source)
from prelude import Right  #4 (line in Coconut source)
from prelude import ErrorCall  #4 (line in Coconut source)
from prelude import show  #4 (line in Coconut source)
from prelude import read  #4 (line in Coconut source)
from prelude import unIO  #4 (line in Coconut source)
from prelude import mempty  #4 (line in Coconut source)
from prelude import foldr  #4 (line in Coconut source)
from prelude import sum  #4 (line in Coconut source)
from prelude import compare  #4 (line in Coconut source)
from prelude import mconcat  #4 (line in Coconut source)
from prelude import _coconut_op_U21  #4 (line in Coconut source)
from prelude import _coconut_op_U21_U3f  #4 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #4 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #20 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #20 (line in Coconut source)
from prelude.tests.helpers import raised  #21 (line in Coconut source)
import prelude.Data.Bimap as Bimap  #22 (line in Coconut source)
import prelude.Data.CaseInsensitive as CI  #23 (line in Coconut source)
import prelude.Data.IntMultiSet as IntMultiSet  #24 (line in Coconut source)
import prelude.Data.MultiSet as MultiSet  #25 (line in Coconut source)
from prelude.Data.Bimap import _coconut_op_U21_U3e  #26 (line in Coconut source)
from prelude.Data.Bimap import _coconut_op_U21_U3f_U3e  #26 (line in Coconut source)
from prelude.Data.CaseInsensitive.Unsafe import unsafeMk  #27 (line in Coconut source)
from prelude.Data.String import fromString  #28 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    Pairs = _coconut.TypeAliasType("Pairs", 'T.List[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Pairs = _coconut_type_alias('Pairs', 'T.List[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #30 (line in Coconut source)



# Data.Bimap:

codes = Bimap.fromList([("b", 2), ("a", 1), ("c", 3)])  #35 (line in Coconut source)


def test_bimap_lookup() -> None:  #38 (line in Coconut source)
    assert Bimap.lookup("a", codes) == Just(1) and Bimap.lookupR(2, codes) == Just("b")  #39 (line in Coconut source)
    assert Bimap.lookup("z", codes) == nothing and Bimap.lookupR(9, codes) == nothing  #40 (line in Coconut source)
    assert (_coconut_op_U21)(codes, "a") == 1 and (_coconut_op_U21_U3e)(codes, 1) == "a"  #41 (line in Coconut source)
    assert (_coconut_op_U21_U3f)(codes, "z") == nothing and (_coconut_op_U21_U3f_U3e)(codes, 3) == Just("c")  #42 (line in Coconut source)
    assert (  #43 (line in Coconut source)
        (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U21)(codes, "z"))), ErrorCall) and  #44 (line in Coconut source)
        (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U21_U3e)(codes, 9))), ErrorCall))  #45 (line in Coconut source)
    assert (Bimap.member("a", codes), Bimap.memberR(1, codes), Bimap.notMember("a", codes), Bimap.notMemberR(9, codes)) == (  #47 (line in Coconut source)
        True, True, False, True)  #48 (line in Coconut source)
    assert Bimap.pairMember(("a", 1), codes) and Bimap.pairNotMember(("a", 2), codes)  #50 (line in Coconut source)
    assert Bimap.size(codes) == 3 and Bimap.null(Bimap.empty) and not Bimap.null(codes)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bimap_lookup)  #38 (line in Coconut source)


def test_bimap_changes() -> None:  #54 (line in Coconut source)
    assert Bimap.toList(Bimap.insert("a", 2, codes)) == [("a", 2), ("c", 3)]  #55 (line in Coconut source)
    assert (  #56 (line in Coconut source)
        Bimap.tryInsert("a", 2, codes) == codes  #57 (line in Coconut source)
        and Bimap.size(Bimap.tryInsert("d", 4, codes)) == 4)  #58 (line in Coconut source)
    assert (  #60 (line in Coconut source)
        Bimap.toList(Bimap.delete("a", codes))  #61 (line in Coconut source)
        == [("b", 2), ("c", 3)]  #62 (line in Coconut source)
        == Bimap.toList(Bimap.deleteR(1, codes)))  #63 (line in Coconut source)
    assert Bimap.delete("z", codes) == codes  #65 (line in Coconut source)
    assert Bimap.toList(Bimap.adjust((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), "a", codes)) == [  #66 (line in Coconut source)
        ("a", 10), ("b", 2), ("c", 3)]  #67 (line in Coconut source)
    # (changing a key to one that's there deletes the pair that had it)
    assert Bimap.toList(Bimap.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), "a", codes)) == [("a", 2), ("c", 3)]  #70 (line in Coconut source)
    assert Bimap.toList(Bimap.adjustR(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), 1, codes)) == [  #71 (line in Coconut source)
        ("A", 1), ("b", 2), ("c", 3)]  #72 (line in Coconut source)
    assert (  #74 (line in Coconut source)
        Bimap.lookup("a", Bimap.adjustWithKey(lambda k, v: len(k) + 9, "a", codes))  #75 (line in Coconut source)
        == Just(10))  #76 (line in Coconut source)
    assert Bimap.lookupR(1, Bimap.adjustWithKeyR(lambda k, v: v * k * 2, 1, codes)) == Just(  #78 (line in Coconut source)
        "aa")  #79 (line in Coconut source)
    assert Bimap.toList(Bimap.update(const(nothing), "a", codes)) == [("b", 2), ("c", 3)]  #81 (line in Coconut source)
    assert Bimap.toList(Bimap.updateR(const(nothing), 2, codes)) == [("a", 1), ("c", 3)]  #82 (line in Coconut source)
    assert Bimap.updateWithKey(lambda k, v: Just(v), "a", codes) == codes  #83 (line in Coconut source)
    assert Bimap.updateWithKeyR(lambda k, v: Just(v), 1, codes) == codes  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bimap_changes)  #54 (line in Coconut source)


def test_bimap_ends() -> None:  #87 (line in Coconut source)
    bi = Bimap.fromList([(1, "z"), (2, "y"), (3, "x")])  #88 (line in Coconut source)
    assert (Bimap.findMin(bi), Bimap.findMinR(bi)) == ((1, "z"), ("x", 3))  #89 (line in Coconut source)
    assert (Bimap.findMax(bi), Bimap.findMaxR(bi)) == ((3, "x"), ("z", 1))  #90 (line in Coconut source)
    assert (  #91 (line in Coconut source)
        Bimap.deleteFindMin(bi) == ((1, "z"), Bimap.deleteMaxR(bi))  #92 (line in Coconut source)
        and Bimap.deleteFindMax(bi)[1] == Bimap.deleteMinR(bi))  #93 (line in Coconut source)
    assert (  #95 (line in Coconut source)
        Bimap.deleteFindMinR(bi) == (("x", 3), Bimap.deleteMax(bi))  #96 (line in Coconut source)
        and Bimap.deleteFindMaxR(bi)[1] == Bimap.deleteMin(bi))  #97 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Bimap.findMin(Bimap.empty))), ErrorCall)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bimap_ends)  #87 (line in Coconut source)


def test_bimap_conversions() -> None:  #102 (line in Coconut source)
    assert Bimap.toAscListR(codes) == [(1, "a"), (2, "b"), (3, "c")]  #103 (line in Coconut source)
    assert (Bimap.keys(codes), Bimap.keysR(codes)) == (["a", "b", "c"], [1, 2, 3])  #104 (line in Coconut source)
    assert (Bimap.toList)(Bimap.fromList([(1, "a"), (1, "b"), (2, "b")])) == [(2, "b"),]  #105 (line in Coconut source)
    assert (Bimap.toList)(Bimap.fromAList([(1, "a"), (1, "b"), (2, "b")])) == [  #106 (line in Coconut source)
        (1, "a"), (2, "b")]  #107 (line in Coconut source)
    assert Bimap.fromAscPairList([(1, 2), (3, 4)]) == Bimap.fromList([(3, 4), (1, 2)])  #109 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Bimap.fromAscPairList([(1, 4), (3, 2)]))), ErrorCall)  #110 (line in Coconut source)
    assert (  #111 (line in Coconut source)
        Bimap.twist(Bimap.twist(codes)) == codes  #112 (line in Coconut source)
        and Bimap.toMapR(codes) == Bimap.toMap(Bimap.twist(codes)))  #113 (line in Coconut source)
    assert Bimap.toList(Bimap.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), codes))[0] == ("A", 1) and Bimap.toList(Bimap.mapR((_coconut_minus), codes))[0] == (  #115 (line in Coconut source)
        "a", -1)  #116 (line in Coconut source)
    assert Bimap.fold(lambda x, y, acc: [x * y,] + acc, [], codes) == ["a", "bb", "ccc"]  #118 (line in Coconut source)
    assert Bimap.toList(Bimap.filter(lambda _, y: y > 1, codes)) == [("b", 2), ("c", 3)]  #119 (line in Coconut source)
    odd, rest = Bimap.partition(lambda _, y: y % 2 == 1, codes)  #120 (line in Coconut source)
    assert (Bimap.keys(odd), Bimap.keys(rest)) == (["a", "c"], ["b",])  #121 (line in Coconut source)
    assert show(Just(codes)) == 'Just (fromList [("a",1),("b",2),("c",3)])'  #122 (line in Coconut source)
    assert (  #123 (line in Coconut source)
        Bimap.fromList([(1, 2),]) < Bimap.fromList([(1, 3),])  #124 (line in Coconut source)
        and len({codes, Bimap.fromList([("a", 1),])}) == 2)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bimap_conversions)  #102 (line in Coconut source)


def test_bimap_properties() -> None:  #129 (line in Coconut source)
    # (the bimap package's own properties)
    def by_insertion(pairs: Pairs) -> T.Any:  #131 (line in Coconut source)
        return reduce(  #131 (line in Coconut source)
            lambda bi, pair: Bimap.insert(*pair, bi), pairs, Bimap.empty)  #132 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_insertion, None, lambda: {"Pairs": lambda: Pairs, "T": lambda: T})  #131 (line in Coconut source)


    def is_consistent(pairs: Pairs) -> bool:  #135 (line in Coconut source)
        _coconut_where_bi_0 = Bimap.fromList(pairs)  #141 (line in Coconut source)

        return (  #136 (line in Coconut source)
            _coconut_where_bi_0 == by_insertion(pairs)  #137 (line in Coconut source)
            and Bimap.valid(_coconut_where_bi_0)  #138 (line in Coconut source)
            and all(((_coconut_op_U21_U3e)(_coconut_where_bi_0, ((_coconut_op_U21)(_coconut_where_bi_0, x))) == x for x in Bimap.keys(_coconut_where_bi_0))))  #139 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_consistent, None, lambda: {"Pairs": lambda: Pairs, "bool": lambda: bool})  #135 (line in Coconut source)


    def keeps_the_rest(pairs: Pairs, x: int, y: int) -> bool:  #143 (line in Coconut source)
        _coconut_where_bi_1 = Bimap.fromList(pairs)  #148 (line in Coconut source)

        return all(  #144 (line in Coconut source)
            (Bimap.pairMember(pair, Bimap.tryInsert(x, y, _coconut_where_bi_1))  #145 (line in Coconut source)
            for pair in Bimap.toList(_coconut_where_bi_1)))  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(keeps_the_rest, None, lambda: {"Pairs": lambda: Pairs, "int": lambda: int, "bool": lambda: bool})  #143 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def inserts(pairs: Pairs, x: int, y: int) -> bool:  #150 (line in Coconut source)
        _coconut_where_bi_2 = Bimap.insert(x, y, Bimap.fromList(pairs))  #152 (line in Coconut source)

        if TYPE_CHECKING:  #151 (line in Coconut source)
            return Bimap.pairMember((x, y), _coconut_where_bi_2) and Bimap.valid(_coconut_where_bi_2)  #151 (line in Coconut source)
        else:  #151 (line in Coconut source)
            _coconut_tail_operand_0 = Bimap.pairMember((x, y), _coconut_where_bi_2)  #151 (line in Coconut source)
            if not _coconut_tail_operand_0:  #151 (line in Coconut source)
                return _coconut_tail_operand_0  #151 (line in Coconut source)
            return _coconut_tail_call_of(Bimap.valid)(_coconut_where_bi_2)  #151 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inserts, None, lambda: {"Pairs": lambda: Pairs, "int": lambda: int, "bool": lambda: bool})  #150 (line in Coconut source)


    assert all(  #154 (line in Coconut source)
        (isSuccess(unIO(quickCheckResult(law)))  #155 (line in Coconut source)
        for law in (is_consistent, keeps_the_rest, inserts)))  #156 (line in Coconut source)


# Data.MultiSet:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bimap_properties)  #129 (line in Coconut source)


letters = MultiSet.fromList("mississippi")  #162 (line in Coconut source)


def test_multiset_queries() -> None:  #165 (line in Coconut source)
    assert MultiSet.toOccurList(letters) == [("i", 4), ("m", 1), ("p", 2), ("s", 4)]  #166 (line in Coconut source)
    assert (MultiSet.size(letters), MultiSet.distinctSize(letters)) == (11, 4)  #167 (line in Coconut source)
    assert (MultiSet.occur("s", letters), MultiSet.occur("z", letters)) == (4, 0)  #168 (line in Coconut source)
    assert MultiSet.member("m", letters) and MultiSet.notMember("z", letters)  #169 (line in Coconut source)
    small = MultiSet.fromList("miss")  #170 (line in Coconut source)
    assert MultiSet.isSubsetOf(small, letters) and not MultiSet.isSubsetOf(  #171 (line in Coconut source)
        MultiSet.fromList("mm"), letters)  #172 (line in Coconut source)
    assert MultiSet.isProperSubsetOf(small, letters) and not MultiSet.isProperSubsetOf(  #174 (line in Coconut source)
        small, small)  #175 (line in Coconut source)
    assert MultiSet.null(MultiSet.empty) and not MultiSet.null(small)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiset_queries)  #165 (line in Coconut source)


def test_multiset_changes() -> None:  #180 (line in Coconut source)
    ms = MultiSet.fromList([1, 2, 2])  #181 (line in Coconut source)
    assert MultiSet.toList(MultiSet.insert(1, ms)) == [1, 1, 2, 2]  #182 (line in Coconut source)
    assert MultiSet.toList(MultiSet.insertMany(0, 3, ms)) == [0, 0, 0, 1, 2, 2]  #183 (line in Coconut source)
    assert (  #184 (line in Coconut source)
        MultiSet.insertMany(5, 0, ms) == ms  #185 (line in Coconut source)
        and MultiSet.insertMany(2, -1, ms) == MultiSet.delete(2, ms))  #186 (line in Coconut source)
    assert [MultiSet.toList(MultiSet.deleteMany(2, n, ms)) for n in (0, 1, 2, 3)] == [  #188 (line in Coconut source)
        [1, 2, 2], [1, 2], [1,], [1,]]  #189 (line in Coconut source)
    assert (  #191 (line in Coconut source)
        MultiSet.deleteAll(2, ms) == MultiSet.singleton(1)  #192 (line in Coconut source)
        and MultiSet.delete(9, ms) == ms)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiset_changes)  #180 (line in Coconut source)


def test_multiset_combining() -> None:  #197 (line in Coconut source)
    a, b = MultiSet.fromList([1, 1, 2]), MultiSet.fromList([1, 3])  #198 (line in Coconut source)
    combined = [(MultiSet.toList)(f(a, b)) for f in (  #199 (line in Coconut source)
        MultiSet.union, MultiSet.maxUnion, MultiSet.difference, MultiSet.intersection)]  #200 (line in Coconut source)
    assert combined == [[1, 1, 1, 2, 3], [1, 1, 2, 3], [1, 2], [1,]]  #202 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(a, b) == MultiSet.unions([a, b]) == mconcat([a, b]) and (_coconut_op_U3c_U3e)(a, mempty) == a  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiset_combining)  #197 (line in Coconut source)


def test_multiset_functions() -> None:  #206 (line in Coconut source)
    ms = MultiSet.fromList([1, 2, 2, 3])  #207 (line in Coconut source)
    assert MultiSet.toList(MultiSet.map((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())), ms)) == [0, 1, 1, 1]  #208 (line in Coconut source)
    assert MultiSet.toList(MultiSet.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), ms)) == [2, 2, 3]  #209 (line in Coconut source)
    assert MultiSet.partition((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), ms) == (  #210 (line in Coconut source)
        MultiSet.fromList([2, 2, 3]), MultiSet.singleton(1))  #211 (line in Coconut source)
    assert MultiSet.splitOccur(2, ms) == (  #213 (line in Coconut source)
        MultiSet.singleton(1), 2, MultiSet.singleton(3))  #214 (line in Coconut source)
    assert MultiSet.split(2, ms) == (MultiSet.singleton(1), MultiSet.singleton(3))  #216 (line in Coconut source)
    assert (  #217 (line in Coconut source)
        MultiSet.toList(MultiSet.mapMaybe(lambda x: Just(-x) if x > 1 else nothing, ms))  #218 (line in Coconut source)
        == [-3, -2, -2])  #219 (line in Coconut source)
    assert MultiSet.mapEither(lambda x: Right(x) if x > 1 else Left(str(x)), ms) == (  #221 (line in Coconut source)
        MultiSet.singleton("1"), MultiSet.fromList([2, 2, 3]))  #222 (line in Coconut source)
    assert MultiSet.toList(MultiSet.concatMap(lambda x: [x, 0], ms)) == [  #224 (line in Coconut source)
        0, 0, 0, 0, 1, 2, 2, 3]  #225 (line in Coconut source)
    twice = lambda x: MultiSet.fromList([x, x])  #227 (line in Coconut source)
    assert (  #228 (line in Coconut source)
        MultiSet.bind(ms, twice)  #229 (line in Coconut source)
        == MultiSet.unionsMap(twice, ms)  #230 (line in Coconut source)
        == MultiSet.join(MultiSet.map(twice, ms)))  #231 (line in Coconut source)
    assert MultiSet.occur(2, MultiSet.bind(ms, twice)) == 4  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiset_functions)  #206 (line in Coconut source)


def test_multiset_folds() -> None:  #236 (line in Coconut source)
    ms = MultiSet.fromList([3, 1, 2, 2])  #237 (line in Coconut source)
    assert (  #238 (line in Coconut source)
        MultiSet.fold(lambda x, acc: [x,] + acc, [], ms)  #239 (line in Coconut source)
        == [1, 2, 2, 3]  #240 (line in Coconut source)
        == foldr(lambda x, acc: [x,] + acc, [], ms))  #241 (line in Coconut source)
    assert MultiSet.foldOccur(lambda x, n, acc: x * n + acc, 0, ms) == 8 == sum(ms)  #243 (line in Coconut source)
    assert (MultiSet.findMin(ms), MultiSet.findMax(ms)) == (1, 3)  #244 (line in Coconut source)
    assert MultiSet.toList(MultiSet.deleteMax(MultiSet.deleteMin(ms))) == [2, 2]  #245 (line in Coconut source)
    assert MultiSet.toList(MultiSet.deleteMinAll(MultiSet.deleteMin(ms))) == [3,]  #246 (line in Coconut source)
    assert MultiSet.toList(MultiSet.deleteMaxAll(ms)) == [1, 2, 2]  #247 (line in Coconut source)
    assert MultiSet.minView(ms) == Just((1, MultiSet.fromList([2, 2, 3])))  #248 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        MultiSet.maxView(ms) == Just((3, MultiSet.fromList([1, 2, 2])))  #250 (line in Coconut source)
        and MultiSet.minView(MultiSet.empty) == nothing)  #251 (line in Coconut source)
    assert MultiSet.deleteMin(MultiSet.empty) == MultiSet.empty  #253 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: MultiSet.findMin(MultiSet.empty))), ErrorCall)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiset_folds)  #236 (line in Coconut source)


def test_multiset_conversions() -> None:  #257 (line in Coconut source)
    ms = MultiSet.fromList([2, 1, 2])  #258 (line in Coconut source)
    assert ms == MultiSet.fromMap(_coconut_multiset([1, 2, 2])) and multiset(MultiSet.toMap(ms)) == _coconut_multiset([1, 2, 2])  #259 (line in Coconut source)
    assert MultiSet.fromMap({1: 0, 2: -1, 3: 1}) == MultiSet.singleton(3)  #262 (line in Coconut source)
    assert (  #263 (line in Coconut source)
        MultiSet.toSet(ms) == {1, 2}  #264 (line in Coconut source)
        and MultiSet.fromSet({1, 2}) == MultiSet.fromList([1, 2]))  #265 (line in Coconut source)
    assert (  #267 (line in Coconut source)
        MultiSet.fromOccurList([(1, 1), (2, 1), (2, 1)]) == ms  #268 (line in Coconut source)
        and MultiSet.distinctElems(ms) == [1, 2])  #269 (line in Coconut source)
    assert (  #271 (line in Coconut source)
        show(Just(ms)) == "Just (fromOccurList [(1,1),(2,2)])"  #272 (line in Coconut source)
        and 2 in ms  #273 (line in Coconut source)
        and len(ms) == 3)  #274 (line in Coconut source)
    assert {ms: "x"}[MultiSet.fromList([1, 2, 2])] == "x" and MultiSet.valid(ms)  #276 (line in Coconut source)
    assert IntMultiSet.fromList([1, 1]) == MultiSet.fromList([1, 1])  #277 (line in Coconut source)


# Data.CaseInsensitive:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiset_conversions)  #257 (line in Coconut source)


def test_case_insensitive() -> None:  #283 (line in Coconut source)
    assert CI.mk("Content-Type") == CI.mk("content-type") != CI.mk("content")  #284 (line in Coconut source)
    assert (  #285 (line in Coconut source)
        CI.original(CI.mk("Content-Type")) == "Content-Type"  #286 (line in Coconut source)
        and CI.foldedCase(CI.mk("ABC")) == "abc")  #287 (line in Coconut source)
    assert CI.mk("Straße") == CI.mk("STRASSE")  #289 (line in Coconut source)
    assert {CI.mk("Host"): 1}[CI.mk("HOST")] == 1  #290 (line in Coconut source)
    assert [str(x) for x in sorted(map(CI.mk, ["b", "C", "A"]))] == ["A", "b", "C"]  #291 (line in Coconut source)
    assert compare(CI.mk("a"), CI.mk("B")) == compare("a", "b")  #292 (line in Coconut source)
    assert show(Just(CI.mk("Ab"))) == 'Just "Ab"' and read('"Ab"', CI.CI) == CI.mk("aB")  #293 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(  #294 (line in Coconut source)
        CI.mk("Ab"), CI.mk("cD")) == CI.mk("abcd")  #295 (line in Coconut source)
        and CI.original((_coconut_op_U3c_U3e)(CI.mk("Ab"), mempty)) == "Ab")  #296 (line in Coconut source)
    assert (  #298 (line in Coconut source)
        CI.map(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), CI.mk("Ab")) == CI.mk("bA")  #299 (line in Coconut source)
        and CI.traverse(Just, CI.mk("A")) == Just(CI.mk("a")))  #300 (line in Coconut source)
    assert fromString("A", CI.CI) == CI.mk("a") and unsafeMk("A") != CI.mk("a")  #302 (line in Coconut source)
    assert CI.foldCase(CI.mk("Ab")).original == "ab" and CI.foldCase(["A", "b"]) == [  #303 (line in Coconut source)
        "a", "b"]  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_case_insensitive)  #283 (line in Coconut source)


def test_case_insensitive_bytes() -> None:  #308 (line in Coconut source)
    # every ISO-8859-1 letter except for two, whose capitals aren't in it
    latin = bytes(range(256))  #310 (line in Coconut source)
    upper = bytes((b if chr(b) in "µÿß" else ord(chr(b).upper()) for b in latin))  #311 (line in Coconut source)
    assert CI.mk(latin) == CI.mk(upper)  #312 (line in Coconut source)
    assert [(a, b) for a, b in product(range(256), repeat=2) if a < b and CI.foldCase(bytes([a,])) == CI.foldCase(bytes([b,]))] == [  #313 (line in Coconut source)
        (n, n + 32) for n in range(256) if 65 <= n <= 90 or 192 <= n <= 222 and n != 215]  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_case_insensitive_bytes)  #308 (line in Coconut source)
