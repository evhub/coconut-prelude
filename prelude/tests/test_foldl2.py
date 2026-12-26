#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9f67bdd

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_foldl2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of the foldl package: Control.Scanl and Control.Foldl's submodules."""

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



import prelude.Control.Foldl as L  #3 (line in Coconut source)
import prelude.Control.Foldl.ByteString as LB  #4 (line in Coconut source)
import prelude.Control.Foldl.NonEmpty as L1  #5 (line in Coconut source)
import prelude.Control.Foldl.Text as LT  #6 (line in Coconut source)
import prelude.Control.Scanl as SL  #7 (line in Coconut source)
from prelude import ErrorCall  #8 (line in Coconut source)
from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import asTypeOf  #8 (line in Coconut source)
from prelude import compare  #8 (line in Coconut source)
from prelude import do  #8 (line in Coconut source)
from prelude import liftA2  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import runIO  #8 (line in Coconut source)
from prelude.Control.Arrow import first  #20 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U26_U26_U26  #20 (line in Coconut source)
from prelude.Control.Category import andThen  #21 (line in Coconut source)
from prelude.Control.Lens import both  #22 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #23 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #23 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #24 (line in Coconut source)
from prelude.Data.IORef import readIORef  #24 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #25 (line in Coconut source)
from prelude.Data.Monoid import Alt  #26 (line in Coconut source)
from prelude.Data.Monoid import Ap  #26 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #27 (line in Coconut source)
from prelude.Data.Traversable import mapAccumR  #27 (line in Coconut source)
from prelude.Data.Tree import Node  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)


xs = [3, 1, 4, 1, 5]  #32 (line in Coconut source)


def test_fold1():  #35 (line in Coconut source)
    assert L1.fold1(L1.maximum, xs) == 5 and L1.fold1(L1.minimum, xs) == 1  #36 (line in Coconut source)
    assert L1.fold1(L1.maximum - L1.minimum, xs) == 4  #37 (line in Coconut source)
    assert L1.fold1(liftA2((_coconut_comma_op), L1.head, L1.last), xs) == (3, 5)  #38 (line in Coconut source)
    assert L1.fold1(L1.nonEmpty, xs) == NonEmpty(3, [1, 4, 1, 5])  #39 (line in Coconut source)
    assert L1.fold1(L1.sconcat, ["a", "b", "c"]) == "abc"  #40 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: L1.fold1(L1.head, []))), ErrorCall)  #41 (line in Coconut source)



def test_fold1_by():  #44 (line in Coconut source)
    pairs = [(1, "a"), (0, "b"), (1, "c"), (0, "d")]  #45 (line in Coconut source)
    on_first = lambda x, y: compare(x[0], y[0])  #46 (line in Coconut source)
    assert L1.fold1(L1.maximumBy(on_first), pairs) == (1, "c")  #47 (line in Coconut source)
    assert L1.fold1(L1.minimumBy(on_first), pairs) == (0, "b")  #48 (line in Coconut source)



def test_fold1_conversions():  #51 (line in Coconut source)
    assert L1.fold1(L1.fromFold(L.sum), xs) == 14  #52 (line in Coconut source)
    assert (  #53 (line in Coconut source)
        L.fold(L1.toFold(L1.maximum), xs) == Just(5)  #54 (line in Coconut source)
        and L.fold(L1.toFold(L1.maximum), []) == nothing)  #55 (line in Coconut source)
    assert L1.fold1(L1.premap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), L1.maximum), xs) == 10  #57 (line in Coconut source)
    assert L1.fold1(L1.handles(both, L1.nonEmpty), [(1, 2), (3, 4)]) == NonEmpty(  #58 (line in Coconut source)
        1, [2, 3, 4])  #59 (line in Coconut source)
    assert L1.foldOver(both, L1.maximum, (7, 2)) == 7  #61 (line in Coconut source)
    assert (  #62 (line in Coconut source)
        L1.purely_(lambda begin, step: reduce(step, [2, 3], begin(1)), L1.fromFold(L.sum))  #63 (line in Coconut source)
        == 6)  #64 (line in Coconut source)



def test_chunks():  #68 (line in Coconut source)
    chunks = ["ab", "", "cab"]  #69 (line in Coconut source)
    assert L.fold(LT.length, chunks) == 5 and L.fold(LT.count("a"), chunks) == 2  #70 (line in Coconut source)
    assert L.fold(LT.head, chunks) == Just("a") and L.fold(LT.last, chunks) == Just("b")  #71 (line in Coconut source)
    assert (  #72 (line in Coconut source)
        L.fold(LT.index(3), chunks) == Just("a")  #73 (line in Coconut source)
        and L.fold(LT.index(9), chunks) == nothing)  #74 (line in Coconut source)
    assert (  #76 (line in Coconut source)
        L.fold(LT.findIndex((_coconut_complex_partial(_coconut.operator.eq, {1: "c"}, 2, ()))), chunks)  #77 (line in Coconut source)
        == L.fold(LT.elemIndex("c"), chunks)  #78 (line in Coconut source)
        == Just(2))  #79 (line in Coconut source)
    assert L.fold(LT.lazy, chunks) == "abcab"  #81 (line in Coconut source)
    assert LT.fold(LT.null, "") and not L.fold(LT.null, chunks)  #82 (line in Coconut source)
    assert L.fold(LT.elem("c"), chunks) and L.fold(LT.notElem("z"), chunks)  #83 (line in Coconut source)
    assert (  #84 (line in Coconut source)
        LB.fold(LB.maximum, b"abc") == Just(0x63)  #85 (line in Coconut source)
        and L.fold(LB.length, [b"ab", b"c"]) == 3)  #86 (line in Coconut source)
    assert L.fold(LB.all((_coconut_complex_partial(_coconut.operator.lt, {1: 0x64}, 2, ()))), [b"ab", b"c"]) and L.fold(  #88 (line in Coconut source)
        LB.any((_coconut_complex_partial(_coconut.operator.eq, {1: 0x63}, 2, ()))), [b"ab", b"c"])  #89 (line in Coconut source)



def test_scan():  #93 (line in Coconut source)
    assert SL.scan(SL.postscan(L.sum), xs) == [3, 4, 8, 9, 14]  #94 (line in Coconut source)
    assert SL.scan(SL.prescan(L.sum), xs) == [0, 3, 4, 8, 9]  #95 (line in Coconut source)
    assert SL.scanr(SL.postscan(L.sum), xs) == [14, 11, 10, 6, 5]  #96 (line in Coconut source)
    assert SL.scan(SL.postscan(L.sum / L.length), [1, 2, 6]) == [1, 1.5, 3]  #97 (line in Coconut source)
    assert SL.scan(SL.postscan(L.sum) - 1, xs) == [2, 3, 7, 8, 13]  #98 (line in Coconut source)
    assert SL.scan(SL.postscan(L.sum), {"a": 1, "b": 2}) == {"a": 1, "b": 3}  #99 (line in Coconut source)
    assert SL.scan(SL.postscan(L.sum), Node(1, [Node(2, []), Node(3, [])])) == Node(  #100 (line in Coconut source)
        1, [Node(3, []), Node(6, [])])  #101 (line in Coconut source)



def test_scan_arrows():  #105 (line in Coconut source)
    total = SL.postscan(L.sum)  #106 (line in Coconut source)
    assert SL.scan((andThen)(total, total), [1, 1, 1]) == [1, 3, 6]  #107 (line in Coconut source)
    assert SL.scan(first(total), [(1, "a"), (2, "b")]) == [(1, "a"), (3, "b")]  #108 (line in Coconut source)
    assert SL.scan((_coconut_op_U26_U26_U26)(total, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1, 2]) == [(1, 2), (3, 3)]  #109 (line in Coconut source)
    assert SL.scan((andThen)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), total), [1, 2]) == [2, 6]  #110 (line in Coconut source)



@runIO  #113 (line in Coconut source)
@do  #114 (line in Coconut source)
async def scan_with_log() -> IO[(_coconut.typing.Tuple[list, list])]:  #115 (line in Coconut source)
    ref = await newIORef([])  #116 (line in Coconut source)
    log = SL.arrM(lambda x: (fmap)(lambda _: x * 10, modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))))  #117 (line in Coconut source)
    total = SL.generalize(SL.postscan(L.sum))  #118 (line in Coconut source)
    ys = await SL.scanM((andThen)(log, total), [1, 2, 3])  #119 (line in Coconut source)
    return pure((ys, await readIORef(ref)))  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan_with_log)  #113 (line in Coconut source)


def test_scanM():  #123 (line in Coconut source)
    assert scan_with_log() == ([10, 30, 60], [1, 2, 3])  #124 (line in Coconut source)
    total = SL.generalize(SL.postscan(L.sum))  #125 (line in Coconut source)
    assert SL.scanM(SL.premapM(lambda x: Just(x) if x else nothing, total), [1, 2]) == Just(  #126 (line in Coconut source)
        [1, 3])  #127 (line in Coconut source)
    assert SL.scanM(SL.premapM(lambda x: Just(x) if x else nothing, total), [1, 0]) == nothing  #129 (line in Coconut source)
    assert SL.scan(SL.simplify(SL.arrM(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (Identity, 0, False)))), [1, 2]) == [2, 3]  #130 (line in Coconut source)
    assert SL.scanM(SL.hoists(_coconut_base_compose(runIdentity, (Just, 0, False)), SL.arrM(Identity)), [1,]) == Just([1,])  #131 (line in Coconut source)
    assert (asTypeOf)(SL.scanM(SL.hoists(ident, total + total), [1, 2]), Just(())) == Just(  #132 (line in Coconut source)
        [2, 6])  #133 (line in Coconut source)



def test_mapAccum_containers():  #137 (line in Coconut source)
    step = lambda acc, x: (acc + x, acc)  #138 (line in Coconut source)
    assert mapAccumL(step, 0, {"a": 1, "b": 2}) == (3, {"a": 0, "b": 1})  #139 (line in Coconut source)
    assert mapAccumR(step, 0, (1, 2, 3)) == (6, (5, 3, 0))  #140 (line in Coconut source)
    assert mapAccumL(step, 0, NonEmpty(1, [2,])) == (3, NonEmpty(0, [1,]))  #141 (line in Coconut source)
    assert mapAccumL(lambda n, c: (n + 1, c.upper()), 0, "abc") == (3, "ABC")  #142 (line in Coconut source)



def test_Ap_Alt():  #145 (line in Coconut source)
    assert Ap([10, 20]) + Ap([1, 2]) == Ap([11, 12, 21, 22])  #146 (line in Coconut source)
    assert Ap(Just(3)) * 2 - 1 == Ap(Just(5)) and -Ap(Just(1)) == Ap(Just(-1))  #147 (line in Coconut source)
    assert ((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Ap(Just(1)))) == Ap(Just(2))  #148 (line in Coconut source)
    assert sum(((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Alt([1, 2]))).getAlt) == 5  #149 (line in Coconut source)
