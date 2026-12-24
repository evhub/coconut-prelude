#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46412d2a

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_validation_refined.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Validation and Refined."""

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

from prelude import Either  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import error  #5 (line in Coconut source)
from prelude import liftA2  #5 (line in Coconut source)
from prelude import mconcat  #5 (line in Coconut source)
from prelude import mempty  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import traverse  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import asTypeOf  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #5 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import newIORef  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #23 (line in Coconut source)
from prelude.Refined import And  #24 (line in Coconut source)
from prelude.Refined import Ascending  #24 (line in Coconut source)
from prelude.Refined import Descending  #24 (line in Coconut source)
from prelude.Refined import DivisibleBy  #24 (line in Coconut source)
from prelude.Refined import EqualTo  #24 (line in Coconut source)
from prelude.Refined import Even  #24 (line in Coconut source)
from prelude.Refined import From  #24 (line in Coconut source)
from prelude.Refined import FromTo  #24 (line in Coconut source)
from prelude.Refined import GreaterThan  #24 (line in Coconut source)
from prelude.Refined import IdPred  #24 (line in Coconut source)
from prelude.Refined import Infinite  #24 (line in Coconut source)
from prelude.Refined import LessThan  #24 (line in Coconut source)
from prelude.Refined import NaN  #24 (line in Coconut source)
from prelude.Refined import NegativeFromTo  #24 (line in Coconut source)
from prelude.Refined import Not  #24 (line in Coconut source)
from prelude.Refined import NotEqualTo  #24 (line in Coconut source)
from prelude.Refined import Odd  #24 (line in Coconut source)
from prelude.Refined import Or  #24 (line in Coconut source)
from prelude.Refined import RefineAndException  #24 (line in Coconut source)
from prelude.Refined import Refined  #24 (line in Coconut source)
from prelude.Refined import RefineNotException  #24 (line in Coconut source)
from prelude.Refined import RefineOtherException  #24 (line in Coconut source)
from prelude.Refined import SizeEqualTo  #24 (line in Coconut source)
from prelude.Refined import SizeGreaterThan  #24 (line in Coconut source)
from prelude.Refined import SizeLessThan  #24 (line in Coconut source)
from prelude.Refined import To  #24 (line in Coconut source)
from prelude.Refined import Xor  #24 (line in Coconut source)
from prelude.Refined import andLeft  #24 (line in Coconut source)
from prelude.Refined import andRight  #24 (line in Coconut source)
from prelude.Refined import displayRefineException  #24 (line in Coconut source)
from prelude.Refined import leftOr  #24 (line in Coconut source)
from prelude.Refined import refine  #24 (line in Coconut source)
from prelude.Refined import refine_  #24 (line in Coconut source)
from prelude.Refined import refineEither  #24 (line in Coconut source)
from prelude.Refined import refineError  #24 (line in Coconut source)
from prelude.Refined import refineFail  #24 (line in Coconut source)
from prelude.Refined import refineThrow  #24 (line in Coconut source)
from prelude.Refined import reifyPredicate  #24 (line in Coconut source)
from prelude.Refined import rightOr  #24 (line in Coconut source)
from prelude.Refined import strengthen  #24 (line in Coconut source)
from prelude.Refined import success  #24 (line in Coconut source)
from prelude.Refined import throwRefineOtherException  #24 (line in Coconut source)
from prelude.Refined import unrefine  #24 (line in Coconut source)
from prelude.Refined import weaken  #24 (line in Coconut source)
from prelude.Refined import weakenAndLeft  #24 (line in Coconut source)
from prelude.Refined import weakenOrRight  #24 (line in Coconut source)
from prelude.Refined.Unsafe import reallyUnsafeRefine  #31 (line in Coconut source)
from prelude.Refined.Unsafe import unsafeRefine  #31 (line in Coconut source)
from prelude.Validation import Failure  #32 (line in Coconut source)
from prelude.Validation import Success  #32 (line in Coconut source)
from prelude.Validation import Validation  #32 (line in Coconut source)
from prelude.Validation import eitherToValidation  #32 (line in Coconut source)
from prelude.Validation import failure  #32 (line in Coconut source)
from prelude.Validation import failureIf  #32 (line in Coconut source)
from prelude.Validation import failures  #32 (line in Coconut source)
from prelude.Validation import failureToMaybe  #32 (line in Coconut source)
from prelude.Validation import failureUnless  #32 (line in Coconut source)
from prelude.Validation import fromFailure  #32 (line in Coconut source)
from prelude.Validation import fromSuccess  #32 (line in Coconut source)
from prelude.Validation import isFailure  #32 (line in Coconut source)
from prelude.Validation import isSuccess  #32 (line in Coconut source)
from prelude.Validation import maybeToFailure  #32 (line in Coconut source)
from prelude.Validation import maybeToSuccess  #32 (line in Coconut source)
from prelude.Validation import partitionValidations  #32 (line in Coconut source)
from prelude.Validation import successes  #32 (line in Coconut source)
from prelude.Validation import successToMaybe  #32 (line in Coconut source)
from prelude.Validation import validateAll  #32 (line in Coconut source)
from prelude.Validation import validation  #32 (line in Coconut source)
from prelude.Validation import validationToEither  #32 (line in Coconut source)
from prelude.Validation import whenFailure  #32 (line in Coconut source)
from prelude.Validation import whenFailureM_  #32 (line in Coconut source)
from prelude.Validation import whenSuccess  #32 (line in Coconut source)
from prelude.Validation import whenSuccess_  #32 (line in Coconut source)
from prelude.Validation import whenSuccessM  #32 (line in Coconut source)

from .helpers import raised  #39 (line in Coconut source)


# Validation:


@_coconut_tco  #45 (line in Coconut source)
def password_checks(password: str) -> Validation[T.List[str], str]:  #45 (line in Coconut source)
    return _coconut_tail_call_of((validateAll))(  #46 (line in Coconut source)
        [lambda p: failureIf(len(p) < 8, "too short"),  #47 (line in Coconut source)
        lambda p: failureUnless(any(map(str.isdigit, p)), "no digit"),  #48 (line in Coconut source)
        lambda p: failureUnless(p != p.lower(), "no capital")], password)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(password_checks)  #45 (line in Coconut source)


def test_validation() -> None:  #53 (line in Coconut source)
    assert password_checks("abc") == Failure(["too short", "no digit", "no capital"])  #54 (line in Coconut source)
    assert password_checks("Abcdefg1") == Success("Abcdefg1")  #55 (line in Coconut source)
    pair = lambda x, y: (x, y)  #56 (line in Coconut source)
    assert liftA2(pair, Success(1), Success(2)) == Success((1, 2))  #57 (line in Coconut source)
    assert liftA2(pair, failure("a"), failure("b")) == Failure(["a", "b"])  #58 (line in Coconut source)
    assert liftA2(pair, failure("a"), Success(2)) == Failure(["a",]) == liftA2(pair, Success(1), failure("a"))  #59 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Success([1,]), Success([2,])) == Success([1, 2])  #60 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Success([1,]), Failure(["a",])) == Failure(["a",]) == (_coconut_op_U3c_U3e)(Failure(["a",]), Success([1,]))  #61 (line in Coconut source)
    assert mconcat([Success("a"), Success("b")]) == Success("ab")  #62 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(Success([1,]), mempty)) == Success([1,])  #63 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U3e)(failure("a"), Success(1))) == Success(1) == ((_coconut_op_U3c_U7c_U3e)(Success(1), Success(2)))  #64 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U3e)(failure("a"), failure("b"))) == Failure(["a", "b"])  #65 (line in Coconut source)
    assert traverse(lambda x: failureIf(x < 0, x), [1, -2, -3]) == Failure([-2, -3])  #66 (line in Coconut source)
    assert asTypeOf(traverse(lambda x: Success(x + 1), [1, 2]), Success([])) == Success([2, 3])  #67 (line in Coconut source)
    assert (fmap)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), Success(1)) == Success(2) and (fmap)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), failure("a")) == Failure(["a",])  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation)  #53 (line in Coconut source)


def test_validation_functions() -> None:  #71 (line in Coconut source)
    vs = [Success(1), Failure("a"), Success(2), Failure("b")]  #72 (line in Coconut source)
    assert failures(vs) == ["a", "b"] and successes(vs) == [1, 2] and partitionValidations(vs) == (["a", "b"], [1, 2])  #73 (line in Coconut source)
    assert [isSuccess(v) for v in vs] == [True, False, True, False] == [not isFailure(v) for v in vs]  #74 (line in Coconut source)
    assert validation(len, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Success(1)) == 2 and validation(len, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Failure("abc")) == 3  #75 (line in Coconut source)
    assert (  #76 (line in Coconut source)
        fromSuccess(0, Failure("a")) == 0  #77 (line in Coconut source)
        and fromFailure("z", Failure("a")) == "a"  #78 (line in Coconut source)
        and fromFailure("z", Success(1)) == "z")  #79 (line in Coconut source)
    assert [validationToEither(v) for v in vs[:2]] == [Right(1), Left("a")]  #81 (line in Coconut source)
    assert [eitherToValidation(e) for e in (Right(1), Left("a"))] == vs[:2]  #82 (line in Coconut source)
    assert failureToMaybe(vs[1]) == Just("a") and successToMaybe(vs[1]) == nothing and successToMaybe(vs[0]) == Just(1)  #83 (line in Coconut source)
    assert maybeToFailure(1, Just("a")) == Failure("a") and maybeToFailure(1, nothing) == Success(1)  #84 (line in Coconut source)
    assert maybeToSuccess("e", Just(1)) == Success(1) and maybeToSuccess("e", nothing) == Failure("e")  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation_functions)  #71 (line in Coconut source)


def test_validation_actions() -> None:  #88 (line in Coconut source)
    ref = unIO(newIORef([]))  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _coconut_lambda_0(x: object):  #90 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"object": lambda: object})  #90 (line in Coconut source)



    note = _coconut_lambda_0  #90 (line in Coconut source)
    unIO(whenSuccess_(Success(1), note))  #91 (line in Coconut source)
    unIO(asTypeOf(whenSuccess_(Failure(2), note), IO(lambda: ())))  #92 (line in Coconut source)
    unIO(whenFailureM_((asTypeOf)(pure(Failure(3)), IO(lambda: ())), note))  #93 (line in Coconut source)
    assert unIO(readIORef(ref)) == [1, 3]  #94 (line in Coconut source)
    assert whenSuccess(0, Success(1), lambda x: [x, x]) == [1, 1]  #95 (line in Coconut source)
    assert asTypeOf(whenFailure(0, Success(1), lambda x: [x,]), []) == [0,]  #96 (line in Coconut source)
    assert whenSuccessM(0, [Success(1), Failure("a"), Success(2)], lambda x: [x, -x]) == [1, -1, 0, 2, -2]  #97 (line in Coconut source)


# Refined:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation_actions)  #88 (line in Coconut source)


class Palindrome(_coconut.collections.namedtuple("Palindrome", ())):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

    @_coconut_tco  #104 (line in Coconut source)
    def __validate__(self, s: str) -> object:  #104 (line in Coconut source)
        if s == s[::-1]:  #104 (line in Coconut source)
            return success  #104 (line in Coconut source)
        return _coconut_tail_call_of(throwRefineOtherException)(self, "not one")  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #104 (line in Coconut source)

def test_predicates() -> None:  #107 (line in Coconut source)
    cases = [  #108 (line in Coconut source)
        (LessThan(3), [2,], [3, 4]),  #109 (line in Coconut source)
        (GreaterThan(3), [4,], [3, 2]),  #110 (line in Coconut source)
        (From(3), [3, 4], [2,]),  #111 (line in Coconut source)
        (To(3), [3, 2], [4,]),  #112 (line in Coconut source)
        (FromTo(1, 3), [1, 3], [0, 4]),  #113 (line in Coconut source)
        (NegativeFromTo(5, 3), [-5, 3], [-6, 4]),  #114 (line in Coconut source)
        (EqualTo(3), [3,], [4,]),  #115 (line in Coconut source)
        (NotEqualTo(3), [4,], [3,]),  #116 (line in Coconut source)
        (DivisibleBy(3), [0, 6], [1,]),  #117 (line in Coconut source)
        (Odd(), [1, -1], [2,]),  #118 (line in Coconut source)
        (Even(), [0, 2], [3,]),  #119 (line in Coconut source)
        (NaN(), [float("nan"),], [1.0,]),  #120 (line in Coconut source)
        (Infinite(), [float("inf"), -float("inf")], [1.0,]),  #121 (line in Coconut source)
        (SizeLessThan(2), ["a", []], ["ab",]),  #122 (line in Coconut source)
        (SizeGreaterThan(1), ["ab",], [[1,],]),  #123 (line in Coconut source)
        (SizeEqualTo(2), ["ab", frozenset({1, 2})], ["a",]),  #124 (line in Coconut source)
        (Ascending(), [[], [1,], [1, 1, 2]], [[2, 1],]),  #125 (line in Coconut source)
        (Descending(), [[3, 3, 1],], [[1, 2],]),  #126 (line in Coconut source)
        (IdPred(), [1, "x"], []),  #127 (line in Coconut source)
        (Not(Even()), [1,], [2,]),  #128 (line in Coconut source)
        (And(Even(), GreaterThan(3)), [4,], [2, 5, 1]),  #129 (line in Coconut source)
        (Or(Even(), GreaterThan(3)), [2, 5], [1,]),  #130 (line in Coconut source)
        (Xor(Even(), GreaterThan(3)), [2, 5], [1, 4]),  #131 (line in Coconut source)
        (Palindrome(), ["", "aba"], ["ab",])]  #132 (line in Coconut source)
    assert [(p, x) for p, good, bad in cases for x in good if not reifyPredicate(p, x)] == []  #134 (line in Coconut source)
    assert [(p, x) for p, good, bad in cases for x in bad if reifyPredicate(p, x)] == []  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_predicates)  #107 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def right(e: Either[T.Any, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #138 (line in Coconut source)
    _coconut_case_match_to_0 = e  #139 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #140 (line in Coconut source)
        x = _coconut_sentinel  #140 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #140 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #140 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #140 (line in Coconut source)
            _coconut_case_match_check_0 = True  #140 (line in Coconut source)
    if _coconut_case_match_check_0:  #140 (line in Coconut source)
        x = _coconut_match_set_name_x  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
        return x  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #141 (line in Coconut source)
            x = _coconut_sentinel  #141 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #141 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #141 (line in Coconut source)
                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_0:  #141 (line in Coconut source)
            x = _coconut_match_set_name_x  #141 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(x))  #141 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #139 (line in Coconut source)
                _coconut.match_already_handled()  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #139 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #139 (line in Coconut source)

    raise _coconut_MatchError('match e:', _coconut_case_match_to_0)  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #138 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def left(e: Either[_coconut_typevar_E_0, T.Any]) -> _coconut_typevar_E_0:  #144 (line in Coconut source)
    _coconut_case_match_to_1 = e  #145 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #146 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
        x = _coconut_sentinel  #146 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #146 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #146 (line in Coconut source)
            _coconut_case_match_check_1 = True  #146 (line in Coconut source)
    if _coconut_case_match_check_1:  #146 (line in Coconut source)
        x = _coconut_match_set_name_x  #146 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #146 (line in Coconut source)
        return x  #146 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #147 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
            x = _coconut_sentinel  #147 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #147 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #147 (line in Coconut source)
                _coconut_case_match_check_1 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_1:  #147 (line in Coconut source)
            x = _coconut_match_set_name_x  #147 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(x))  #147 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #145 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #145 (line in Coconut source)
                _coconut.match_already_handled()  #145 (line in Coconut source)
            else:  #145 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #145 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #145 (line in Coconut source)

    raise _coconut_MatchError('match e:', _coconut_case_match_to_1)  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #144 (line in Coconut source)


def test_refine() -> None:  #150 (line in Coconut source)
    port = refine(FromTo(1, 65535), 8080)  #151 (line in Coconut source)
    assert port == Right(Refined(FromTo(1, 65535), 8080)) and unrefine(right(port)) == 8080  #152 (line in Coconut source)
    assert refine_(Even(), 2) == Right(2)  #153 (line in Coconut source)
    err = left(refine(Palindrome(), "ab"))  #154 (line in Coconut source)
    assert err == RefineOtherException(Palindrome(), "not one")  #155 (line in Coconut source)
    assert displayRefineException(err) == "  The predicate (Palindrome) failed with the message: not one\n"  #156 (line in Coconut source)
    tree = left(refine(And(Not(Even()), LessThan(1)), 2))  #157 (line in Coconut source)
    assert (isinstance)(tree, RefineAndException) and len(str(tree).splitlines()) == 3  #158 (line in Coconut source)
    assert "├── The predicate (Not Even) does not hold" in str(tree) and "└── " in str(tree)  #159 (line in Coconut source)
    assert raised(lambda: unIO(refineThrow(Not(Even()), 2))) == RefineNotException(Not(Even()))  #160 (line in Coconut source)
    assert (asTypeOf)(refineThrow(Even(), 2), nothing) == Just(Refined(Even(), 2))  #161 (line in Coconut source)
    assert (asTypeOf)(refineFail(Even(), 1), nothing) == nothing  #162 (line in Coconut source)
    assert (asTypeOf)(refineError(Even(), 1), Right(1)) == refine(Even(), 1)  #163 (line in Coconut source)
    assert [refineEither(Even(), n) for n in (1, 2)] == [Left(Refined(Not(Even()), 1)), Right(Refined(Even(), 2))]  #164 (line in Coconut source)
    assert (isinstance)(raised(lambda: refine(3, 3)), TypeError)  #165 (line in Coconut source)
    assert reallyUnsafeRefine(Even(), 1) == Refined(Even(), 1) and unsafeRefine(Even(), 2) == Refined(Even(), 2)  #166 (line in Coconut source)
    assert raised(lambda: unsafeRefine(Even(), 1)) is not None  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refine)  #150 (line in Coconut source)


def test_weaken() -> None:  #170 (line in Coconut source)
    small = unsafeRefine(LessThan(5), 3)  #171 (line in Coconut source)
    assert weaken(LessThan(10), small) == Refined(LessThan(10), 3)  #172 (line in Coconut source)
    assert (isinstance)(raised(lambda: weaken(LessThan(4), small)), TypeError)  #173 (line in Coconut source)
    both = right(strengthen(Odd(), small))  #174 (line in Coconut source)
    assert both == Refined(And(LessThan(5), Odd()), 3) and strengthen(Even(), small) == refine(Even(), 3)  #175 (line in Coconut source)
    assert andLeft(both) == small and andRight(both) == Refined(Odd(), 3)  #176 (line in Coconut source)
    assert weakenAndLeft(To(5), both) == Refined(And(To(5), Odd()), 3)  #177 (line in Coconut source)
    assert leftOr(Even(), small) == Refined(Or(LessThan(5), Even()), 3)  #178 (line in Coconut source)
    assert weakenOrRight(To(9), rightOr(Even(), small)) == Refined(Or(Even(), To(9)), 3)  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weaken)  #170 (line in Coconut source)
