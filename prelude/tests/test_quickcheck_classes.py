#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12d2049b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_quickcheck_classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.QuickCheck.Classes, and of the prelude's own types with it."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

import prelude.Data.DList as DList  #8 (line in Coconut source)
import prelude.Data.Either.Validation as EV  #9 (line in Coconut source)
import prelude.Data.Heap as Heap  #10 (line in Coconut source)
import prelude.Data.Sequence as Seq  #11 (line in Coconut source)
import prelude.Text.Parsec as P  #12 (line in Coconut source)
import prelude.Text.ParserCombinators.ReadP as R  #13 (line in Coconut source)
from prelude import asTypeOf  #14 (line in Coconut source)
from prelude import fmap  #14 (line in Coconut source)
from prelude import Either  #14 (line in Coconut source)
from prelude import Just  #14 (line in Coconut source)
from prelude import Maybe  #14 (line in Coconut source)
from prelude import Ordering  #14 (line in Coconut source)
from prelude import mempty  #14 (line in Coconut source)
from prelude import nothing  #14 (line in Coconut source)
from prelude import read  #14 (line in Coconut source)
from prelude import show  #14 (line in Coconut source)
from prelude import traverse  #14 (line in Coconut source)
from prelude.Control.Monad.Free import liftF  #27 (line in Coconut source)
from prelude.Control.Monad.Logic import Logic  #28 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAll  #28 (line in Coconut source)
from prelude.Control.Monad.State import runState  #29 (line in Coconut source)
from prelude.Control.Monad.State import state  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #30 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #31 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #32 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #33 (line in Coconut source)
from prelude.Data.Int import Int8  #34 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #35 (line in Coconut source)
from prelude.Data.Map.Ordered import OMap  #36 (line in Coconut source)
from prelude.Data.Monoid import All  #37 (line in Coconut source)
from prelude.Data.Monoid import Any  #37 (line in Coconut source)
from prelude.Data.Monoid import First  #37 (line in Coconut source)
from prelude.Data.Monoid import Sum  #37 (line in Coconut source)
from prelude.Data.Poly import Poly  #38 (line in Coconut source)
from prelude.Data.Poly.Laurent import Laurent  #39 (line in Coconut source)
from prelude.Data.Poly.Multi import MultiPoly  #40 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #41 (line in Coconut source)
from prelude.Data.Semigroup import Max  #42 (line in Coconut source)
from prelude.Data.Semigroup import Min  #42 (line in Coconut source)
from prelude.Data.Traversable import fmapDefault  #43 (line in Coconut source)
from prelude.Data.Traversable import foldMapDefault  #43 (line in Coconut source)
from prelude.Data.Set.Ordered import OSet  #44 (line in Coconut source)
from prelude.Data.SortedList import SortedList  #45 (line in Coconut source)
from prelude.Data.These import These  #46 (line in Coconut source)
from prelude.Data.Tree import Tree  #47 (line in Coconut source)
from prelude.Data.Word import Word8  #48 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #49 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #50 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #50 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #50 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #50 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #50 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #50 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.QuickCheck.Classes")  #58 (line in Coconut source)
from prelude.Test.QuickCheck.Classes import *  #58 (line in Coconut source)
_coconut_star_import_0.finish()  #58 (line in Coconut source)
from prelude.Text.Read import readMaybe  #59 (line in Coconut source)
from prelude.Validation import Validation  #60 (line in Coconut source)
from prelude.base.io import unIO  #61 (line in Coconut source)

_args = stdArgs._replace(chatty=False, maxSuccess=20)  #63 (line in Coconut source)


def _holds(*laws: Laws) -> None:  #66 (line in Coconut source)
    assertLaws(*laws, args=_args)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #66 (line in Coconut source)


def _failing(laws: Laws) -> _coconut.typing.Sequence[str]:  #70 (line in Coconut source)
    return [  #71 (line in Coconut source)
        name  #72 (line in Coconut source)
        for name, law in laws.lawsProperties  #73 (line in Coconut source)
        if not isSuccess(unIO(quickCheckWithResult(_args, law)))]  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #70 (line in Coconut source)


@pytest.mark.parametrize("tp", [Maybe, Tree, NonEmpty, Identity, Either[str, int]])  #78 (line in Coconut source)
@_coconut_tco  #79 (line in Coconut source)
def test_functors(tp: T.Any) -> None:  #79 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #80 (line in Coconut source)
        functorLaws(tp),  #81 (line in Coconut source)
        applicativeLaws(tp),  #82 (line in Coconut source)
        monadLaws(tp),  #83 (line in Coconut source)
        foldableLaws(tp),  #84 (line in Coconut source)
        traversableLaws(tp))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functors)  #78 (line in Coconut source)


@pytest.mark.parametrize("tp", [T.List[int], Seq.Seq[int], DList.DList[int], Proxy])  #89 (line in Coconut source)
@_coconut_tco  #90 (line in Coconut source)
def test_alternatives(tp: T.Any) -> None:  #90 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #91 (line in Coconut source)
        functorLaws(tp),  #92 (line in Coconut source)
        applicativeLaws(tp),  #93 (line in Coconut source)
        monadLaws(tp),  #94 (line in Coconut source)
        alternativeLaws(tp),  #95 (line in Coconut source)
        foldableLaws(tp),  #96 (line in Coconut source)
        traversableLaws(tp))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternatives)  #89 (line in Coconut source)


@pytest.mark.parametrize("tp", [T.Dict[int, int], Const[str, int]])  #101 (line in Coconut source)
@_coconut_tco  #102 (line in Coconut source)
def test_traversables(tp: T.Any) -> None:  #102 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #102 (line in Coconut source)
        functorLaws(tp), foldableLaws(tp), traversableLaws(tp))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traversables)  #101 (line in Coconut source)


@pytest.mark.parametrize("tp", [Either, Validation, These])  #107 (line in Coconut source)
@_coconut_tco  #108 (line in Coconut source)
def test_bifunctors(tp: T.Any) -> None:  #108 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #108 (line in Coconut source)
        bifunctorLaws(tp), bifoldableLaws(tp), bitraversableLaws(tp))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bifunctors)  #107 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def test_reverse() -> None:  #113 (line in Coconut source)
    _coconut_where_backwards_0 = _on(T.List[int], Reverse)  #120 (line in Coconut source)


    return _coconut_tail_call_of(_holds)(  #114 (line in Coconut source)
        monadLaws(_coconut_where_backwards_0),  #115 (line in Coconut source)
        alternativeLaws(_coconut_where_backwards_0),  #116 (line in Coconut source)
        foldableLaws(_coconut_where_backwards_0),  #117 (line in Coconut source)
        traversableLaws(_coconut_where_backwards_0))  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reverse)  #113 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def test_validation_alternative() -> None:  #123 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #123 (line in Coconut source)
        alternativeLaws(EV.Validation[str, int]))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation_alternative)  #123 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def test_applicatives() -> None:  #128 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #129 (line in Coconut source)
        applicativeLaws(Const[str, int]),  #130 (line in Coconut source)
        applyLaws(Const[str, int]),  #131 (line in Coconut source)
        applicativeLaws(Validation[str, int]))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicatives)  #128 (line in Coconut source)


@pytest.mark.parametrize(  #136 (line in Coconut source)
    "tp", [str, T.List[int], Ordering, All, Any, Sum[int], T.Dict[int, str]])  #137 (line in Coconut source)
@_coconut_tco  #139 (line in Coconut source)
def test_monoids(tp: T.Any) -> None:  #139 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #139 (line in Coconut source)
        eqLaws(tp), semigroupLaws(tp), monoidLaws(tp))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monoids)  #136 (line in Coconut source)


@pytest.mark.parametrize("tp", [Max[int], Min[int]])  #144 (line in Coconut source)
@_coconut_tco  #145 (line in Coconut source)
def test_semigroups(tp: T.Any) -> None:  #145 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #145 (line in Coconut source)
        semigroupLaws(tp), idempotentSemigroupLaws(tp))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semigroups)  #144 (line in Coconut source)


@pytest.mark.parametrize("tp", [int, Fraction, Word8, Int8])  #150 (line in Coconut source)
@_coconut_tco  #151 (line in Coconut source)
def test_numbers(tp: T.Any) -> None:  #151 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #151 (line in Coconut source)
        ordLaws(tp), numLaws(tp), semiringLaws(tp), showReadLaws(tp))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #150 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def test_ordered_containers() -> None:  #156 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #156 (line in Coconut source)
        eqLaws(OMap[int, str]),  #157 (line in Coconut source)
        showReadLaws(OMap[int, str]),  #158 (line in Coconut source)
        functorLaws(OMap[int, T.Any]),  #159 (line in Coconut source)
        foldableLaws(OMap[int, T.Any]),  #160 (line in Coconut source)
        ordLaws(OSet[int]),  #161 (line in Coconut source)
        showReadLaws(OSet[int]),  #162 (line in Coconut source)
        ordLaws(SortedList[int]),  #163 (line in Coconut source)
        monoidLaws(SortedList[int]),  #164 (line in Coconut source)
        commutativeMonoidLaws(SortedList[int]))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ordered_containers)  #156 (line in Coconut source)


@pytest.mark.parametrize("tp", [Poly[int], MultiPoly[int], Laurent[int], Poly[Word8]])  #169 (line in Coconut source)
@_coconut_tco  #170 (line in Coconut source)
def test_polynomials(tp: T.Any) -> None:  #170 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #170 (line in Coconut source)
        eqLaws(tp), semiringLaws(tp), ringLaws(tp))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_polynomials)  #169 (line in Coconut source)


@pytest.mark.parametrize("tp", [Poly[int], MultiPoly[int], Laurent[int], Poly[Fraction]])  #175 (line in Coconut source)
@_coconut_tco  #176 (line in Coconut source)
def test_dividing_polynomials(tp: T.Any) -> None:  #176 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(gcdDomainLaws(tp))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dividing_polynomials)  #175 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def test_polynomials_of_a_field() -> None:  #179 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(euclideanLaws(Poly[Fraction]))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_polynomials_of_a_field)  #179 (line in Coconut source)


@pytest.mark.parametrize("tp", [int, Word8, Int8])  #182 (line in Coconut source)
@_coconut_tco  #183 (line in Coconut source)
def test_integers(tp: T.Any) -> None:  #183 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(integralLaws(tp), bitsLaws(tp))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integers)  #182 (line in Coconut source)


@pytest.mark.parametrize("tp", [bool, Ordering, Word8])  #186 (line in Coconut source)
@_coconut_tco  #187 (line in Coconut source)
def test_enums(tp: T.Any) -> None:  #187 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #187 (line in Coconut source)
        boundedEnumLaws(tp), showReadLaws(tp), ixLaws(tp))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enums)  #186 (line in Coconut source)


@pytest.mark.parametrize(  #192 (line in Coconut source)
    "tp", [Seq.Seq[int], DList.DList[int], Heap.Heap[int], T.List[int]])  #193 (line in Coconut source)
@_coconut_tco  #195 (line in Coconut source)
def test_lists(tp: T.Any) -> None:  #195 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #195 (line in Coconut source)
        isListLaws(tp), showLaws(tp), showReadLaws(tp), semigroupMonoidLaws(tp))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def test_categories() -> None:  #200 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #201 (line in Coconut source)
        categoryLaws(_on(int, lambda k: (_coconut_complex_partial(_coconut.operator.add, {1: k}, 2, ()))), lambda f: f(3)),  #202 (line in Coconut source)
        commutativeCategoryLaws(_on(int, lambda k: (_coconut_complex_partial(_coconut.operator.add, {1: k}, 2, ()))), lambda f: f(3)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_categories)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _on(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #207 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #207 (line in Coconut source)
        func,  #208 (line in Coconut source)
        resize(3, arbitrary(tp)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on)  #207 (line in Coconut source)


def test_monads_that_have_to_be_run() -> None:  #212 (line in Coconut source)
    stateful = _on(int, lambda k: state(lambda s: (s * k, s + k)))  #213 (line in Coconut source)
    _holds(  #214 (line in Coconut source)
        functorLaws(stateful, lambda m: runState(m, 3)),  #215 (line in Coconut source)
        applicativeLaws(stateful, lambda m: runState(m, 3)))  #216 (line in Coconut source)
    _holds(monadLaws(stateful, lambda m: runState(m, 3)))  #218 (line in Coconut source)
    logics = T.cast(T.Any, Logic)  #219 (line in Coconut source)
    searches = _on(  #220 (line in Coconut source)
        T.List[int],  #221 (line in Coconut source)
        lambda xs: reduce(  #222 (line in Coconut source)
            lambda a, b: a.__alt__(b), map(logics.__pure__, xs), logics.__empty__()))  #223 (line in Coconut source)
    _holds(monadLaws(searches, observeAll), alternativeLaws(searches, observeAll))  #226 (line in Coconut source)
    partial_ = _on(T.List[Maybe[int]], MaybeT)  #227 (line in Coconut source)
    _holds(monadLaws(partial_, runMaybeT), alternativeLaws(partial_, runMaybeT))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monads_that_have_to_be_run)  #212 (line in Coconut source)


def test_parsers() -> None:  #231 (line in Coconut source)
    parsers = _on(int, lambda k: (fmap)(len, P.count(abs(k), P.char("a"))))  #232 (line in Coconut source)
    run = lambda p: show(P.parse(p, "", "aaaaa"))  #233 (line in Coconut source)
    _holds(monadLaws(parsers, run), alternativeLaws(parsers, run))  #234 (line in Coconut source)
    others = _on(int, lambda k: (fmap)(len, R.count(abs(k), R.char("a"))))  #235 (line in Coconut source)
    _holds(monadLaws(others, lambda p: list(R.readP_to_S(p, "aaaaa"))))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsers)  #231 (line in Coconut source)


def test_free() -> None:  #239 (line in Coconut source)
    programs = _on(Maybe[int], lambda m: (fmap)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), liftF(m)))  #240 (line in Coconut source)
    _holds(monadLaws(programs), foldableLaws(programs), traversableLaws(programs))  #241 (line in Coconut source)
    assert liftF(Just(1)) == liftF(Just(1)) != liftF(nothing)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free)  #239 (line in Coconut source)


class Backwards(_coconut.NamedTuple("Backwards", [("items", 'T.List[int]')])):  #245 (line in Coconut source)
    """A list whose instances are wrong."""  #246 (line in Coconut source)

    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('items',)  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        items: T.List[int]  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Backwards:  #248 (line in Coconut source)
        return Backwards(  #248 (line in Coconut source)
            [func(x) for x in self.items][::-1])  #249 (line in Coconut source)


    def __mappend__(self, other: Backwards) -> Backwards:  #252 (line in Coconut source)
        return Backwards(  #252 (line in Coconut source)
            other.items[1:] + self.items)  #253 (line in Coconut source)


    @staticmethod  #256 (line in Coconut source)
    def __mempty__() -> Backwards:  #257 (line in Coconut source)
        return Backwards([])  #257 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #257 (line in Coconut source)

def test_broken_laws_are_found() -> None:  #260 (line in Coconut source)
    assert _failing(functorLaws(Backwards)) == ["Identity", "Composition"]  #261 (line in Coconut source)
    assert "Left Identity" in _failing(monoidLaws(Backwards))  #262 (line in Coconut source)
    with pytest.raises(AssertionError, match="Identity"):  #263 (line in Coconut source)
        _holds(functorLaws(Backwards))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_broken_laws_are_found)  #260 (line in Coconut source)


def test_own_laws() -> None:  #267 (line in Coconut source)
    laws = Laws("Even", [("Doubles", forAll(arbitrary(int), lambda x: 2 * x % 2 == 0)),])  #268 (line in Coconut source)
    _holds(laws)  #269 (line in Coconut source)
    assert unIO(lawsCheck(laws)) == ()  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_laws)  #267 (line in Coconut source)


def test_reading_types() -> None:  #273 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Seq.Seq[(_coconut.typing.Tuple[int,  #274 (line in Coconut source)
        str])]  #277 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and T.FrozenSet[(_coconut.typing.Tuple[int, int])]  #274 (line in Coconut source)
    cases = [  #274 (line in Coconut source)
        ("fromList [2,1,2]", Seq.Seq[int], Seq.fromList([2, 1, 2])),  #275 (line in Coconut source)
        ("fromList [2,1,2]", DList.DList[int], DList.fromList([2, 1, 2])),  #276 (line in Coconut source)
        ("fromList [(1,'a')]", _coconut.Annotated['Seq.Seq[(_coconut.tuple[int, str])]', _coconut_type_expr_0], Seq.fromList([(1, "a"),])), (  #277 (line in Coconut source)
            "Just (fromList [1.5,1.5])",  #279 (line in Coconut source)
            Maybe[Seq.Seq[float]],  #280 (line in Coconut source)
            Just(Seq.fromList([1.5, 1.5]))),  #281 (line in Coconut source)
        ("fromList [[1],[1]]", Seq.Seq[T.List[int]], Seq.fromList([[1,], [1,]])), (  #283 (line in Coconut source)
            "fromList [(1,2),(1,3)]", _coconut.Annotated['T.FrozenSet[(_coconut.tuple[int, int])]', _coconut_type_expr_1],  #285 (line in Coconut source)
            frozenset([(1, 2), (1, 3)])), (  #287 (line in Coconut source)
            "fromList [(1,fromList [3,3])]",  #290 (line in Coconut source)
            T.Dict[int, Seq.Seq[int]],  #291 (line in Coconut source)
            {1: Seq.fromList([3, 3])}),  #292 (line in Coconut source)
        ("3", Natural, Natural(3)),  #294 (line in Coconut source)
        ("255", Word8, Word8(255)),  #295 (line in Coconut source)
        ("[1,2]", T.List[Int8], [Int8(1), Int8(2)])]  #296 (line in Coconut source)
    assert [read(s, tp) for s, tp, _ in cases] == [x for _, _, x in cases]  #298 (line in Coconut source)
    assert type(read("7", Word8)) is Word8 and type(read("7", Natural)) is Natural  #299 (line in Coconut source)
    assert readMaybe("-1", Natural) == nothing  #300 (line in Coconut source)
    assert (  #301 (line in Coconut source)
        type(read("fromList [1]")) is set  #302 (line in Coconut source)
        and type(read("Just (fromList [(1,2)])").x) is dict)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_types)  #273 (line in Coconut source)


def test_defaults_on_empty_containers() -> None:  #307 (line in Coconut source)
    assert fmapDefault((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), []) == []  #308 (line in Coconut source)
    assert fmapDefault((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), nothing) == nothing  #309 (line in Coconut source)
    assert foldMapDefault(lambda x: [x,], nothing) == mempty  #310 (line in Coconut source)
    assert asTypeOf(traverse(Just, Proxy()), nothing) == Just(Proxy())  #311 (line in Coconut source)
    assert traverse(lambda x: [x, x + 1], First(Just(1))) == [First(Just(1)), First(Just(2))]  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_defaults_on_empty_containers)  #307 (line in Coconut source)


def test_random_trees_are_small() -> None:  #315 (line in Coconut source)
    import random  #316 (line in Coconut source)
    sizes = [  #317 (line in Coconut source)
        sum((1 for _ in tree))  #318 (line in Coconut source)
        for seed in range(20)  #319 (line in Coconut source)
        for tree in [arbitrary(Tree[int]).run(100, random.Random(seed)),]]  #320 (line in Coconut source)
    assert max(sizes) < 2000  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_trees_are_small)  #315 (line in Coconut source)
