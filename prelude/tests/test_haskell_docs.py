#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc6c01e30

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_haskell_docs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Examples from the documentation of Haskell's libraries, which these should agree with."""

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



import pytest  #3 (line in Coconut source)

from prelude import show  #5 (line in Coconut source)
from prelude import read  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import enumFromTo  #5 (line in Coconut source)
from prelude import enumFromThen  #5 (line in Coconut source)
from prelude import enumFromThenTo  #5 (line in Coconut source)
from prelude import toList  #5 (line in Coconut source)
from prelude import not_  #5 (line in Coconut source)
from prelude import maximum  #5 (line in Coconut source)
from prelude import minimum  #5 (line in Coconut source)
from prelude import length  #5 (line in Coconut source)
from prelude import null  #5 (line in Coconut source)
from prelude import ErrorCall  #5 (line in Coconut source)
from prelude.Control.Applicative import ZipList  #22 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #23 (line in Coconut source)
from prelude.Control.Monad import when  #24 (line in Coconut source)
from prelude.Control.Monad import unless  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #25 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #26 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #28 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #29 (line in Coconut source)
from prelude.Data import ByteString  #30 (line in Coconut source)
from prelude.Data import IntMap  #30 (line in Coconut source)
from prelude.Data import List as L  #30 (line in Coconut source)
from prelude.Data import Map  #30 (line in Coconut source)
from prelude.Data import Text  #30 (line in Coconut source)
from prelude.Data.List import NonEmpty as NE  #31 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #32 (line in Coconut source)
from prelude.Data.Bits.Lens import bits  #33 (line in Coconut source)
from prelude.Data.Bits.Lens import bytewise  #33 (line in Coconut source)
from prelude.Data.Int import Int8  #34 (line in Coconut source)
from prelude.Data.List.Split import condense  #35 (line in Coconut source)
from prelude.Data.List.Split import defaultSplitter  #35 (line in Coconut source)
from prelude.Data.List.Split import dropBlanks  #35 (line in Coconut source)
from prelude.Data.List.Split import dropDelims  #35 (line in Coconut source)
from prelude.Data.List.Split import dropInnerBlanks  #35 (line in Coconut source)
from prelude.Data.List.Split import endBy  #35 (line in Coconut source)
from prelude.Data.List.Split import keepDelimsL  #35 (line in Coconut source)
from prelude.Data.List.Split import linesBy  #35 (line in Coconut source)
from prelude.Data.List.Split import onSublist  #35 (line in Coconut source)
from prelude.Data.List.Split import oneOf  #35 (line in Coconut source)
from prelude.Data.List.Split import split  #35 (line in Coconut source)
from prelude.Data.List.Split import splitOn  #35 (line in Coconut source)
from prelude.Data.List.Split import wordsBy  #35 (line in Coconut source)
from prelude.Data.Word import Word8  #50 (line in Coconut source)
from prelude.Data.Word import Word32  #50 (line in Coconut source)
from prelude.Control.Lens import over  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e_U2e  #51 (line in Coconut source)
from prelude.Data.Monoid import Sum  #52 (line in Coconut source)
from prelude.Data.Ord import Down  #53 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #54 (line in Coconut source)
from prelude.tests.helpers import raised  #55 (line in Coconut source)


def test_infinite_lists():  #58 (line in Coconut source)
    """Lists that Haskell can work out the start of, or an answer about, without reaching their end."""  #59 (line in Coconut source)
    evens, odds, nats = count(0, 2), count(1, 2), count()  #60 (line in Coconut source)
    cases = [  #61 (line in Coconut source)
        (L.nub((map)(_coconut_complex_partial(_coconut.operator.mod, {1: 5}, 2, ()), nats)), 5, [0, 1, 2, 3, 4]),  #62 (line in Coconut source)
        (L.group((map)(_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ()), nats)), 2, [[0, 0], [1, 1]]),  #63 (line in Coconut source)
        (L.partition(lambda x: x % 2 == 0, nats)[0], 3, [0, 2, 4]),  #64 (line in Coconut source)
        (L.partition(lambda x: x % 2 == 0, nats)[1], 3, [1, 3, 5]),  #65 (line in Coconut source)
        (L.span((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), nats)[1], 2, [3, 4]),  #66 (line in Coconut source)
        (L.inits(count(1)), 4, [[], [1,], [1, 2], [1, 2, 3]]),  #67 (line in Coconut source)
        (L.subsequences(nats), 6, [[], [0,], [1,], [0, 1], [2,], [0, 2]]),  #68 (line in Coconut source)
        (L.union(evens, odds), 5, [0, 2, 4, 6, 8]),  #69 (line in Coconut source)
        (L.intersect(count(100), nats), 3, [100, 101, 102]),  #70 (line in Coconut source)
        (L.intersect(L.cycle([1, 2, 3]), [2,]), 3, [2, 2, 2]),  #71 (line in Coconut source)
        (L.delete(1, nats), 3, [0, 2, 3]),  #72 (line in Coconut source)
        (L.insert(2, nats), 5, [0, 1, 2, 2, 3]),  #73 (line in Coconut source)
        (L.transpose([nats, count(5)]), 2, [[0, 5], [1, 6]])]  #74 (line in Coconut source)
    assert [list(_coconut_iter_getitem(xs, _coconut.slice(None, n))) for xs, n, _ in cases] == [want for _, _, want in cases]  #76 (line in Coconut source)
    assert list(_coconut_iter_getitem(_coconut_iter_getitem(L.tails(nats), 2), _coconut.slice(None, 2))) == [2, 3]  #77 (line in Coconut source)
    # (they can be used more than once)
    evens_, odds_ = L.partition(lambda x: x % 2 == 0, nats)  #79 (line in Coconut source)
    assert list(_coconut_iter_getitem(evens_, _coconut.slice(None, 2))) == list(_coconut_iter_getitem(evens_, _coconut.slice(None, 2))) == [0, 2] and list(_coconut_iter_getitem(odds_, _coconut.slice(None, 1))) == [1,]  #80 (line in Coconut source)
    assert L.isPrefixOf(range(100), nats) and not L.isPrefixOf(nats, count(1))  #81 (line in Coconut source)
    assert not L.isSuffixOf(nats, range(100)) and not L.isPrefixOf(nats, range(100))  #82 (line in Coconut source)
    assert L.isInfixOf(range(20, 51), nats) and not L.isInfixOf(nats, range(20, 51))  #83 (line in Coconut source)



def test_lazy_lists_without_a_length():  #86 (line in Coconut source)
    small = (filter)(_coconut_complex_partial(_coconut.operator.gt, {1: 6}, 2, ()), range(10))  #87 (line in Coconut source)
    assert length((map)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), small)) == 3 and not null((map)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), small))  #88 (line in Coconut source)
    assert null((  #89 (line in Coconut source)
        map)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()),  #92 (line in Coconut source)
        (filter)(_coconut_complex_partial(_coconut.operator.gt, {1: 6}, 2, ()), ())))  #91 (line in Coconut source)
    assert (list)(ZipList((map)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), small)).__fmap__(str).getZipList) == [  #94 (line in Coconut source)
        "8", "9", "10"]  #95 (line in Coconut source)
    assert (list)((map)(list, L.tails(small))) == [[7, 8, 9], [8, 9], [9,], []]  #97 (line in Coconut source)



def test_strings_from_strings():  #100 (line in Coconut source)
    assert L.subsequences("abc") == ["", "a", "b", "ab", "c", "ac", "bc", "abc"]  #101 (line in Coconut source)
    assert L.permutations("abc") == ["abc", "bac", "cba", "bca", "cab", "acb"]  #102 (line in Coconut source)
    assert L.tails("ab") == ["ab", "b", ""] and L.inits("ab") == ["", "a", "ab"]  #103 (line in Coconut source)
    assert L.union("abc", "bdd") == "abcd" and L.intersect("abca", "ca") == "aca"  #104 (line in Coconut source)
    assert L.unionBy((_coconut.operator.gt), [3, 4, 5], [1, 2, 3, 4, 5, 6]) == [3, 4, 5, 4, 5, 6]  #105 (line in Coconut source)
    assert (  #106 (line in Coconut source)
        L.stripPrefix("foo", "foobar") == Just("bar")  #107 (line in Coconut source)
        and L.stripPrefix("foo", "barfoo") == nothing)  #108 (line in Coconut source)



def test_ranges_of_fractions():  #112 (line in Coconut source)
    assert (show)((list)(enumFromTo(0, 1.5))) == "[0.0,1.0,2.0]"  #113 (line in Coconut source)
    assert (show)((list)(enumFromThenTo(0, 1, 2.5))) == "[0.0,1.0,2.0,3.0]"  #114 (line in Coconut source)
    assert (show)((list)(_coconut_iter_getitem(enumFromThen(0, 0.5), _coconut.slice(None, 3)))) == "[0.0,0.5,1.0]"  #115 (line in Coconut source)



shown = [  #118 (line in Coconut source)
    (Identity(1), "Identity 1"),  #119 (line in Coconut source)
    (Const("Hello"), 'Const "Hello"'),  #120 (line in Coconut source)
    (Down(-1), "Down (-1)"),  #121 (line in Coconut source)
    (Compose(Just([1,])), "Compose (Just [1])"),  #122 (line in Coconut source)
    (Reverse([1,]), "Reverse [1]"),  #123 (line in Coconut source)
    (Backwards([1,]), "Backwards [1]"),  #124 (line in Coconut source)
    (IdentityT([1,]), "IdentityT [1]"),  #125 (line in Coconut source)
    (Tagged(1), "Tagged 1"),  #126 (line in Coconut source)
    (Sum(1), "Sum {getSum = 1}")]  #127 (line in Coconut source)


@pytest.mark.parametrize("x, want", shown)  #131 (line in Coconut source)
def test_show_newtypes(x, want):  #132 (line in Coconut source)
    assert show(x) == want  #133 (line in Coconut source)



def test_read_newtypes():  #136 (line in Coconut source)
    assert read("Identity 1") == Identity(1) and read("Just (Down (-1))") == Just(  #137 (line in Coconut source)
        Down(-1))  #138 (line in Coconut source)



def test_when_unless():  #142 (line in Coconut source)
    assert when(False, Just(())) == Just(()) == unless(True, nothing)  #143 (line in Coconut source)
    assert unless(False, nothing) == nothing and when(False, [1, 2]) == [(),]  #144 (line in Coconut source)



def test_IntMap_updateLookupWithKey():  #147 (line in Coconut source)
    m = {5: "a", 3: "b"}  #148 (line in Coconut source)
    func = lambda k, x: Just(f"{k}:new a") if x == "a" else nothing  #149 (line in Coconut source)
    assert IntMap.updateLookupWithKey(func, 5, m) == (Just("a"), {3: "b", 5: "5:new a"})  #150 (line in Coconut source)
    assert Map.updateLookupWithKey(func, 5, m) == (  #151 (line in Coconut source)
        Just("5:new a"), {3: "b", 5: "5:new a"})  #152 (line in Coconut source)
    assert IntMap.updateLookupWithKey(func, 7, m) == (nothing, m)  #154 (line in Coconut source)
    assert (  #155 (line in Coconut source)
        IntMap.updateLookupWithKey(func, 3, m)  #156 (line in Coconut source)
        == Map.updateLookupWithKey(func, 3, m)  #157 (line in Coconut source)
        == (Just("b"), {5: "a"}))  #158 (line in Coconut source)



def test_split():  #162 (line in Coconut source)
    assert split(onSublist(""), "abc") == ["", "", "a", "", "b", "", "c"]  #163 (line in Coconut source)
    assert split(dropDelims(dropBlanks(onSublist(""))), "abc") == ["a", "b", "c"]  #164 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        splitOn("", "abc") == ["", "a", "b", "c"]  #166 (line in Coconut source)
        and splitOn("", "") == splitOn("x", "") == ["",])  #167 (line in Coconut source)
    assert split((dropBlanks)(oneOf(":")), "::b:::a") == ["::", "b", ":::", "a"]  #169 (line in Coconut source)
    assert split((dropInnerBlanks)(oneOf(":")), "::b:::a") == [  #170 (line in Coconut source)
        "", ":", ":", "b", ":", ":", ":", "a"]  #171 (line in Coconut source)
    assert split((condense)(oneOf(":")), "::b:::a:") == [  #173 (line in Coconut source)
        "", "::", "b", ":::", "a", ":", ""]  #174 (line in Coconut source)
    assert split(dropInnerBlanks(keepDelimsL(oneOf(","))), "a,,b") == ["a", ",", ",b"]  #176 (line in Coconut source)
    assert split(defaultSplitter, "abc") == ["abc",]  #177 (line in Coconut source)
    assert (  #178 (line in Coconut source)
        endBy(";", "") == linesBy((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())), "") == []  #179 (line in Coconut source)
        and wordsBy((_coconut_complex_partial(_coconut.operator.eq, {1: " "}, 2, ())), "  a  b ") == ["a", "b"])  #180 (line in Coconut source)



def test_long_subsequences():  #184 (line in Coconut source)
    letters = "abcdefghijklmnopqrstuvwxyz"  #185 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(L.subsequences(letters), _coconut.slice(None, 5))) == ["", "a", "b", "ab", "c"]  #186 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(L.permutations(letters), _coconut.slice(None, 2))) == [letters, "ba" + letters[2:]]  #187 (line in Coconut source)



def test_fixed_bits():  #190 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(Word8(5), bits) == [True, False, True, False, False, False, False, False]  #191 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(Word32(1312301580), bytewise) == [12, 34, 56, 78]  #192 (line in Coconut source)
    flipped = over(bits, not_, Word8(5))  #193 (line in Coconut source)
    assert (  #194 (line in Coconut source)
        flipped == 250 and (isinstance)(flipped, Word8) and over(bits, not_, Int8(5)) == -6)  #195 (line in Coconut source)
    assert over(bytewise, (_coconut_left_section(_coconut_minus, 255)), 5) == -6  #197 (line in Coconut source)



def test_toList():  #200 (line in Coconut source)
    assert [toList(x) for x in (nothing, Just(42), Left("foo"), Identity(1))] == [  #201 (line in Coconut source)
        [], [42,], [], [1,]]  #202 (line in Coconut source)



partial = [  #206 (line in Coconut source)
    (L.head, "head"),  #207 (line in Coconut source)
    (L.last, "last"),  #208 (line in Coconut source)
    (L.tail, "tail"),  #209 (line in Coconut source)
    (L.init, "init"),  #210 (line in Coconut source)
    (L.cycle, "cycle"),  #211 (line in Coconut source)
    (maximum, "maximum"),  #212 (line in Coconut source)
    (minimum, "minimum"),  #213 (line in Coconut source)
    (_coconut_partial(L.foldr1, (_coconut.operator.add)), "foldr1"),  #214 (line in Coconut source)
    (_coconut_partial(L.foldl1, (_coconut.operator.add)), "foldl1")]  #215 (line in Coconut source)


@pytest.mark.parametrize("func, name", partial)  #219 (line in Coconut source)
def test_empty_lists(func, name):  #220 (line in Coconut source)
    err = raised(_coconut_implicit_lambda(lambda _=None: func([])))  #221 (line in Coconut source)
    assert str(err) == f"Prelude.{name}: empty list"  #222 (line in Coconut source)
    # (Python's own functions raise one of the last two)
    assert (  #224 (line in Coconut source)
        (isinstance)(err, ErrorCall) and  #225 (line in Coconut source)
        (isinstance)(err, IndexError) and  #226 (line in Coconut source)
        (isinstance)(err, ValueError))  #227 (line in Coconut source)



def test_NonEmpty_of_Foldables():  #231 (line in Coconut source)
    ne = NonEmpty(1, [1, 2])  #232 (line in Coconut source)
    assert NE.group(ne) == [NonEmpty(1, [1,]), NonEmpty(2)] == NE.groupAllWith(ident, ne)  #233 (line in Coconut source)
    assert (  #234 (line in Coconut source)
        NE.inits(ne) == NonEmpty([], [[1,], [1, 1], [1, 1, 2]])  #235 (line in Coconut source)
        and NE.tails(ne).head == [1, 1, 2])  #236 (line in Coconut source)
    assert (  #238 (line in Coconut source)
        NE.scanl((_coconut.operator.add), 0, ne) == NonEmpty(0, [1, 2, 4])  #239 (line in Coconut source)
        and NE.insert(0, ne) == NonEmpty(0, [1, 1, 2]))  #240 (line in Coconut source)
    assert NE.fromList(ne) == ne and NE.nonEmpty(Just(1)) == Just(NonEmpty(1))  #242 (line in Coconut source)



def test_dropping_too_many():  #245 (line in Coconut source)
    assert Text.takeEnd(4, "abc") == "abc" and Text.dropEnd(4, "abc") == ""  #246 (line in Coconut source)
    assert (  #247 (line in Coconut source)
        ByteString.takeEnd(4, b"abc") == b"abc" and ByteString.dropEnd(4, b"abc") == b"")  #248 (line in Coconut source)
