#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd6ab77e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_validation_refined.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Validation and Refined."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.Refined.Unsafe import reallyUnsafeRefine  #68 (line in Coconut source)
from prelude.Refined.Unsafe import unsafeRefine  #68 (line in Coconut source)
from prelude.Validation import Failure  #69 (line in Coconut source)
from prelude.Validation import Success  #69 (line in Coconut source)
from prelude.Validation import Validation  #69 (line in Coconut source)
from prelude.Validation import eitherToValidation  #69 (line in Coconut source)
from prelude.Validation import failure  #69 (line in Coconut source)
from prelude.Validation import failureIf  #69 (line in Coconut source)
from prelude.Validation import failures  #69 (line in Coconut source)
from prelude.Validation import failureToMaybe  #69 (line in Coconut source)
from prelude.Validation import failureUnless  #69 (line in Coconut source)
from prelude.Validation import fromFailure  #69 (line in Coconut source)
from prelude.Validation import fromSuccess  #69 (line in Coconut source)
from prelude.Validation import isFailure  #69 (line in Coconut source)
from prelude.Validation import isSuccess  #69 (line in Coconut source)
from prelude.Validation import maybeToFailure  #69 (line in Coconut source)
from prelude.Validation import maybeToSuccess  #69 (line in Coconut source)
from prelude.Validation import partitionValidations  #69 (line in Coconut source)
from prelude.Validation import successes  #69 (line in Coconut source)
from prelude.Validation import successToMaybe  #69 (line in Coconut source)
from prelude.Validation import validateAll  #69 (line in Coconut source)
from prelude.Validation import validation  #69 (line in Coconut source)
from prelude.Validation import validationToEither  #69 (line in Coconut source)
from prelude.Validation import whenFailure  #69 (line in Coconut source)
from prelude.Validation import whenFailureM_  #69 (line in Coconut source)
from prelude.Validation import whenSuccess  #69 (line in Coconut source)
from prelude.Validation import whenSuccess_  #69 (line in Coconut source)
from prelude.Validation import whenSuccessM  #69 (line in Coconut source)

from .helpers import raised  #98 (line in Coconut source)


# Validation:


@_coconut_tco  #104 (line in Coconut source)
def password_checks(password: str) -> Validation[T.List[str], str]:  #104 (line in Coconut source)
    return _coconut_tail_call_of((validateAll))(  #105 (line in Coconut source)
        [lambda p: failureIf(len(p) < 8, "too short"),  #106 (line in Coconut source)
        lambda p: failureUnless(any(_coconut.map(str.isdigit, p)), "no digit"),  #107 (line in Coconut source)
        lambda p: failureUnless(p != p.lower(), "no capital")], password)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(password_checks)  #104 (line in Coconut source)


def test_validation() -> None:  #112 (line in Coconut source)
    assert password_checks("abc") == Failure(["too short", "no digit", "no capital"])  #113 (line in Coconut source)
    assert password_checks("Abcdefg1") == Success("Abcdefg1")  #114 (line in Coconut source)
    pair = lambda x, y: (x, y)  #115 (line in Coconut source)
    assert liftA2(pair, Success(1), Success(2)) == Success((1, 2))  #116 (line in Coconut source)
    assert liftA2(pair, failure("a"), failure("b")) == Failure(["a", "b"])  #117 (line in Coconut source)
    assert (  #118 (line in Coconut source)
        liftA2(pair, failure("a"), Success(2))  #119 (line in Coconut source)
        == Failure(["a",])  #120 (line in Coconut source)
        == liftA2(pair, Success(1), failure("a")))  #121 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Success([1,]), Success([2,])) == Success([1, 2])  #123 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(  #124 (line in Coconut source)
        Success([1,]), Failure(["a",]))  #125 (line in Coconut source)
        == Failure(["a",]) == (_coconut_op_U3c_U3e)(  #126 (line in Coconut source)
        Failure(["a",]), Success([1,])))  #127 (line in Coconut source)
    assert mconcat([Success("a"), Success("b")]) == Success("ab")  #129 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(Success([1,]), mempty)) == Success([1,])  #130 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U3e)(failure("a"), Success(1))) == Success(1) == ((_coconut_op_U3c_U7c_U3e)(Success(1), Success(2)))  #131 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U3e)(failure("a"), failure("b"))) == Failure(["a", "b"])  #132 (line in Coconut source)
    assert traverse(lambda x: failureIf(x < 0, x), [1, -2, -3]) == Failure([-2, -3])  #133 (line in Coconut source)
    assert asTypeOf(traverse(lambda x: Success(x + 1), [1, 2]), Success([])) == Success(  #134 (line in Coconut source)
        [2, 3])  #135 (line in Coconut source)
    assert (  #137 (line in Coconut source)
        (fmap)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), Success(1)) == Success(2)  #138 (line in Coconut source)
        and (fmap)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), failure("a")) == Failure(["a",]))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation)  #112 (line in Coconut source)


def test_validation_functions() -> None:  #143 (line in Coconut source)
    vs = [Success(1), Failure("a"), Success(2), Failure("b")]  #144 (line in Coconut source)
    assert (  #145 (line in Coconut source)
        failures(vs) == ["a", "b"]  #146 (line in Coconut source)
        and successes(vs) == [1, 2]  #147 (line in Coconut source)
        and partitionValidations(vs) == (["a", "b"], [1, 2]))  #148 (line in Coconut source)
    assert (  #150 (line in Coconut source)
        [isSuccess(v) for v in vs]  #151 (line in Coconut source)
        == [True, False, True, False]  #152 (line in Coconut source)
        == [not isFailure(v) for v in vs])  #153 (line in Coconut source)
    assert (  #155 (line in Coconut source)
        validation(len, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Success(1)) == 2  #156 (line in Coconut source)
        and validation(len, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Failure("abc")) == 3)  #157 (line in Coconut source)
    assert (  #159 (line in Coconut source)
        fromSuccess(0, Failure("a")) == 0  #160 (line in Coconut source)
        and fromFailure("z", Failure("a")) == "a"  #161 (line in Coconut source)
        and fromFailure("z", Success(1)) == "z")  #162 (line in Coconut source)
    assert [validationToEither(v) for v in vs[:2]] == [Right(1), Left("a")]  #164 (line in Coconut source)
    assert [eitherToValidation(e) for e in (Right(1), Left("a"))] == vs[:2]  #165 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        failureToMaybe(vs[1]) == Just("a")  #167 (line in Coconut source)
        and successToMaybe(vs[1]) == nothing  #168 (line in Coconut source)
        and successToMaybe(vs[0]) == Just(1))  #169 (line in Coconut source)
    assert (  #171 (line in Coconut source)
        maybeToFailure(1, Just("a")) == Failure("a")  #172 (line in Coconut source)
        and maybeToFailure(1, nothing) == Success(1))  #173 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        maybeToSuccess("e", Just(1)) == Success(1)  #176 (line in Coconut source)
        and maybeToSuccess("e", nothing) == Failure("e"))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation_functions)  #143 (line in Coconut source)


def test_validation_actions() -> None:  #181 (line in Coconut source)
    ref = unIO(newIORef([]))  #182 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def _coconut_lambda_0(x: object):  #183 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"object": lambda: object})  #183 (line in Coconut source)



    note = _coconut_lambda_0  #183 (line in Coconut source)
    unIO(whenSuccess_(Success(1), note))  #184 (line in Coconut source)
    unIO(asTypeOf(whenSuccess_(Failure(2), note), IO(lambda: ())))  #185 (line in Coconut source)
    unIO(whenFailureM_((asTypeOf)(pure(Failure(3)), IO(lambda: ())), note))  #186 (line in Coconut source)
    assert unIO(readIORef(ref)) == [1, 3]  #187 (line in Coconut source)
    assert whenSuccess(0, Success(1), lambda x: [x, x]) == [1, 1]  #188 (line in Coconut source)
    assert asTypeOf(whenFailure(0, Success(1), lambda x: [x,]), []) == [0,]  #189 (line in Coconut source)
    assert whenSuccessM(0, [Success(1), Failure("a"), Success(2)], lambda x: [x, -x]) == [  #190 (line in Coconut source)
        1, -1, 0, 2, -2]  #191 (line in Coconut source)


# Refined:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation_actions)  #181 (line in Coconut source)


class Palindrome(_coconut.collections.namedtuple("Palindrome", ())):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ()  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)

    @_coconut_tco  #199 (line in Coconut source)
    def __validate__(self, s: str) -> object:  #199 (line in Coconut source)
        if s == s[::-1]:  #200 (line in Coconut source)
            return success  #200 (line in Coconut source)
        return _coconut_tail_call_of(throwRefineOtherException)(self, "not one")  #200 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #199 (line in Coconut source)

def test_predicates() -> None:  #204 (line in Coconut source)
    cases = [  #205 (line in Coconut source)
        (LessThan(3), [2,], [3, 4]),  #206 (line in Coconut source)
        (GreaterThan(3), [4,], [3, 2]),  #207 (line in Coconut source)
        (From(3), [3, 4], [2,]),  #208 (line in Coconut source)
        (To(3), [3, 2], [4,]),  #209 (line in Coconut source)
        (FromTo(1, 3), [1, 3], [0, 4]),  #210 (line in Coconut source)
        (NegativeFromTo(5, 3), [-5, 3], [-6, 4]),  #211 (line in Coconut source)
        (EqualTo(3), [3,], [4,]),  #212 (line in Coconut source)
        (NotEqualTo(3), [4,], [3,]),  #213 (line in Coconut source)
        (DivisibleBy(3), [0, 6], [1,]),  #214 (line in Coconut source)
        (Odd(), [1, -1], [2,]),  #215 (line in Coconut source)
        (Even(), [0, 2], [3,]),  #216 (line in Coconut source)
        (NaN(), [float("nan"),], [1.0,]),  #217 (line in Coconut source)
        (Infinite(), [float("inf"), -float("inf")], [1.0,]),  #218 (line in Coconut source)
        (SizeLessThan(2), ["a", []], ["ab",]),  #219 (line in Coconut source)
        (SizeGreaterThan(1), ["ab",], [[1,],]),  #220 (line in Coconut source)
        (SizeEqualTo(2), ["ab", frozenset({1, 2})], ["a",]),  #221 (line in Coconut source)
        (Ascending(), [[], [1,], [1, 1, 2]], [[2, 1],]),  #222 (line in Coconut source)
        (Descending(), [[3, 3, 1],], [[1, 2],]),  #223 (line in Coconut source)
        (IdPred(), [1, "x"], []),  #224 (line in Coconut source)
        (Not(Even()), [1,], [2,]),  #225 (line in Coconut source)
        (And(Even(), GreaterThan(3)), [4,], [2, 5, 1]),  #226 (line in Coconut source)
        (Or(Even(), GreaterThan(3)), [2, 5], [1,]),  #227 (line in Coconut source)
        (Xor(Even(), GreaterThan(3)), [2, 5], [1, 4]),  #228 (line in Coconut source)
        (Palindrome(), ["", "aba"], ["ab",])]  #229 (line in Coconut source)
    assert (  #231 (line in Coconut source)
        [(p, x) for p, good, bad in cases for x in good if not reifyPredicate(p, x)]  #232 (line in Coconut source)
        == [])  #233 (line in Coconut source)
    assert [(p, x) for p, good, bad in cases for x in bad if reifyPredicate(p, x)] == []  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_predicates)  #204 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def right(e: Either[T.Any, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #238 (line in Coconut source)
    _coconut_case_match_to_0 = e  #239 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #240 (line in Coconut source)
    if TYPE_CHECKING:  #240 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #240 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #240 (line in Coconut source)
        x = _coconut.unmatched  #240 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #240 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #240 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #240 (line in Coconut source)
            _coconut_case_match_check_0 = True  #240 (line in Coconut source)
    if _coconut_case_match_check_0:  #240 (line in Coconut source)
        x = _coconut_match_set_name_x  #240 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #240 (line in Coconut source)
        return x  #240 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #241 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #241 (line in Coconut source)
            x = _coconut.unmatched  #241 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #241 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #241 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #241 (line in Coconut source)
                _coconut_case_match_check_0 = True  #241 (line in Coconut source)
        if _coconut_case_match_check_0:  #241 (line in Coconut source)
            x = _coconut_match_set_name_x  #241 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #241 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(x))  #241 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #239 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #239 (line in Coconut source)
                _coconut.match_already_handled()  #239 (line in Coconut source)
            else:  #239 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #239 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #239 (line in Coconut source)

    raise _coconut_MatchError('match e:', _coconut_case_match_to_0)  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #238 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def left(e: Either[_coconut_typevar_E_0, T.Any]) -> _coconut_typevar_E_0:  #244 (line in Coconut source)
    _coconut_case_match_to_1 = e  #245 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #246 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #246 (line in Coconut source)
        x = _coconut.unmatched  #246 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #246 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #246 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #246 (line in Coconut source)
            _coconut_case_match_check_1 = True  #246 (line in Coconut source)
    if _coconut_case_match_check_1:  #246 (line in Coconut source)
        x = _coconut_match_set_name_x  #246 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #246 (line in Coconut source)
        return x  #246 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #247 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #247 (line in Coconut source)
            x = _coconut.unmatched  #247 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #247 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #247 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #247 (line in Coconut source)
                _coconut_case_match_check_1 = True  #247 (line in Coconut source)
        if _coconut_case_match_check_1:  #247 (line in Coconut source)
            x = _coconut_match_set_name_x  #247 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #247 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(x))  #247 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #245 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #245 (line in Coconut source)
                _coconut.match_already_handled()  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #245 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #245 (line in Coconut source)

    raise _coconut_MatchError('match e:', _coconut_case_match_to_1)  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #244 (line in Coconut source)


def test_refine() -> None:  #250 (line in Coconut source)
    port = refine(FromTo(1, 65535), 8080)  #251 (line in Coconut source)
    assert (  #252 (line in Coconut source)
        port == Right(Refined(FromTo(1, 65535), 8080)) and unrefine(right(port)) == 8080)  #253 (line in Coconut source)
    assert refine_(Even(), 2) == Right(2)  #255 (line in Coconut source)
    err = left(refine(Palindrome(), "ab"))  #256 (line in Coconut source)
    assert err == RefineOtherException(Palindrome(), "not one")  #257 (line in Coconut source)
    assert (  #258 (line in Coconut source)
        displayRefineException(err)  #259 (line in Coconut source)
        == "  The predicate (Palindrome) failed with the message: not one\n")  #260 (line in Coconut source)
    tree = left(refine(And(Not(Even()), LessThan(1)), 2))  #262 (line in Coconut source)
    assert (isinstance)(tree, RefineAndException) and len(str(tree).splitlines()) == 3  #263 (line in Coconut source)
    assert "├── The predicate (Not Even) does not hold" in str(tree) and "└── " in str(  #264 (line in Coconut source)
        tree)  #265 (line in Coconut source)
    assert raised(lambda: unIO(refineThrow(Not(Even()), 2))) == RefineNotException(  #267 (line in Coconut source)
        Not(Even()))  #268 (line in Coconut source)
    assert (asTypeOf)(refineThrow(Even(), 2), nothing) == Just(Refined(Even(), 2))  #270 (line in Coconut source)
    assert (asTypeOf)(refineFail(Even(), 1), nothing) == nothing  #271 (line in Coconut source)
    assert (asTypeOf)(refineError(Even(), 1), Right(1)) == refine(Even(), 1)  #272 (line in Coconut source)
    assert [refineEither(Even(), n) for n in (1, 2)] == [  #273 (line in Coconut source)
        Left(Refined(Not(Even()), 1)), Right(Refined(Even(), 2))]  #274 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: refine(3, 3)), TypeError)  #276 (line in Coconut source)
    assert (  #277 (line in Coconut source)
        reallyUnsafeRefine(Even(), 1) == Refined(Even(), 1)  #278 (line in Coconut source)
        and unsafeRefine(Even(), 2) == Refined(Even(), 2))  #279 (line in Coconut source)
    assert raised(lambda: unsafeRefine(Even(), 1)) is not None  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refine)  #250 (line in Coconut source)


def test_weaken() -> None:  #284 (line in Coconut source)
    small = unsafeRefine(LessThan(5), 3)  #285 (line in Coconut source)
    assert weaken(LessThan(10), small) == Refined(LessThan(10), 3)  #286 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: weaken(LessThan(4), small)), TypeError)  #287 (line in Coconut source)
    both = right(strengthen(Odd(), small))  #288 (line in Coconut source)
    assert (  #289 (line in Coconut source)
        both == Refined(And(LessThan(5), Odd()), 3)  #290 (line in Coconut source)
        and strengthen(Even(), small) == refine(Even(), 3))  #291 (line in Coconut source)
    assert andLeft(both) == small and andRight(both) == Refined(Odd(), 3)  #293 (line in Coconut source)
    assert weakenAndLeft(To(5), both) == Refined(And(To(5), Odd()), 3)  #294 (line in Coconut source)
    assert leftOr(Even(), small) == Refined(Or(LessThan(5), Even()), 3)  #295 (line in Coconut source)
    assert weakenOrRight(To(9), rightOr(Even(), small)) == Refined(Or(Even(), To(9)), 3)  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weaken)  #284 (line in Coconut source)
