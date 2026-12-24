#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd941f893

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_selective.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Selective, Data.Either.Validation, and Witherable."""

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
from prelude.Control.Applicative import ZipList  #6 (line in Coconut source)
from prelude.Control.Lens import over  #7 (line in Coconut source)
from prelude.Control.Lens import review  #7 (line in Coconut source)
from prelude.Control.Lens import preview  #7 (line in Coconut source)
from prelude.Control.Monad.State import state  #8 (line in Coconut source)
from prelude.Control.Monad.State import runState  #8 (line in Coconut source)
from prelude.Control.Selective import select  #9 (line in Coconut source)
from prelude.Control.Selective import branch  #9 (line in Coconut source)
from prelude.Control.Selective import ifS  #9 (line in Coconut source)
from prelude.Control.Selective import whenS  #9 (line in Coconut source)
from prelude.Control.Selective import apS  #9 (line in Coconut source)
from prelude.Control.Selective import fromMaybeS  #9 (line in Coconut source)
from prelude.Control.Selective import anyS  #9 (line in Coconut source)
from prelude.Control.Selective import allS  #9 (line in Coconut source)
from prelude.Control.Selective import orElse  #9 (line in Coconut source)
from prelude.Control.Selective import andAlso  #9 (line in Coconut source)
from prelude.Control.Selective import foldS  #9 (line in Coconut source)
from prelude.Control.Selective import whileS  #9 (line in Coconut source)
from prelude.Control.Selective import untilRight  #9 (line in Coconut source)
from prelude.Control.Selective import matchS  #9 (line in Coconut source)
from prelude.Control.Selective import matchM  #9 (line in Coconut source)
from prelude.Control.Selective import bindS  #9 (line in Coconut source)
from prelude.Control.Selective import casesEnum  #9 (line in Coconut source)
from prelude.Control.Selective import Over  #9 (line in Coconut source)
from prelude.Control.Selective import Under  #9 (line in Coconut source)
from prelude.Control.Selective import getOver  #9 (line in Coconut source)
from prelude.Control.Selective import getUnder  #9 (line in Coconut source)
from prelude.Control.Selective import _coconut_op_U3c_U2a_U3f  #9 (line in Coconut source)
from prelude.Control.Selective import _coconut_op_U3c_U7c_U7c_U3e  #9 (line in Coconut source)
from prelude.Control.Selective import _coconut_op_U3c_U26_U26_U3e  #9 (line in Coconut source)
from prelude.Control.Selective.Free import liftSelect  #35 (line in Coconut source)
from prelude.Control.Selective.Free import runSelect  #35 (line in Coconut source)
from prelude.Control.Selective.Free import foldSelect  #35 (line in Coconut source)
from prelude.Control.Selective.Free import getEffects  #35 (line in Coconut source)
from prelude.Control.Selective.Free import getNecessaryEffects  #35 (line in Coconut source)
from prelude.Control.Selective.Free import getPure  #35 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #36 (line in Coconut source)
from prelude.Data.Either.Validation import Validation  #37 (line in Coconut source)
from prelude.Data.Either.Validation import Success  #37 (line in Coconut source)
from prelude.Data.Either.Validation import Failure  #37 (line in Coconut source)
from prelude.Data.Either.Validation import validation  #37 (line in Coconut source)
from prelude.Data.Either.Validation import validate  #37 (line in Coconut source)
from prelude.Data.Either.Validation import andThen  #37 (line in Coconut source)
from prelude.Data.Either.Validation import eitherToValidation  #37 (line in Coconut source)
from prelude.Data.Either.Validation import validationToEither  #37 (line in Coconut source)
from prelude.Data.Either.Validation import vap  #37 (line in Coconut source)
from prelude.Data.Either.Validation import ealt  #37 (line in Coconut source)
from prelude.Data.Either.Validation import _Success  #37 (line in Coconut source)
from prelude.Data.Either.Validation import _Failure  #37 (line in Coconut source)
from prelude.Data.Either.Validation import _Validation  #37 (line in Coconut source)
from prelude.Data.Sequence import Seq  #52 (line in Coconut source)
from prelude.Text.Read import readMaybe  #53 (line in Coconut source)
import prelude.Witherable as W  #54 (line in Coconut source)
from prelude.Witherable import _coconut_op_U3c_U24_U3f_U3e  #55 (line in Coconut source)
from prelude.Witherable import _coconut_op_U3c_U26_U3f_U3e  #55 (line in Coconut source)


def test_validation() -> None:  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def check(name: str, age: int) -> Validation:  #59 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)((_coconut_comma_op)  #59 (line in Coconut source)
            , validate(["no name",], bool, name), validate(["too young",], (_coconut_complex_partial(_coconut.operator.ge, {1: 18}, 2, ())), age))  #60 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str, "int": lambda: int, "Validation": lambda: Validation})  #59 (line in Coconut source)


    assert check("Ann", 20) == Success(("Ann", 20))  #62 (line in Coconut source)
    assert (check("", 20), check("", 5)) == (Failure(["no name",]), Failure(["no name", "too young"]))  #63 (line in Coconut source)
    odd = lambda n: validate([n,], lambda x: x % 2 == 1, n)  #64 (line in Coconut source)
    assert (traverse(odd, [1, 2, 3, 4]), traverse(odd, [1, 3])) == (Failure([2, 4]), Success([1, 3]))  #65 (line in Coconut source)
    assert sequenceA([Success(1), Success(2)]) == Success([1, 2])  #66 (line in Coconut source)
    assert (validation(len, str, Failure("abc")), validation(len, str, Success(1))) == (3, "1")  #67 (line in Coconut source)
    assert (andThen)(Success(1), (lambda x: Failure([x,]))) == Failure([1,])  #68 (line in Coconut source)
    assert ((ealt)(Failure([1,]), Failure([2,])), (ealt)(Failure([1,]), Success(5))) == (Failure([1, 2]), Success(5))  #69 (line in Coconut source)
    assert ((vap)(Left([1,]), Left([2,])), (vap)(Right((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Right(1))) == (Left([1, 2]), Right(2))  #70 (line in Coconut source)
    assert (eitherToValidation(Left(1)), validationToEither(Success(1))) == (Failure(1), Right(1))  #71 (line in Coconut source)
    assert (over(_Success, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Success(1)), preview(_Failure, Failure(1)), review(_Success, 1)) == (  #72 (line in Coconut source)
        Success(2), Just(1), Success(1))  #73 (line in Coconut source)
    assert over(_Validation, const(Left(5)), Success(1)) == Failure(5)  #75 (line in Coconut source)
    assert (bimap(len, str, Failure("ab")), bimap(len, str, Success(1))) == (Failure(2), Success("1"))  #76 (line in Coconut source)
    assert (foldMap(lambda x: [x,], Success(1)), foldMap(lambda x: [x,], Failure(1)) == mempty) == ([1,], True)  #77 (line in Coconut source)
    assert traverse(lambda x: [x, x + 1], Success(1)) == [Success(1), Success(2)]  #78 (line in Coconut source)
    assert Failure(9) < Success(1)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation)  #58 (line in Coconut source)


def test_selective() -> None:  #82 (line in Coconut source)
    assert (select(Just(Left(1)), Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), select(Just(Right(1)), nothing)) == (Just(2), Just(1))  #83 (line in Coconut source)
    assert (select([Left(1), Right(5)], [(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))])) == [2, 10, 5]  #84 (line in Coconut source)
    assert ((_coconut_op_U3c_U2a_U3f)(Just(Left(1)), Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), apS(Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Just(1))) == (Just(2), Just(2))  #85 (line in Coconut source)
    assert (branch(Just(Left(1)), Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), nothing), branch(Just(Right(1)), nothing, Just((_coconut_complex_partial(_coconut.operator.mul, {1: 7}, 2, ()))))) == (  #86 (line in Coconut source)
        Just(2), Just(7))  #87 (line in Coconut source)
    assert (ifS(Just(True), Just(1), nothing), ifS(Just(False), nothing, Just(2)), ifS(nothing, Just(1), Just(1))) == (  #89 (line in Coconut source)
        Just(1), Just(2), nothing)  #90 (line in Coconut source)
    done = []  #92 (line in Coconut source)
    note = lambda x: IO(lambda: done.append(x))  # NOQA (recording the order of effects)  #93 (line in Coconut source)
    unIO(whenS(IO(lambda: True), note(1)))  #94 (line in Coconut source)
    unIO(whenS(IO(lambda: False), note(2)))  #95 (line in Coconut source)
    assert done == [1,]  #96 (line in Coconut source)
    assert (fromMaybeS(Just(0), Just(nothing)), fromMaybeS(nothing, Just(Just(1)))) == (Just(0), Just(1))  #97 (line in Coconut source)
    assert (((_coconut_op_U3c_U7c_U7c_U3e)(Just(True), nothing)), ((_coconut_op_U3c_U26_U26_U3e)(Just(False), nothing)), ((_coconut_op_U3c_U26_U26_U3e)(Just(True), Just(False)))) == (  #98 (line in Coconut source)
        Just(True), Just(False), Just(False))  #99 (line in Coconut source)
    assert (anyS(lambda x: Just(x > 1), [1, 2]), allS(lambda x: Just(x > 1), [2, 1])) == (Just(True), Just(False))  #101 (line in Coconut source)
    assert (orElse(Just(Left("a")), Just(Left("b"))), orElse(Just(Right(1)), nothing)) == (  #102 (line in Coconut source)
        Just(Left("ab")), Just(Right(1)))  #103 (line in Coconut source)
    assert (andAlso(Just(Right("a")), Just(Right("b"))), andAlso(Just(Left(1)), nothing)) == (  #105 (line in Coconut source)
        Just(Right("ab")), Just(Left(1)))  #106 (line in Coconut source)
    assert foldS([Just(Right([1,])), Just(Right([2,]))]) == Just(Right([1, 2]))  #108 (line in Coconut source)
    tick = state(lambda n: (n, n + 1))  #109 (line in Coconut source)
    assert runState(whileS((fmap)((_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ())), tick)), 0) == ((), 6)  #110 (line in Coconut source)
    assert runState(untilRight((fmap)(lambda n: Left([n,]) if n < 3 else Right(n), tick)), 0) == (([0, 1, 2], 3), 4)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selective)  #82 (line in Coconut source)


def test_selective_applicatives() -> None:  #114 (line in Coconut source)
    both = ifS(ZipList([True, False]), ZipList([1, 2]), ZipList([10, 20]))  #115 (line in Coconut source)
    assert list(both.getZipList) == [1, 20]  #116 (line in Coconut source)
    assert select(Success(Right(1)), Failure(["skipped",])) == Success(1)  #117 (line in Coconut source)
    assert select(Success(Left(1)), Success((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))) == Success(2)  #118 (line in Coconut source)
    shape = ifS(Failure(["no shape",]), Failure(["no radius",]), Failure(["no width",]))  #119 (line in Coconut source)
    assert shape == Failure(["no shape",])  #120 (line in Coconut source)
    assert ifS(Success(True), Failure(["no radius",]), Failure(["no width",])) == Failure(["no radius",])  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selective_applicatives)  #114 (line in Coconut source)


def test_static_analysis() -> None:  #124 (line in Coconut source)
    assert ifS(Over(["ask",]), Over(["yes",]), Over(["no",])) == Over(["ask", "yes", "no"])  #125 (line in Coconut source)
    assert ifS(Under(["ask",]), Under(["yes",]), Under(["no",])) == Under(["ask",])  #126 (line in Coconut source)
    assert (getOver(Over(1)), getUnder(Under(1))) == (1, 1)  #127 (line in Coconut source)
    assert casesEnum(bool) == [False, True]  #128 (line in Coconut source)
    assert bindS(bool, Over(["a",]), lambda x: Over([str(x),])) == Over(["a", "False", "True"])  #129 (line in Coconut source)
    assert bindS(bool, Just(True), lambda x: Just(str(x))) == Just("True")  #130 (line in Coconut source)
    assert (matchS([1, 2], Just(2), lambda x: Just(x * 10)), matchS([1,], Just(2), lambda x: Just(x))) == (  #131 (line in Coconut source)
        Just(Right(20)), Just(Left(2)))  #132 (line in Coconut source)
    assert (matchM([1, 2], Just(2), lambda x: Just(x * 10)), matchM([1,], Just(2), lambda x: Just(x))) == (  #134 (line in Coconut source)
        Just(Right(20)), Just(Left(2)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_analysis)  #124 (line in Coconut source)


def test_free() -> None:  #139 (line in Coconut source)
    program = ifS(liftSelect("sure?"), liftSelect("which?"), pure("never mind"))  #140 (line in Coconut source)
    assert (getEffects(program), getNecessaryEffects(program)) == (["sure?", "which?"], ["sure?",])  #141 (line in Coconut source)
    answers = {"sure?": True, "which?": "this"}  #142 (line in Coconut source)
    asked = []  #143 (line in Coconut source)

    @_coconut_tco  # NOQA (recording)  #145 (line in Coconut source)
    def ask(question: str) -> IO[T.Any]:  # NOQA (recording)  #145 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (asked.append(question), answers[question])[1])  # NOQA (recording)  #145 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"str": lambda: str, "IO": lambda: IO, "T": lambda: T})  # NOQA (recording)  #145 (line in Coconut source)


    assert (unIO(runSelect(ask, program)), asked) == ("this", ["sure?", "which?"])  #147 (line in Coconut source)
    assert foldSelect(lambda x: [len(x),], program) == [5, 6]  #148 (line in Coconut source)
    assert (getPure(program), getPure((select)(liftSelect("a"), liftSelect("b")))) == (nothing, nothing)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free)  #139 (line in Coconut source)


def test_witherable() -> None:  #152 (line in Coconut source)
    parse = _coconut_complex_partial(readMaybe, {1: int}, 2, ())  #153 (line in Coconut source)
    assert W.mapMaybe(parse, ["1", "x", "2"]) == [1, 2]  #154 (line in Coconut source)
    assert W.mapMaybe(parse, {"a": "1", "b": "x"}) == {"a": 1}  #155 (line in Coconut source)
    assert (W.mapMaybe(parse, Just("x")), W.mapMaybe(parse, Just("1")), W.mapMaybe(parse, nothing)) == (  #156 (line in Coconut source)
        nothing, Just(1), nothing)  #157 (line in Coconut source)
    assert (W.catMaybes((Just(1), nothing)), W.catMaybes(Seq(Just(1), nothing))) == ((1,), Seq(1))  #159 (line in Coconut source)
    assert (  #160 (line in Coconut source)
        (W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), Seq(1, 2)), W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: "a"}, 2, ())), "abc"), W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), Just(1)), W.filter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), {1, 2}))  #161 (line in Coconut source)
        == (Seq(2), "bc", nothing, {2}))  #162 (line in Coconut source)
    assert (W.drain([1, 2]), W.drain({"a": 1})) == ([], {})  #164 (line in Coconut source)
    half = lambda x: Just(Just(x // 2) if x % 2 == 0 else nothing) if x else nothing  #165 (line in Coconut source)
    assert (W.wither(half, [1, 2, 4]), W.wither(half, [1, 0]), W.wither(half, {"a": 2, "b": 1})) == (  #166 (line in Coconut source)
        Just([1, 2]), nothing, Just({"a": 1}))  #167 (line in Coconut source)
    assert W.filterA(lambda _: [True, False], [1, 2]) == [[1, 2], [1,], [2,], []]  #169 (line in Coconut source)
    assert W.filterA(lambda c: Just(c != "b"), "abc") == Just("ac")  #170 (line in Coconut source)
    assert (W.forMaybe([2,], half), W.witherMap(sum, half, [2, 4])) == (Just([1,]), Just(3))  #171 (line in Coconut source)
    assert (W.ordNub((1, 2, 1)), W.ordNubOn(len, ["a", "b", "cc"])) == ((1, 2), ["a", "cc"])  #172 (line in Coconut source)
    assert W.ifilter(lambda i, _: i % 2 == 0, "abc") == "ac"  #173 (line in Coconut source)
    assert W.imapMaybe(lambda key, x: Just(key * x) if x > 1 else nothing, {"a": 1, "b": 2}) == {"b": "bb"}  #174 (line in Coconut source)
    assert W.ifilterA(lambda i, x: Just(i < x), [0, 5]) == Just([5,])  #175 (line in Coconut source)
    assert W.iwither(lambda i, x: Just(Just((i, x))), ["a",]) == Just([(0, "a"),])  #176 (line in Coconut source)
    assert (((_coconut_op_U3c_U24_U3f_U3e)(parse, ["1", "x"])), ((_coconut_op_U3c_U26_U3f_U3e)(["1", "x"], parse))) == ([1,], [1,])  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_witherable)  #152 (line in Coconut source)
