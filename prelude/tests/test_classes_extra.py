#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2124db35

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_classes_extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Bifunctor, Contravariant, Product/Sum, Ix, MonadZip, and friends."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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




from prelude.base.types import Just  #4 (line in Coconut source)
from prelude.base.types import nothing  #4 (line in Coconut source)
from prelude.base.types import Left  #4 (line in Coconut source)
from prelude.base.types import Right  #4 (line in Coconut source)
from prelude.base.types import LT  #4 (line in Coconut source)
from prelude.base.types import GT  #4 (line in Coconut source)
from prelude.base.types import EQ  #4 (line in Coconut source)
from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import asTypeOf  #5 (line in Coconut source)
from prelude.base.classes import mappend  #5 (line in Coconut source)
from prelude.base.classes import mempty  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude.base.foldable import toList  #7 (line in Coconut source)
from prelude.base.foldable import traverse  #7 (line in Coconut source)
from prelude.base.foldable import length  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #9 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #10 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #11 (line in Coconut source)
from prelude.Data.Bifunctor import first  #11 (line in Coconut source)
from prelude.Data.Bifunctor import second  #11 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldMap  #12 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldr  #12 (line in Coconut source)
from prelude.Data.Bifoldable import biList  #12 (line in Coconut source)
from prelude.Data.Bifoldable import bisum  #12 (line in Coconut source)
from prelude.Data.Bifoldable import bilength  #12 (line in Coconut source)
from prelude.Data.Bifoldable import biany  #12 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #13 (line in Coconut source)
from prelude.Data.Bitraversable import bisequenceA  #13 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Predicate  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Comparison  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Equivalence  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Op  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import defaultComparison  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import defaultEquivalence  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import comparisonEquivalence  #14 (line in Coconut source)
from prelude.Data.Functor.Contravariant import _coconut_op_U3e_U24_U3c  #24 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #25 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #26 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #26 (line in Coconut source)
from prelude.Data.Ix import range_  #27 (line in Coconut source)
from prelude.Data.Ix import index  #27 (line in Coconut source)
from prelude.Data.Ix import inRange  #27 (line in Coconut source)
from prelude.Data.Ix import rangeSize  #27 (line in Coconut source)
from prelude.Control.Monad.Zip import mzip  #28 (line in Coconut source)
from prelude.Control.Monad.Zip import mzipWith  #28 (line in Coconut source)
from prelude.Control.Monad.Zip import munzip  #28 (line in Coconut source)
from prelude.System.Timeout import timeout  #29 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #30 (line in Coconut source)
from prelude.Data.Unique import newUnique  #31 (line in Coconut source)
from prelude.Data.Unique import hashUnique  #31 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #32 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #33 (line in Coconut source)


def test_bifunctor() -> None:  #36 (line in Coconut source)
    assert bimap(len, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), ("ab", 1)) == (2, 2)  #37 (line in Coconut source)
    assert first(str, Left(3)) == Left("3")  #38 (line in Coconut source)
    assert second(str, Left(3)) == Left(3)  #39 (line in Coconut source)
    assert second(str, Right(3)) == Right("3")  #40 (line in Coconut source)
    assert second(str, (1, 2, 3)) == (1, 2, "3")  #41 (line in Coconut source)
    assert bimap(len, len, Const("abc")) == Const(3)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bifunctor)  #36 (line in Coconut source)


def test_bifoldable_bitraversable() -> None:  #45 (line in Coconut source)
    assert bifoldMap(str, str, (1, 2)) == "12"  #46 (line in Coconut source)
    assert bifoldr(lambda a, acc: [a,] + acc, lambda b, acc: [b * 10,] + acc, [], (1, 2)) == [  #47 (line in Coconut source)
        1, 20]  #48 (line in Coconut source)
    assert biList(Right(5)) == [5,]  #50 (line in Coconut source)
    assert bisum((3, 4)) == 7  #51 (line in Coconut source)
    assert bilength(Left(1)) == 1  #52 (line in Coconut source)
    assert biany((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), (_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), (1, 9))  #53 (line in Coconut source)
    assert bitraverse(Just, Just, (1, 2)) == Just((1, 2))  #54 (line in Coconut source)
    assert bitraverse(Just, lambda _: nothing, (1, 2)) == nothing  #55 (line in Coconut source)
    assert bisequenceA(Left([1, 2])) == [Left(1), Left(2)]  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bifoldable_bitraversable)  #45 (line in Coconut source)


def test_contravariant() -> None:  #59 (line in Coconut source)
    by_len = (_coconut_op_U3e_U24_U3c)(len, defaultComparison)  #60 (line in Coconut source)
    by_first = (_coconut_op_U3e_U24_U3c)((_coconut.operator.itemgetter((0))), defaultComparison)  #61 (line in Coconut source)
    cmp = mappend(by_len, by_first)  #62 (line in Coconut source)
    assert cmp("bb", "a") == GT()  #63 (line in Coconut source)
    assert cmp("ab", "bb") == LT()  #64 (line in Coconut source)
    assert cmp("ab", "ab") == EQ()  #65 (line in Coconut source)
    is_even = Predicate(lambda x: x % 2 == 0)  #66 (line in Coconut source)
    assert contramap(len, is_even)("ab")  #67 (line in Coconut source)
    both = mappend(is_even, Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ()))))  #68 (line in Coconut source)
    assert both(4) and not both(2)  #69 (line in Coconut source)
    same_len = contramap(len, defaultEquivalence)  #70 (line in Coconut source)
    assert same_len("ab", "cd") and not same_len("a", "cd")  #71 (line in Coconut source)
    assert comparisonEquivalence(by_len)("ab", "xy")  #72 (line in Coconut source)
    assert contramap(str, Op(len))(1234) == 4  #73 (line in Coconut source)
    assert isinstance(Comparison(lambda x, y: EQ()), Comparison)  #74 (line in Coconut source)
    assert isinstance(Equivalence((_coconut.operator.eq)), Equivalence)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_contravariant)  #59 (line in Coconut source)


def test_product_sum() -> None:  #78 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Pair([1,], Just(2))) == Pair([2,], Just(3))  #79 (line in Coconut source)
    assert list(toList(Pair([1, 2], Just(3)))) == [1, 2, 3]  #80 (line in Coconut source)
    assert traverse(Just, Pair([1,], [2,])) == Just(Pair([1,], [2,]))  #81 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), InL([1, 2])) == InL([2, 3])  #82 (line in Coconut source)
    assert list(toList(InR(Just(4)))) == [4,]  #83 (line in Coconut source)
    assert length(InR([1, 2])) == 2  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_product_sum)  #78 (line in Coconut source)


def test_ix() -> None:  #87 (line in Coconut source)
    assert range_((1, 3)) == [1, 2, 3]  #88 (line in Coconut source)
    assert range_(((0, 0), (1, 2))) == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]  #89 (line in Coconut source)
    assert index(((0, 0), (1, 2)), (1, 1)) == 4  #90 (line in Coconut source)
    assert all(  #91 (line in Coconut source)
        (index(((0, 0), (1, 2)), ix) == i for i, ix in enumerate(range_(((0, 0), (1, 2))))))  #92 (line in Coconut source)
    assert inRange(("a", "z"), "q")  #94 (line in Coconut source)
    assert not inRange((1, 5), 6)  #95 (line in Coconut source)
    assert rangeSize(((0, 0), (2, 3))) == 12  #96 (line in Coconut source)
    assert rangeSize((5, 1)) == 0  #97 (line in Coconut source)
    assert range_((False, True)) == [False, True]  #98 (line in Coconut source)
    assert range_(("a", "d")) == "abcd" or range_(("a", "d")) == ["a", "b", "c", "d"]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ix)  #87 (line in Coconut source)


def test_monad_zip() -> None:  #102 (line in Coconut source)
    assert mzip([1, 2, 3], ["a", "b"]) == [(1, "a"), (2, "b")]  #103 (line in Coconut source)
    assert mzipWith((_coconut.operator.add), Just(1), Just(2)) == Just(3)  #104 (line in Coconut source)
    assert mzip(Just(1), nothing) == nothing  #105 (line in Coconut source)
    assert munzip([(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"])  #106 (line in Coconut source)
    assert mzip(Identity(1), Identity(2)) == Identity((1, 2))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monad_zip)  #102 (line in Coconut source)


def test_timeout_unsafe_unique_proxy() -> None:  #110 (line in Coconut source)
    assert unIO(timeout(10**4, threadDelay(10**6))) == nothing  #111 (line in Coconut source)
    assert unIO(timeout(10**6, IO(lambda: 3))) == Just(3)  #112 (line in Coconut source)
    assert unIO(timeout(-1, IO(lambda: 3))) == Just(3)  #113 (line in Coconut source)
    assert unsafePerformIO(IO(lambda: 5)) == 5  #114 (line in Coconut source)
    u1 = unIO(newUnique)  #115 (line in Coconut source)
    u2 = unIO(newUnique)  #116 (line in Coconut source)
    assert u1 < u2 and u1 != u2  #117 (line in Coconut source)
    assert hashUnique(u2) > hashUnique(u1)  #118 (line in Coconut source)
    assert Proxy(int) == Proxy(str)  #119 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Proxy()) == Proxy()  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout_unsafe_unique_proxy)  #110 (line in Coconut source)


def test_fixed_width_integers() -> None:  #123 (line in Coconut source)
    from prelude.Data.Int import Int8  #124 (line in Coconut source)
    from prelude.Data.Int import Int16  #124 (line in Coconut source)
    from prelude.Data.Int import Int32  #124 (line in Coconut source)
    from prelude.Data.Int import Int64  #124 (line in Coconut source)
    from prelude.Data.Word import Word8  #125 (line in Coconut source)
    from prelude.Data.Word import Word16  #125 (line in Coconut source)
    from prelude.Data.Word import Word32  #125 (line in Coconut source)
    from prelude.Data.Word import byteSwap16  #125 (line in Coconut source)
    from prelude.base.enum import minBound  #126 (line in Coconut source)
    from prelude.base.enum import maxBound  #126 (line in Coconut source)
    from prelude.base.enum import succ  #126 (line in Coconut source)
    from prelude.base.enum import toEnum  #126 (line in Coconut source)
    from prelude.base.enum import fromEnum  #126 (line in Coconut source)
    from prelude.base.show import show  #127 (line in Coconut source)
    from prelude.Data.Bits import popCount  #128 (line in Coconut source)
    from prelude.Data.Bits import rotate  #128 (line in Coconut source)
    from prelude.Data.Bits import finiteBitSize  #128 (line in Coconut source)
    from prelude.Data.Bits import countLeadingZeros  #128 (line in Coconut source)
    from prelude.Data.Bits import complement  #128 (line in Coconut source)
    from prelude.Data.Bits import shiftL  #128 (line in Coconut source)
    assert Int8(127) + 1 == -128 and isinstance(Int8(127) + 1, Int8)  #136 (line in Coconut source)
    assert Word8(255) + 1 == 0  #137 (line in Coconut source)
    assert Word8(0) - 1 == 255  #138 (line in Coconut source)
    assert Int8(100) * 3 == 44  #139 (line in Coconut source)
    assert 1 + Int8(127) == Int8(-128)  #140 (line in Coconut source)
    assert minBound(Int16) == -32768  #141 (line in Coconut source)
    assert maxBound(Word32) == 2**32 - 1  #142 (line in Coconut source)
    assert show(Int8(-5)) == "-5"  #143 (line in Coconut source)
    assert str(Int8(3)) == "3" and repr(Int8(3)) == "Int8(3)"  #144 (line in Coconut source)
    assert popCount(Int8(-1)) == 8  #145 (line in Coconut source)
    assert rotate(Word8(0b10000001), 1) == Word8(3)  #146 (line in Coconut source)
    assert finiteBitSize(Int32(0)) == 32  #147 (line in Coconut source)
    assert countLeadingZeros(Word16(1)) == 15  #148 (line in Coconut source)
    assert complement(Word8(0)) == 255  #149 (line in Coconut source)
    assert shiftL(Int8(1), 7) == -128  #150 (line in Coconut source)
    assert toEnum(5, Int8) == Int8(5)  #151 (line in Coconut source)
    assert fromEnum(Word8(7)) == 7  #152 (line in Coconut source)
    assert byteSwap16(0x1234) == 0x3412  #153 (line in Coconut source)
    assert Int64(2)**64 == 0  #154 (line in Coconut source)
    assert -Int8(-128) == -128  #155 (line in Coconut source)
    try:  #156 (line in Coconut source)
        succ(Int8(127))  #157 (line in Coconut source)
    except OverflowError:  #158 (line in Coconut source)
        pass  #159 (line in Coconut source)
    else:  #160 (line in Coconut source)
        assert False  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fixed_width_integers)  #123 (line in Coconut source)


def test_mappend_of_placeholders():  #164 (line in Coconut source)
    both = (_coconut_op_U3c_U3e)(mempty, mempty)  #165 (line in Coconut source)
    assert ((asTypeOf)(both, "a"), (asTypeOf)(both, [1,])) == ("", [])  #166 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(both, "a") == "a" == (_coconut_op_U3c_U3e)("a", both)  #167 (line in Coconut source)
