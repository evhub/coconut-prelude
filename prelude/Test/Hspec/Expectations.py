#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x305d9572

# Compiled with Coconut version 3.4.0-post_dev16
# This file was compiled from ../../../prelude-source/Test/Hspec/Expectations.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Expectations: assertions that go between their arguments:

    fmap((.+1), Just(1)) `shouldBe` Just(2)
    readFile("name.txt") `shouldReturn` "Ada"
    ioError(userError("no")) `shouldThrow` anyIOException

Each gives an Expectation, which is an IO action that raises an HUnitFailure
if it isn't met, and so works in Test.HUnit too (and, run with unIO, in
pytest). Since Python isn't lazy, shouldThrow also takes a function to call,
as in (() => int("x")) `shouldThrow` ValueError.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev16', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
import sys as _sys  #15 (line in Coconut source)

from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.foldable import toList  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import ErrorCall  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.base.masking import _unwind  #21 (line in Coconut source)
from prelude.Control.Exception import try_  #22 (line in Coconut source)
from prelude.Data.List import isPrefixOf  #23 (line in Coconut source)
from prelude.Data.List import isSuffixOf  #23 (line in Coconut source)
from prelude.Data.List import isInfixOf  #23 (line in Coconut source)
from prelude.Data.List import deleteFirstsBy  #23 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #24 (line in Coconut source)
from prelude.GHC.Stack import _is_runtime  #24 (line in Coconut source)
from prelude.GHC.Stack import _location  #24 (line in Coconut source)
from prelude.Test.HUnit import HUnitFailure  #25 (line in Coconut source)
from prelude.Test.HUnit import Reason  #25 (line in Coconut source)
from prelude.Test.HUnit import ExpectedButGot  #25 (line in Coconut source)
from prelude.Test.HUnit import _raise  #25 (line in Coconut source)
from prelude.Test.HUnit import _shown  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    Expectation: _coconut.typing.TypeAlias = 'IO[Unit]'  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Expectation = _coconut_type_alias('Expectation', 'IO[Unit]', _coconut.globals())  #28 (line in Coconut source)



@_coconut_tco  #31 (line in Coconut source)
def _call_site() -> Maybe[SrcLoc]:  #31 (line in Coconut source)
    """
    Where Test.Hspec (or the like) was called from, if that's not in the prelude (which it
    is if the function that called it was optimized away as a tail call).
    """  #35 (line in Coconut source)
    frame = next((f for f in unfold(_unwind, _sys._getframe(1)) if not _is_runtime(f) and not f.f_globals.get("__name__", "").startswith("prelude.Test.")), None)  #36 (line in Coconut source)
    if frame is None or _is_library(frame.f_globals.get("__name__", "")):  #43 (line in Coconut source)
        return nothing  #43 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_location(frame, frame.f_lineno))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_site)  #31 (line in Coconut source)


def _is_library(module: str) -> bool:  #48 (line in Coconut source)
    return module.startswith("prelude.") and not module.startswith("prelude.tests.")  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_library)  #48 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _failure(msg: str, location: Maybe[SrcLoc]) -> IO[T.Any]:  #52 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _raise(HUnitFailure(Reason(msg), location)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def expectationFailure(msg: str) -> IO[T.Any]:  #55 (line in Coconut source)
    """
    expectationFailure :: HasCallStack => String -> Expectation
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(_failure)(msg, _call_site())  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectationFailure)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _expect_true(msg: _coconut.typing.Callable[[], str], cond: T.Any) -> Expectation:  #62 (line in Coconut source)
    if cond:  #63 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #63 (line in Coconut source)
    return _coconut_tail_call_of(expectationFailure)(msg())  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect_true)  #62 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _compare_with(holds: T.Any, problem: str, actual: T.Any, expected: T.Any) -> Expectation:  #66 (line in Coconut source)
    return _coconut_tail_call_of(_expect_true)(lambda: "{_coconut_format_0} {_coconut_format_1} {_coconut_format_2}".format(_coconut_format_0=(_shown(actual)), _coconut_format_1=(problem), _coconut_format_2=(_shown(expected))), holds)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compare_with)  #66 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def shouldBe(actual: T.Any, expected: T.Any) -> Expectation:  #70 (line in Coconut source)
    """
    shouldBe :: (HasCallStack, Show a, Eq a) => a -> a -> Expectation
    """  #73 (line in Coconut source)
    if actual == expected:  #74 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #74 (line in Coconut source)
    return _coconut_tail_call_of(_not_equal)(_shown(expected), _shown(actual), _call_site())  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldBe)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _not_equal(expected: str, actual: str, location: Maybe[SrcLoc]) -> Expectation:  #77 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _raise(HUnitFailure(ExpectedButGot(nothing, expected, actual), location)))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_equal)  #77 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def shouldSatisfy(x: _coconut_typevar_A_0, pred: _coconut.typing.Callable[[_coconut_typevar_A_0], bool]) -> Expectation:  #81 (line in Coconut source)
    """
    shouldSatisfy :: (HasCallStack, Show a) => a -> (a -> Bool) -> Expectation
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_expect_true)(lambda: "predicate failed on: " + _shown(x), pred(x))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldSatisfy)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def shouldStartWith(xs: T.Any, prefix: T.Any) -> Expectation:  #88 (line in Coconut source)
    """
    shouldStartWith :: (HasCallStack, Show a, Eq a) => [a] -> [a] -> Expectation
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_compare_with)(isPrefixOf(prefix, xs), "does not start with", xs, prefix)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldStartWith)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def shouldEndWith(xs: T.Any, suffix: T.Any) -> Expectation:  #95 (line in Coconut source)
    """
    shouldEndWith :: (HasCallStack, Show a, Eq a) => [a] -> [a] -> Expectation
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(_compare_with)(isSuffixOf(suffix, xs), "does not end with", xs, suffix)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldEndWith)  #95 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def _contains(xs: T.Any, part: T.Any) -> bool:  #102 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('0 xs, part', {"xs": 'T.Any', "part": 'T.Any', "return": 'bool'})  #103 (line in Coconut source)
    def _contains(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #102 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_sentinel  #104 (line in Coconut source)
                xs = _coconut_sentinel  #104 (line in Coconut source)
                part = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #104 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (str, bytes)):  #104 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #104 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_1  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #104 (line in Coconut source)
                part = _coconut_match_set_name_part  #104 (line in Coconut source)

                return part in xs  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_sentinel  #105 (line in Coconut source)
                xs = _coconut_sentinel  #105 (line in Coconut source)
                part = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #105 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #105 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_2  #105 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_3  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #105 (line in Coconut source)
                part = _coconut_match_set_name_part  #105 (line in Coconut source)

                return _coconut_tail_call_of(isInfixOf)(part, xs)  #105 (line in Coconut source)



        if _coconut_match_check_0 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _contains:', _coconut_match_args)  #102 (line in Coconut source)




@_coconut_tco  #108 (line in Coconut source)
def shouldContain(xs: T.Any, part: T.Any) -> Expectation:  #108 (line in Coconut source)
    """
    shouldContain :: (HasCallStack, Show a, Eq a) => [a] -> [a] -> Expectation
    -- part is somewhere in xs, as in "abcd" `shouldContain` "bc"
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_compare_with)((_contains)(xs, part), "does not contain", xs, part)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldContain)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def shouldMatchList(xs: T.Any, ys: T.Any) -> Expectation:  #116 (line in Coconut source)
    """
    shouldMatchList :: (HasCallStack, Show a, Eq a) => [a] -> [a] -> Expectation
    -- xs has the same elements as ys, in any order
    """  #120 (line in Coconut source)
    actual = list(toList(xs))  #121 (line in Coconut source)
    expected = list(toList(ys))  #122 (line in Coconut source)
    extra = deleteFirstsBy((_coconut.operator.eq), actual, expected)  #123 (line in Coconut source)
    missing = deleteFirstsBy((_coconut.operator.eq), expected, actual)  #124 (line in Coconut source)
    lines = [("expected elements: ", expected), ("actual elements:   ", actual)] + [(name, items) for name, items in [("missing elements:  ", missing), ("extra elements:    ", extra)] if items]  #125 (line in Coconut source)
    return _coconut_tail_call_of(_expect_true)(lambda: "\n".join(["Actual list is not a permutation of expected list!",] + ["  {_coconut_format_0}{_coconut_format_1}".format(_coconut_format_0=(name), _coconut_format_1=(_shown(items))) for name, items in lines]), not extra and not missing)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldMatchList)  #116 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def shouldReturn(action: IO[_coconut_typevar_A_1], expected: _coconut_typevar_A_1) -> Expectation:  #140 (line in Coconut source)
    """
    shouldReturn :: (HasCallStack, Show a, Eq a) => IO a -> a -> Expectation
    """  #143 (line in Coconut source)
    location = _call_site()  #144 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action, (lambda x: (_at)(location, shouldBe(x, expected))))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldReturn)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def shouldNotBe(actual: T.Any, unexpected: T.Any) -> Expectation:  #148 (line in Coconut source)
    """
    shouldNotBe :: (HasCallStack, Show a, Eq a) => a -> a -> Expectation
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_expect_true)(lambda: "not expected: " + _shown(actual), actual != unexpected)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldNotBe)  #148 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def shouldNotSatisfy(x: _coconut_typevar_A_2, pred: _coconut.typing.Callable[[_coconut_typevar_A_2], bool]) -> Expectation:  #155 (line in Coconut source)
    """
    shouldNotSatisfy :: (HasCallStack, Show a) => a -> (a -> Bool) -> Expectation
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_expect_true)(lambda: "predicate succeeded on: " + _shown(x), not pred(x))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldNotSatisfy)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def shouldNotContain(xs: T.Any, part: T.Any) -> Expectation:  #162 (line in Coconut source)
    """
    shouldNotContain :: (HasCallStack, Show a, Eq a) => [a] -> [a] -> Expectation
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_compare_with)(not (_contains)(xs, part), "does contain", xs, part)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldNotContain)  #162 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def shouldNotReturn(action: IO[_coconut_typevar_A_3], unexpected: _coconut_typevar_A_3) -> Expectation:  #169 (line in Coconut source)
    """
    shouldNotReturn :: (HasCallStack, Show a, Eq a) => IO a -> a -> Expectation
    """  #172 (line in Coconut source)
    location = _call_site()  #173 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action, (lambda x: (_at)(location, shouldNotBe(x, unexpected))))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldNotReturn)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _at(location: Maybe[SrcLoc], expectation: Expectation) -> Expectation:  #177 (line in Coconut source)
    """expectation, failing at location (since an IO action runs away from where it was written)."""  #178 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(expectation, HUnitFailure), (lambda result: IO(lambda: _raise(HUnitFailure(result.x.reason, location))) if (isinstance)(result, Left) else pure(())))  #179 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #177 (line in Coconut source)


class Selector(_coconut.typing.NamedTuple("Selector", [("exceptionType", 'type'), ("matches", '_coconut.typing.Callable[[T.Any], bool]')])):  #187 (line in Coconut source)
    """
    type Selector a = a -> Bool
    -- which exceptions an action should throw: ones of a type (which
    --  Haskell gets from the type of the function) that a predicate holds for
    """  #192 (line in Coconut source)


#: anyException :: Selector SomeException
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('exceptionType', 'matches')  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        exceptionType: type  #187 (line in Coconut source)
        matches: _coconut.typing.Callable[[T.Any], bool]  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exceptionType, matches,) = _coconut.data_field_getters(2)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exceptionType', 'matches'))  #187 (line in Coconut source)

anyException = Selector(Exception, const(True))  #196 (line in Coconut source)

#: anyErrorCall :: Selector ErrorCall
anyErrorCall = Selector(ErrorCall, const(True))  #199 (line in Coconut source)

#: anyIOException :: Selector IOException
anyIOException = Selector(OSError, const(True))  #202 (line in Coconut source)

#: anyArithException :: Selector ArithException
anyArithException = Selector(ArithmeticError, const(True))  #205 (line in Coconut source)


def errorCall(msg: str) -> Selector:  #208 (line in Coconut source)
    """
    errorCall :: String -> Selector ErrorCall
    """  #211 (line in Coconut source)
    return Selector(ErrorCall, lambda exc: str(exc) == msg)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorCall)  #208 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    def _selector(p: T.Any) -> Selector:  #215 (line in Coconut source)
        """What shouldThrow's second argument selects."""  #215 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'Selector'})  #215 (line in Coconut source)
    def _selector(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """What shouldThrow's second argument selects."""  #215 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #215 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #215 (line in Coconut source)
        if not _coconut_match_check_1:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #218 (line in Coconut source)
                p = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #218 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Selector):  #218 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_4  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)
                p = _coconut_match_set_name_p  #218 (line in Coconut source)

                return p  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #219 (line in Coconut source)
                p = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #219 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, type):  #219 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_5  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                p = _coconut_match_set_name_p  #219 (line in Coconut source)

                return Selector(p, const(True))  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #220 (line in Coconut source)
                p = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #220 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, BaseException):  #220 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_6  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                p = _coconut_match_set_name_p  #220 (line in Coconut source)

                return Selector(type(p), lambda exc: exc.args == p.args)  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #221 (line in Coconut source)
                p = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #221 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_7  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                p = _coconut_match_set_name_p  #221 (line in Coconut source)

                return Selector(Exception, p)  #221 (line in Coconut source)



        if _coconut_match_check_1 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _selector:', _coconut_match_args)  #215 (line in Coconut source)




@_coconut_tco  #224 (line in Coconut source)
def shouldThrow(action: _coconut.typing.Union[IO[T.Any], (_coconut.typing.Callable[[], T.Any])], p: T.Any) -> Expectation:  #224 (line in Coconut source)
    """
    shouldThrow :: (HasCallStack, Exception e) => IO a -> Selector e -> Expectation
    -- p is a Selector (such as anyIOException or errorCall("msg")), a type
    --  of exceptions, an exception to compare with, or a predicate. action
    --  can also be a function to call. Other types of exceptions propagate
    """  #230 (line in Coconut source)
    location = _call_site()  #231 (line in Coconut source)
    selector = _selector(p)  #232 (line in Coconut source)
    name = selector.exceptionType.__name__  #233 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(action if (isinstance)(action, IO) else IO(action), selector.exceptionType), (lambda result: (_failure("did not get expected exception: " + name, location) if not (isinstance)(result, Left) else pure(()) if selector.matches(result.x) else _failure("predicate failed on expected exception: {_coconut_format_0}\n{_coconut_format_1}".format(_coconut_format_0=(name), _coconut_format_1=(result.x)), location))))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldThrow)  #224 (line in Coconut source)


__all__ = ["Expectation", "expectationFailure", "shouldBe", "shouldSatisfy", "shouldStartWith", "shouldEndWith", "shouldContain", "shouldMatchList", "shouldReturn", "shouldNotBe", "shouldNotSatisfy", "shouldNotContain", "shouldNotReturn", "shouldThrow", "Selector", "anyException", "anyErrorCall", "anyIOException", "anyArithException", "errorCall"]  #243 (line in Coconut source)
