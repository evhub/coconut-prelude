#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x58df8b43

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_quickcheck_classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.QuickCheck.Classes, and of the prelude's own types with it."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.Data import DList  #8 (line in Coconut source)
import prelude.Data.Either.Validation as EV  #9 (line in Coconut source)
from prelude.Data import Heap  #10 (line in Coconut source)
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
from prelude.Control.Monad.Free import liftF  #15 (line in Coconut source)
from prelude.Control.Monad.Logic import Logic  #16 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAll  #16 (line in Coconut source)
from prelude.Control.Monad.State import runState  #17 (line in Coconut source)
from prelude.Control.Monad.State import state  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #18 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #19 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #20 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #21 (line in Coconut source)
from prelude.Data.Int import Int8  #22 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #23 (line in Coconut source)
from prelude.Data.Monoid import All  #24 (line in Coconut source)
from prelude.Data.Monoid import Any  #24 (line in Coconut source)
from prelude.Data.Monoid import First  #24 (line in Coconut source)
from prelude.Data.Monoid import Sum  #24 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #25 (line in Coconut source)
from prelude.Data.Semigroup import Max  #26 (line in Coconut source)
from prelude.Data.Semigroup import Min  #26 (line in Coconut source)
from prelude.Data.Traversable import fmapDefault  #27 (line in Coconut source)
from prelude.Data.Traversable import foldMapDefault  #27 (line in Coconut source)
from prelude.Data.These import These  #28 (line in Coconut source)
from prelude.Data.Tree import Tree  #29 (line in Coconut source)
from prelude.Data.Word import Word8  #30 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #31 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #32 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #32 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #32 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #32 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #32 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #32 (line in Coconut source)
from prelude.Test.QuickCheck.Classes import *  #33 (line in Coconut source)
from prelude.Text.Read import readMaybe  #34 (line in Coconut source)
from prelude.Validation import Validation  #35 (line in Coconut source)
from prelude.base.io import unIO  #36 (line in Coconut source)

_args = stdArgs._replace(chatty=False, maxSuccess=20)  #38 (line in Coconut source)


def _holds(*laws: Laws) -> None:  #41 (line in Coconut source)
    assertLaws(*laws, args=_args)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #41 (line in Coconut source)


def _failing(laws: Laws) -> _coconut.typing.Sequence[str]:  #45 (line in Coconut source)
    return [name for name, law in laws.lawsProperties if not isSuccess(unIO(quickCheckWithResult(_args, law)))]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #45 (line in Coconut source)


@pytest.mark.parametrize("tp", [Maybe, Tree, NonEmpty, Identity, Either[str, int]])  #49 (line in Coconut source)
@_coconut_tco  #50 (line in Coconut source)
def test_functors(tp: T.Any) -> None:  #50 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(functorLaws(tp), applicativeLaws(tp), monadLaws(tp), foldableLaws(tp), traversableLaws(tp))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functors)  #49 (line in Coconut source)


@pytest.mark.parametrize("tp", [T.List[int], Seq.Seq[int], DList.DList[int], Proxy])  #54 (line in Coconut source)
@_coconut_tco  #55 (line in Coconut source)
def test_alternatives(tp: T.Any) -> None:  #55 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(  #56 (line in Coconut source)
        functorLaws(tp), applicativeLaws(tp), monadLaws(tp), alternativeLaws(tp), foldableLaws(tp), traversableLaws(tp))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternatives)  #54 (line in Coconut source)


@pytest.mark.parametrize("tp", [T.Dict[int, int], Const[str, int]])  #61 (line in Coconut source)
@_coconut_tco  #62 (line in Coconut source)
def test_traversables(tp: T.Any) -> None:  #62 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(functorLaws(tp), foldableLaws(tp), traversableLaws(tp))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traversables)  #61 (line in Coconut source)


@pytest.mark.parametrize("tp", [Either, Validation, These])  #65 (line in Coconut source)
@_coconut_tco  #66 (line in Coconut source)
def test_bifunctors(tp: T.Any) -> None:  #66 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(bifunctorLaws(tp), bifoldableLaws(tp), bitraversableLaws(tp))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bifunctors)  #65 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def test_reverse() -> None:  #69 (line in Coconut source)
    _coconut_where_backwards_0 = _on(T.List[int], Reverse)  #71 (line in Coconut source)


    return _coconut_tail_call_of(_holds)(monadLaws(_coconut_where_backwards_0), alternativeLaws(_coconut_where_backwards_0), foldableLaws(_coconut_where_backwards_0), traversableLaws(_coconut_where_backwards_0))  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reverse)  #69 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def test_validation_alternative() -> None:  #74 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(alternativeLaws(EV.Validation[str, int]))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation_alternative)  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def test_applicatives() -> None:  #77 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(applicativeLaws(Const[str, int]), applyLaws(Const[str, int]), applicativeLaws(Validation[str, int]))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicatives)  #77 (line in Coconut source)


@pytest.mark.parametrize("tp", [str, T.List[int], Ordering, All, Any, Sum[int], T.Dict[int, str]])  #81 (line in Coconut source)
@_coconut_tco  #82 (line in Coconut source)
def test_monoids(tp: T.Any) -> None:  #82 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(eqLaws(tp), semigroupLaws(tp), monoidLaws(tp))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monoids)  #81 (line in Coconut source)


@pytest.mark.parametrize("tp", [Max[int], Min[int]])  #85 (line in Coconut source)
@_coconut_tco  #86 (line in Coconut source)
def test_semigroups(tp: T.Any) -> None:  #86 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(semigroupLaws(tp), idempotentSemigroupLaws(tp))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semigroups)  #85 (line in Coconut source)


@pytest.mark.parametrize("tp", [int, Fraction, Word8, Int8])  #89 (line in Coconut source)
@_coconut_tco  #90 (line in Coconut source)
def test_numbers(tp: T.Any) -> None:  #90 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(ordLaws(tp), numLaws(tp), semiringLaws(tp), showReadLaws(tp))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #89 (line in Coconut source)


@pytest.mark.parametrize("tp", [int, Word8, Int8])  #93 (line in Coconut source)
@_coconut_tco  #94 (line in Coconut source)
def test_integers(tp: T.Any) -> None:  #94 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(integralLaws(tp), bitsLaws(tp))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integers)  #93 (line in Coconut source)


@pytest.mark.parametrize("tp", [bool, Ordering, Word8])  #97 (line in Coconut source)
@_coconut_tco  #98 (line in Coconut source)
def test_enums(tp: T.Any) -> None:  #98 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(boundedEnumLaws(tp), showReadLaws(tp), ixLaws(tp))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enums)  #97 (line in Coconut source)


@pytest.mark.parametrize("tp", [Seq.Seq[int], DList.DList[int], Heap.Heap[int], T.List[int]])  #101 (line in Coconut source)
@_coconut_tco  #102 (line in Coconut source)
def test_lists(tp: T.Any) -> None:  #102 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(isListLaws(tp), showLaws(tp), showReadLaws(tp), semigroupMonoidLaws(tp))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #101 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def test_categories() -> None:  #105 (line in Coconut source)
    return _coconut_tail_call_of(_holds)(categoryLaws(_on(int, lambda k: (_coconut_complex_partial(_coconut.operator.add, {1: k}, 2, ()))), lambda f: f(3)), commutativeCategoryLaws(_on(int, lambda k: (_coconut_complex_partial(_coconut.operator.add, {1: k}, 2, ()))), lambda f: f(3)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_categories)  #105 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _on(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #109 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(func, resize(3, arbitrary(tp)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on)  #109 (line in Coconut source)


def test_monads_that_have_to_be_run() -> None:  #112 (line in Coconut source)
    stateful = _on(int, lambda k: state(lambda s: (s * k, s + k)))  #113 (line in Coconut source)
    _holds(functorLaws(stateful, lambda m: runState(m, 3)), applicativeLaws(stateful, lambda m: runState(m, 3)))  #114 (line in Coconut source)
    _holds(monadLaws(stateful, lambda m: runState(m, 3)))  #115 (line in Coconut source)
    logics = T.cast(T.Any, Logic)  #116 (line in Coconut source)
    searches = _on(T.List[int], lambda xs: reduce(lambda a, b: a.__alt__(b), map(logics.__pure__, xs), logics.__empty__()))  #117 (line in Coconut source)
    _holds(monadLaws(searches, observeAll), alternativeLaws(searches, observeAll))  #118 (line in Coconut source)
    partial_ = _on(T.List[Maybe[int]], MaybeT)  #119 (line in Coconut source)
    _holds(monadLaws(partial_, runMaybeT), alternativeLaws(partial_, runMaybeT))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monads_that_have_to_be_run)  #112 (line in Coconut source)


def test_parsers() -> None:  #123 (line in Coconut source)
    parsers = _on(int, lambda k: (fmap)(len, P.count(abs(k), P.char("a"))))  #124 (line in Coconut source)
    run = lambda p: show(P.parse(p, "", "aaaaa"))  #125 (line in Coconut source)
    _holds(monadLaws(parsers, run), alternativeLaws(parsers, run))  #126 (line in Coconut source)
    others = _on(int, lambda k: (fmap)(len, R.count(abs(k), R.char("a"))))  #127 (line in Coconut source)
    _holds(monadLaws(others, lambda p: list(R.readP_to_S(p, "aaaaa"))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsers)  #123 (line in Coconut source)


def test_free() -> None:  #131 (line in Coconut source)
    programs = _on(Maybe[int], lambda m: (fmap)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), liftF(m)))  #132 (line in Coconut source)
    _holds(monadLaws(programs), foldableLaws(programs), traversableLaws(programs))  #133 (line in Coconut source)
    assert liftF(Just(1)) == liftF(Just(1)) != liftF(nothing)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free)  #131 (line in Coconut source)


class Backwards(_coconut.typing.NamedTuple("Backwards", [("items", 'T.List[int]')])):  #137 (line in Coconut source)
    """A list whose instances are wrong."""  #138 (line in Coconut source)

    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('items',)  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        items: T.List[int]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Backwards:  #140 (line in Coconut source)
        return Backwards([func(x) for x in self.items][::-1])  #140 (line in Coconut source)


    def __mappend__(self, other: Backwards) -> Backwards:  #142 (line in Coconut source)
        return Backwards(other.items[1:] + self.items)  #142 (line in Coconut source)


    @staticmethod  #144 (line in Coconut source)
    def __mempty__() -> Backwards:  #145 (line in Coconut source)
        return Backwards([])  #145 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #145 (line in Coconut source)

def test_broken_laws_are_found() -> None:  #148 (line in Coconut source)
    assert _failing(functorLaws(Backwards)) == ["Identity", "Composition"]  #149 (line in Coconut source)
    assert "Left Identity" in _failing(monoidLaws(Backwards))  #150 (line in Coconut source)
    with pytest.raises(AssertionError, match="Identity"):  #151 (line in Coconut source)
        _holds(functorLaws(Backwards))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_broken_laws_are_found)  #148 (line in Coconut source)


def test_own_laws() -> None:  #155 (line in Coconut source)
    laws = Laws("Even", [("Doubles", forAll(arbitrary(int), lambda x: 2 * x % 2 == 0)),])  #156 (line in Coconut source)
    _holds(laws)  #157 (line in Coconut source)
    assert unIO(lawsCheck(laws)) == ()  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_laws)  #155 (line in Coconut source)


def test_reading_types() -> None:  #161 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Seq.Seq[(_coconut.typing.Tuple[int,  #162 (line in Coconut source)
        str])]  #165 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and T.FrozenSet[(_coconut.typing.Tuple[int, int])]  #162 (line in Coconut source)
    cases = [  #162 (line in Coconut source)
        ("fromList [2,1,2]", Seq.Seq[int], Seq.fromList([2, 1, 2])),  #163 (line in Coconut source)
        ("fromList [2,1,2]", DList.DList[int], DList.fromList([2, 1, 2])),  #164 (line in Coconut source)
        ("fromList [(1,'a')]", _coconut.Annotated['Seq.Seq[(_coconut.tuple[int, str])]', _coconut_type_expr_0], Seq.fromList([(1, "a"),])),  #165 (line in Coconut source)
        ("Just (fromList [1.5,1.5])", Maybe[Seq.Seq[float]], Just(Seq.fromList([1.5, 1.5]))),  #166 (line in Coconut source)
        ("fromList [[1],[1]]", Seq.Seq[T.List[int]], Seq.fromList([[1,], [1,]])),  #167 (line in Coconut source)
        ("fromList [(1,2),(1,3)]", _coconut.Annotated['T.FrozenSet[(_coconut.tuple[int, int])]', _coconut_type_expr_1], frozenset([(1, 2), (1, 3)])),  #168 (line in Coconut source)
        ("fromList [(1,fromList [3,3])]", T.Dict[int, Seq.Seq[int]], {1: Seq.fromList([3, 3])}),  #169 (line in Coconut source)
        ("3", Natural, Natural(3)),  #170 (line in Coconut source)
        ("255", Word8, Word8(255)),  #171 (line in Coconut source)
        ("[1,2]", T.List[Int8], [Int8(1), Int8(2)])]  #172 (line in Coconut source)
    assert [read(s, tp) for s, tp, _ in cases] == [x for _, _, x in cases]  #174 (line in Coconut source)
    assert type(read("7", Word8)) is Word8 and type(read("7", Natural)) is Natural  #175 (line in Coconut source)
    assert readMaybe("-1", Natural) == nothing  #176 (line in Coconut source)
    assert type(read("fromList [1]")) is set and type(read("Just (fromList [(1,2)])").x) is dict  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_types)  #161 (line in Coconut source)


def test_defaults_on_empty_containers() -> None:  #180 (line in Coconut source)
    assert fmapDefault((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), []) == []  #181 (line in Coconut source)
    assert fmapDefault((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), nothing) == nothing  #182 (line in Coconut source)
    assert foldMapDefault(lambda x: [x,], nothing) == mempty  #183 (line in Coconut source)
    assert asTypeOf(traverse(Just, Proxy()), nothing) == Just(Proxy())  #184 (line in Coconut source)
    assert traverse(lambda x: [x, x + 1], First(Just(1))) == [First(Just(1)), First(Just(2))]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_defaults_on_empty_containers)  #180 (line in Coconut source)


def test_random_trees_are_small() -> None:  #188 (line in Coconut source)
    import random  #189 (line in Coconut source)
    sizes = [  #190 (line in Coconut source)
        sum((1 for _ in tree)) for seed in range(20) for tree in [arbitrary(Tree[int]).run(100, random.Random(seed)),]]  #191 (line in Coconut source)
    assert max(sizes) < 2000  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_trees_are_small)  #188 (line in Coconut source)
