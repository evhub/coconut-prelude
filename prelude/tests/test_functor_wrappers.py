#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15661b90

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_functor_wrappers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Applicative.Backwards and .Lift (Errors), Data.Functor.Reverse and .Constant, and Control.Monad.Trans.Identity."""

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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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

from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.classes import liftA2  #5 (line in Coconut source)
from prelude.base.classes import bind  #5 (line in Coconut source)
from prelude.base.classes import seqM  #5 (line in Coconut source)
from prelude.base.classes import alt  #5 (line in Coconut source)
from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.foldable import toList  #7 (line in Coconut source)
from prelude.base.foldable import traverse  #7 (line in Coconut source)
from prelude.base.foldable import foldr  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.Control.Monad.State import get  #9 (line in Coconut source)
from prelude.Control.Monad.State import put  #9 (line in Coconut source)
from prelude.Control.Monad.State import runState  #9 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #9 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #10 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #10 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #11 (line in Coconut source)
from prelude.Control.Applicative.Backwards import forwards  #11 (line in Coconut source)
from prelude.Control.Applicative.Lift import Lift  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import Pure  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import Other  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import unLift  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import mapLift  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import elimLift  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import failure  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import runErrors  #12 (line in Coconut source)
from prelude.Control.Applicative.Lift import eitherToErrors  #12 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #23 (line in Coconut source)
from prelude.Data.Functor.Reverse import getReverse  #23 (line in Coconut source)
from prelude.Data.Functor.Constant import Constant  #24 (line in Coconut source)
from prelude.Data.Functor.Constant import getConstant  #24 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import runIdentityT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import mapIdentityT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _log(x: T.Any) -> T.Any:  #30 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(tell([x,]), pure(x))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #30 (line in Coconut source)


def test_backwards_runs_effects_in_reverse() -> None:  #33 (line in Coconut source)
    fwd = traverse(_log, [1, 2, 3])  #34 (line in Coconut source)
    assert runWriter(fwd) == ([1, 2, 3], [1, 2, 3])  #35 (line in Coconut source)
    bwd = forwards(traverse(_coconut_forward_compose(_log, Backwards), [1, 2, 3]))  #36 (line in Coconut source)
    assert runWriter(bwd) == ([1, 2, 3], [3, 2, 1])  #37 (line in Coconut source)
    pair = forwards(liftA2(lambda a, b: (a, b), Backwards(_log("a")), Backwards(_log("b"))))  #38 (line in Coconut source)
    assert runWriter(pair) == (("a", "b"), ["b", "a"])  #39 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Backwards(Just(1))) == Backwards(Just(2))  #40 (line in Coconut source)
    assert list(toList(Backwards([1, 2]))) == [1, 2]  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_backwards_runs_effects_in_reverse)  #33 (line in Coconut source)


def test_reverse_folds_and_traverses_from_the_right() -> None:  #44 (line in Coconut source)
    r = Reverse([1, 2, 3])  #45 (line in Coconut source)
    assert list(toList(r)) == [3, 2, 1]  #46 (line in Coconut source)
    assert foldr(lambda x, acc: [x,] + acc, [], r) == [3, 2, 1]  #47 (line in Coconut source)
    assert runWriter(traverse(_log, r)) == (Reverse([1, 2, 3]), [3, 2, 1])  #48 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), r) == Reverse([2, 4, 6])  #49 (line in Coconut source)
    assert ((bind)(Reverse(Just(1)), (lambda x: Reverse(Just(x + 1))))) == Reverse(Just(2))  #50 (line in Coconut source)
    assert getReverse(alt(Reverse(nothing), Reverse(Just(3)))) == Just(3)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reverse_folds_and_traverses_from_the_right)  #44 (line in Coconut source)


def test_lift_and_errors() -> None:  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def check_age(n: int) -> Lift:  #55 (line in Coconut source)
        if n >= 0:  #55 (line in Coconut source)
            return _coconut_tail_call_of(pure)(n)  #55 (line in Coconut source)
        return _coconut_tail_call_of(failure)(["negative age",])  #55 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_age, None, lambda: {"int": lambda: int, "Lift": lambda: Lift})  #55 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def check_name(s: str) -> Lift:  #56 (line in Coconut source)
        if s:  #56 (line in Coconut source)
            return _coconut_tail_call_of(pure)(s)  #56 (line in Coconut source)
        return _coconut_tail_call_of(failure)(["empty name",])  #56 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_name, None, lambda: {"str": lambda: str, "Lift": lambda: Lift})  #56 (line in Coconut source)


    assert runErrors(liftA2(lambda a, b: (a, b), check_name(""), check_age(-1))) == Left(  #57 (line in Coconut source)
        ["empty name", "negative age"])  #58 (line in Coconut source)
    assert runErrors(liftA2(lambda a, b: (a, b), check_name("x"), check_age(-1))) == Left(  #60 (line in Coconut source)
        ["negative age",])  #61 (line in Coconut source)
    assert runErrors(liftA2(lambda a, b: (a, b), check_name("x"), check_age(3))) == Right(  #63 (line in Coconut source)
        ("x", 3))  #64 (line in Coconut source)
    assert runErrors(traverse(check_age, [1, -2, 3, -4])) == Left(  #66 (line in Coconut source)
        ["negative age", "negative age"])  #67 (line in Coconut source)
    assert runErrors(eitherToErrors(Left("bad"))) == Left("bad")  #69 (line in Coconut source)
    assert runErrors(eitherToErrors(Right(1))) == Right(1)  #70 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Pure(1)) == Pure(2)  #71 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Other(Just(1))) == Other(Just(2))  #72 (line in Coconut source)
    assert unLift(Other(Just(1))) == Just(1)  #73 (line in Coconut source)
    assert ((bind)(unLift(Pure(1)), (lambda x: Just(x + 1)))) == Just(2)  #74 (line in Coconut source)
    assert mapLift(lambda m: m.x if (isinstance)(m, Just) else m, Other(Just([5,]))) == Other(  #75 (line in Coconut source)
        [5,])  #76 (line in Coconut source)
    assert elimLift(lambda x: "pure", lambda fx: "other", Pure(1)) == "pure"  #78 (line in Coconut source)
    assert list(toList(Other([1, 2]))) == [1, 2]  #79 (line in Coconut source)
    assert getConstant(Constant(3)) == 3  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lift_and_errors)  #54 (line in Coconut source)


def test_identityT() -> None:  #83 (line in Coconut source)
    m = (bind)(IdentityT(get), (lambda s: (seqM)(lift(put(s + 1)), pure(s * 10))))  #84 (line in Coconut source)
    assert runState(runIdentityT(m), 4) == (40, 5)  #85 (line in Coconut source)
    assert evalState(runIdentityT(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), IdentityT(get))), 1) == 2  #86 (line in Coconut source)
    assert runIdentityT((bind)(IdentityT(Just(1)), (lambda x: IdentityT(Just(x + 1))))) == Just(  #87 (line in Coconut source)
        2)  #88 (line in Coconut source)
    assert runIdentityT(alt(IdentityT(nothing), IdentityT(Just(2)))) == Just(2)  #90 (line in Coconut source)
    assert mapIdentityT(lambda m: Identity(m.x), IdentityT(Just(3))) == IdentityT(Identity(3))  #91 (line in Coconut source)
    io = runIdentityT((bind)(IdentityT(IO(lambda: 1)), (lambda x: pure(x + 1))))  #92 (line in Coconut source)
    assert unIO(io) == 2  #93 (line in Coconut source)
    assert list(toList(IdentityT([1, 2]))) == [1, 2]  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_identityT)  #83 (line in Coconut source)
