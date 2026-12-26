#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba9b5e8b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_selective.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Selective, Data.Either.Validation, and Witherable."""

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

from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import mempty  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import liftA2  #5 (line in Coconut source)
from prelude import traverse  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import fmap  #5 (line in Coconut source)
from prelude import sequenceA  #5 (line in Coconut source)
from prelude import foldMap  #5 (line in Coconut source)
from prelude.Control.Applicative import ZipList  #20 (line in Coconut source)
from prelude.Control.Lens import over  #21 (line in Coconut source)
from prelude.Control.Lens import review  #21 (line in Coconut source)
from prelude.Control.Lens import preview  #21 (line in Coconut source)
from prelude.Control.Monad.State import state  #22 (line in Coconut source)
from prelude.Control.Monad.State import runState  #22 (line in Coconut source)
from prelude.Control.Selective import select  #23 (line in Coconut source)
from prelude.Control.Selective import branch  #23 (line in Coconut source)
from prelude.Control.Selective import ifS  #23 (line in Coconut source)
from prelude.Control.Selective import whenS  #23 (line in Coconut source)
from prelude.Control.Selective import apS  #23 (line in Coconut source)
from prelude.Control.Selective import fromMaybeS  #23 (line in Coconut source)
from prelude.Control.Selective import anyS  #23 (line in Coconut source)
from prelude.Control.Selective import allS  #23 (line in Coconut source)
from prelude.Control.Selective import orElse  #23 (line in Coconut source)
from prelude.Control.Selective import andAlso  #23 (line in Coconut source)
from prelude.Control.Selective import foldS  #23 (line in Coconut source)
from prelude.Control.Selective import whileS  #23 (line in Coconut source)
from prelude.Control.Selective import untilRight  #23 (line in Coconut source)
from prelude.Control.Selective import matchS  #23 (line in Coconut source)
from prelude.Control.Selective import matchM  #23 (line in Coconut source)
from prelude.Control.Selective import bindS  #23 (line in Coconut source)
from prelude.Control.Selective import casesEnum  #23 (line in Coconut source)
from prelude.Control.Selective import Over  #23 (line in Coconut source)
from prelude.Control.Selective import Under  #23 (line in Coconut source)
from prelude.Control.Selective import getOver  #23 (line in Coconut source)
from prelude.Control.Selective import getUnder  #23 (line in Coconut source)
from prelude.Control.Selective import _coconut_op_U3c_U2a_U3f  #23 (line in Coconut source)
from prelude.Control.Selective import _coconut_op_U3c_U7c_U7c_U3e  #23 (line in Coconut source)
from prelude.Control.Selective import _coconut_op_U3c_U26_U26_U3e  #23 (line in Coconut source)
from prelude.Control.Selective.Free import liftSelect  #49 (line in Coconut source)
from prelude.Control.Selective.Free import runSelect  #49 (line in Coconut source)
from prelude.Control.Selective.Free import foldSelect  #49 (line in Coconut source)
from prelude.Control.Selective.Free import getEffects  #49 (line in Coconut source)
from prelude.Control.Selective.Free import getNecessaryEffects  #49 (line in Coconut source)
from prelude.Control.Selective.Free import getPure  #49 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #57 (line in Coconut source)
from prelude.Data.Either.Validation import Validation  #58 (line in Coconut source)
from prelude.Data.Either.Validation import Success  #58 (line in Coconut source)
from prelude.Data.Either.Validation import Failure  #58 (line in Coconut source)
from prelude.Data.Either.Validation import validation  #58 (line in Coconut source)
from prelude.Data.Either.Validation import validate  #58 (line in Coconut source)
from prelude.Data.Either.Validation import andThen  #58 (line in Coconut source)
from prelude.Data.Either.Validation import eitherToValidation  #58 (line in Coconut source)
from prelude.Data.Either.Validation import validationToEither  #58 (line in Coconut source)
from prelude.Data.Either.Validation import vap  #58 (line in Coconut source)
from prelude.Data.Either.Validation import ealt  #58 (line in Coconut source)
from prelude.Data.Either.Validation import _Success  #58 (line in Coconut source)
from prelude.Data.Either.Validation import _Failure  #58 (line in Coconut source)
from prelude.Data.Either.Validation import _Validation  #58 (line in Coconut source)
from prelude.Data.Sequence import Seq  #73 (line in Coconut source)
from prelude.Text.Read import readMaybe  #74 (line in Coconut source)
import prelude.Witherable as W  #75 (line in Coconut source)
from prelude.Witherable import _coconut_op_U3c_U24_U3f_U3e  #76 (line in Coconut source)
from prelude.Witherable import _coconut_op_U3c_U26_U3f_U3e  #76 (line in Coconut source)


def test_validation() -> None:  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def check(name: str, age: int) -> Validation:  #80 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)((_coconut_comma_op)  #80 (line in Coconut source)
            , validate(["no name",], bool, name), validate(["too young",], (_coconut_complex_partial(_coconut.operator.ge, {1: 18}, 2, ())), age))  #81 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str, "int": lambda: int, "Validation": lambda: Validation})  #80 (line in Coconut source)


    assert check("Ann", 20) == Success(("Ann", 20))  #84 (line in Coconut source)
    assert (check("", 20), check("", 5)) == (  #85 (line in Coconut source)
        Failure(["no name",]), Failure(["no name", "too young"]))  #86 (line in Coconut source)
    odd = lambda n: validate([n,], lambda x: x % 2 == 1, n)  #88 (line in Coconut source)
    assert (traverse(odd, [1, 2, 3, 4]), traverse(odd, [1, 3])) == (  #89 (line in Coconut source)
        Failure([2, 4]), Success([1, 3]))  #90 (line in Coconut source)
    assert sequenceA([Success(1), Success(2)]) == Success([1, 2])  #92 (line in Coconut source)
    assert (validation(len, str, Failure("abc")), validation(len, str, Success(1))) == (  #93 (line in Coconut source)
        3, "1")  #94 (line in Coconut source)
    assert (andThen)(Success(1), (lambda x: Failure([x,]))) == Failure([1,])  #96 (line in Coconut source)
    assert ((ealt)(Failure([1,]), Failure([2,])), (ealt)(Failure([1,]), Success(5))) == (  #97 (line in Coconut source)
        Failure([1, 2]), Success(5))  #98 (line in Coconut source)
    assert ((vap)(Left([1,]), Left([2,])), (vap)(Right((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Right(1))) == (  #100 (line in Coconut source)
        Left([1, 2]), Right(2))  #101 (line in Coconut source)
    assert (eitherToValidation(Left(1)), validationToEither(Success(1))) == (  #103 (line in Coconut source)
        Failure(1), Right(1))  #104 (line in Coconut source)
    assert (over(_Success, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Success(1)), preview(_Failure, Failure(1)), review(_Success, 1)) == (  #106 (line in Coconut source)
        Success(2), Just(1), Success(1))  #107 (line in Coconut source)
    assert over(_Validation, const(Left(5)), Success(1)) == Failure(5)  #109 (line in Coconut source)
    assert (bimap(len, str, Failure("ab")), bimap(len, str, Success(1))) == (  #110 (line in Coconut source)
        Failure(2), Success("1"))  #111 (line in Coconut source)
    assert (foldMap(lambda x: [x,], Success(1)), foldMap(lambda x: [x,], Failure(1)) == mempty) == (  #113 (line in Coconut source)
        [1,], True)  #114 (line in Coconut source)
    assert traverse(lambda x: [x, x + 1], Success(1)) == [Success(1), Success(2)]  #116 (line in Coconut source)
    assert Failure(9) < Success(1)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation)  #79 (line in Coconut source)


def test_selective() -> None:  #120 (line in Coconut source)
    assert (select(Just(Left(1)), Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), select(Just(Right(1)), nothing)) == (  #121 (line in Coconut source)
        Just(2), Just(1))  #122 (line in Coconut source)
    assert (select([Left(1), Right(5)], [(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))])) == [2, 10, 5]  #124 (line in Coconut source)
    assert ((_coconut_op_U3c_U2a_U3f)(Just(Left(1)), Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), apS(Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Just(1))) == (  #125 (line in Coconut source)
        Just(2), Just(2))  #126 (line in Coconut source)
    assert (branch(Just(Left(1)), Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), nothing), branch(Just(Right(1)), nothing, Just((_coconut_complex_partial(_coconut.operator.mul, {1: 7}, 2, ()))))) == (  #128 (line in Coconut source)
        Just(2), Just(7))  #129 (line in Coconut source)
    assert (ifS(Just(True), Just(1), nothing), ifS(Just(False), nothing, Just(2)), ifS(nothing, Just(1), Just(1))) == (  #131 (line in Coconut source)
        Just(1), Just(2), nothing)  #132 (line in Coconut source)
    done = []  #134 (line in Coconut source)
    note = lambda x: IO(lambda: done.append(x))  # NOQA (recording the order of effects)  #135 (line in Coconut source)
    unIO(whenS(IO(lambda: True), note(1)))  #136 (line in Coconut source)
    unIO(whenS(IO(lambda: False), note(2)))  #137 (line in Coconut source)
    assert done == [1,]  #138 (line in Coconut source)
    assert (fromMaybeS(Just(0), Just(nothing)), fromMaybeS(nothing, Just(Just(1)))) == (  #139 (line in Coconut source)
        Just(0), Just(1))  #140 (line in Coconut source)
    assert (((_coconut_op_U3c_U7c_U7c_U3e)(Just(True), nothing)), ((_coconut_op_U3c_U26_U26_U3e)(Just(False), nothing)), ((_coconut_op_U3c_U26_U26_U3e)(Just(True), Just(False)))) == (  #142 (line in Coconut source)
        Just(True), Just(False), Just(False))  #143 (line in Coconut source)
    assert (anyS(lambda x: Just(x > 1), [1, 2]), allS(lambda x: Just(x > 1), [2, 1])) == (  #145 (line in Coconut source)
        Just(True), Just(False))  #146 (line in Coconut source)
    assert (orElse(Just(Left("a")), Just(Left("b"))), orElse(Just(Right(1)), nothing)) == (  #148 (line in Coconut source)
        Just(Left("ab")), Just(Right(1)))  #149 (line in Coconut source)
    assert (andAlso(Just(Right("a")), Just(Right("b"))), andAlso(Just(Left(1)), nothing)) == (  #151 (line in Coconut source)
        Just(Right("ab")), Just(Left(1)))  #152 (line in Coconut source)
    assert foldS([Just(Right([1,])), Just(Right([2,]))]) == Just(Right([1, 2]))  #154 (line in Coconut source)
    tick = state(lambda n: (n, n + 1))  #155 (line in Coconut source)
    assert runState(whileS((fmap)((_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ())), tick)), 0) == ((), 6)  #156 (line in Coconut source)
    assert (  #157 (line in Coconut source)
        runState(untilRight((fmap)(lambda n: Left([n,]) if n < 3 else Right(n), tick)), 0)  #158 (line in Coconut source)
        == (([0, 1, 2], 3), 4))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selective)  #120 (line in Coconut source)


def test_selective_applicatives() -> None:  #163 (line in Coconut source)
    both = ifS(ZipList([True, False]), ZipList([1, 2]), ZipList([10, 20]))  #164 (line in Coconut source)
    assert list(both.getZipList) == [1, 20]  #165 (line in Coconut source)
    assert select(Success(Right(1)), Failure(["skipped",])) == Success(1)  #166 (line in Coconut source)
    assert select(Success(Left(1)), Success((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))) == Success(2)  #167 (line in Coconut source)
    shape = ifS(Failure(["no shape",]), Failure(["no radius",]), Failure(["no width",]))  #168 (line in Coconut source)
    assert shape == Failure(["no shape",])  #169 (line in Coconut source)
    assert ifS(Success(True), Failure(["no radius",]), Failure(["no width",])) == Failure(  #170 (line in Coconut source)
        ["no radius",])  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selective_applicatives)  #163 (line in Coconut source)


def test_static_analysis() -> None:  #175 (line in Coconut source)
    assert ifS(Over(["ask",]), Over(["yes",]), Over(["no",])) == Over(["ask", "yes", "no"])  #176 (line in Coconut source)
    assert ifS(Under(["ask",]), Under(["yes",]), Under(["no",])) == Under(["ask",])  #177 (line in Coconut source)
    assert (getOver(Over(1)), getUnder(Under(1))) == (1, 1)  #178 (line in Coconut source)
    assert casesEnum(bool) == [False, True]  #179 (line in Coconut source)
    assert bindS(bool, Over(["a",]), lambda x: Over([str(x),])) == Over(["a", "False", "True"])  #180 (line in Coconut source)
    assert bindS(bool, Just(True), lambda x: Just(str(x))) == Just("True")  #181 (line in Coconut source)
    assert (matchS([1, 2], Just(2), lambda x: Just(x * 10)), matchS([1,], Just(2), lambda x: Just(x))) == (  #182 (line in Coconut source)
        Just(Right(20)), Just(Left(2)))  #183 (line in Coconut source)
    assert (matchM([1, 2], Just(2), lambda x: Just(x * 10)), matchM([1,], Just(2), lambda x: Just(x))) == (  #185 (line in Coconut source)
        Just(Right(20)), Just(Left(2)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_analysis)  #175 (line in Coconut source)


def test_free() -> None:  #190 (line in Coconut source)
    program = ifS(liftSelect("sure?"), liftSelect("which?"), pure("never mind"))  #191 (line in Coconut source)
    assert (getEffects(program), getNecessaryEffects(program)) == (  #192 (line in Coconut source)
        ["sure?", "which?"], ["sure?",])  #193 (line in Coconut source)
    answers = {"sure?": True, "which?": "this"}  #195 (line in Coconut source)
    asked = []  #196 (line in Coconut source)

    @_coconut_tco  # NOQA (recording)  #198 (line in Coconut source)
    def ask(question: str) -> IO[T.Any]:  # NOQA (recording)  #198 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (asked.append(question), answers[question])[1])  # NOQA (recording)  #198 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"str": lambda: str, "IO": lambda: IO, "T": lambda: T})  # NOQA (recording)  #198 (line in Coconut source)


    assert (unIO(runSelect(ask, program)), asked) == ("this", ["sure?", "which?"])  #200 (line in Coconut source)
    assert foldSelect(lambda x: [len(x),], program) == [5, 6]  #201 (line in Coconut source)
    assert (getPure(program), getPure((select)(liftSelect("a"), liftSelect("b")))) == (  #202 (line in Coconut source)
        nothing, nothing)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free)  #190 (line in Coconut source)


def test_witherable() -> None:  #207 (line in Coconut source)
    parse = _coconut_complex_partial(readMaybe, {1: int}, 2, ())  #208 (line in Coconut source)
    assert W.mapMaybe(parse, ["1", "x", "2"]) == [1, 2]  #209 (line in Coconut source)
    assert W.mapMaybe(parse, {"a": "1", "b": "x"}) == {"a": 1}  #210 (line in Coconut source)
    assert (W.mapMaybe(parse, Just("x")), W.mapMaybe(parse, Just("1")), W.mapMaybe(parse, nothing)) == (  #211 (line in Coconut source)
        nothing, Just(1), nothing)  #212 (line in Coconut source)
    assert (W.catMaybes((Just(1), nothing)), W.catMaybes(Seq(Just(1), nothing))) == (  #214 (line in Coconut source)
        (1,), Seq(1))  #215 (line in Coconut source)
    assert ((  #217 (line in Coconut source)
            W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), Seq(1, 2)),  #219 (line in Coconut source)
            W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: "a"}, 2, ())), "abc"),  #220 (line in Coconut source)
            W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), Just(1)),  #221 (line in Coconut source)
            W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), {1, 2}))  #222 (line in Coconut source)
        == (Seq(2), "bc", nothing, {2}))  #224 (line in Coconut source)
    assert (W.drain([1, 2]), W.drain({"a": 1})) == ([], {})  #226 (line in Coconut source)
    half = lambda x: Just(Just(x // 2) if x % 2 == 0 else nothing) if x else nothing  #227 (line in Coconut source)
    assert (W.wither(half, [1, 2, 4]), W.wither(half, [1, 0]), W.wither(half, {"a": 2, "b": 1})) == (  #228 (line in Coconut source)
        Just([1, 2]), nothing, Just({"a": 1}))  #229 (line in Coconut source)
    assert W.filterA(lambda _: [True, False], [1, 2]) == [[1, 2], [1,], [2,], []]  #231 (line in Coconut source)
    assert W.filterA(lambda c: Just(c != "b"), "abc") == Just("ac")  #232 (line in Coconut source)
    assert (W.forMaybe([2,], half), W.witherMap(sum, half, [2, 4])) == (  #233 (line in Coconut source)
        Just([1,]), Just(3))  #234 (line in Coconut source)
    assert (W.ordNub((1, 2, 1)), W.ordNubOn(len, ["a", "b", "cc"])) == (  #236 (line in Coconut source)
        (1, 2), ["a", "cc"])  #237 (line in Coconut source)
    assert W.ifilter(lambda i, _: i % 2 == 0, "abc") == "ac"  #239 (line in Coconut source)
    assert (  #240 (line in Coconut source)
        W.imapMaybe(lambda key, x: Just(key * x) if x > 1 else nothing, {"a": 1, "b": 2})  #241 (line in Coconut source)
        == {"b": "bb"})  #242 (line in Coconut source)
    assert W.ifilterA(lambda i, x: Just(i < x), [0, 5]) == Just([5,])  #244 (line in Coconut source)
    assert W.iwither(lambda i, x: Just(Just((i, x))), ["a",]) == Just([(0, "a"),])  #245 (line in Coconut source)
    assert (((_coconut_op_U3c_U24_U3f_U3e)(parse, ["1", "x"])), ((_coconut_op_U3c_U26_U3f_U3e)(["1", "x"], parse))) == ([1,], [1,])  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_witherable)  #207 (line in Coconut source)
