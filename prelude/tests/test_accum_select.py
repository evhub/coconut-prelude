#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a3b55d6

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/tests/test_accum_select.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Accum and Select monad transformers."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import bind  #6 (line in Coconut source)
from prelude.base.classes import seqM  #6 (line in Coconut source)
from prelude.base.classes import mempty  #6 (line in Coconut source)
from prelude.base.classes import empty  #6 (line in Coconut source)
from prelude.base.classes import alt  #6 (line in Coconut source)
from prelude.base.classes import liftIO  #6 (line in Coconut source)
from prelude.base.classes import lift  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.foldable import mapM_  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.io import putStrLn  #9 (line in Coconut source)
from prelude.Control.Monad.Accum import add  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import look  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import looks  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import accum  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import runAccum  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import runAccumT  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import evalAccumT  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import execAccum  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import execAccumT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import AccumT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import accumToStateT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import readerToAccumT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import writerToAccumT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import mapAccumT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Cont import evalContT  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import SelectT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import select  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import runSelect  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import runSelectT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import selectToContT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import mapSelectT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #17 (line in Coconut source)
from prelude.Data.Monoid import Sum  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)


@do  #22 (line in Coconut source)
async def fresh(name: str) -> AccumT:  #23 (line in Coconut source)
    """Add a name, with primes if it's already taken."""  #24 (line in Coconut source)
    taken = await look  #25 (line in Coconut source)
    unused = next(dropwhile((_coconut_complex_partial(_coconut_in, {1: taken}, 2, ())), (name + "'" * i for i in count())))  #26 (line in Coconut source)
    await add([unused,])  #27 (line in Coconut source)
    return pure(unused)  #28 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh)  #22 (line in Coconut source)


@do  #31 (line in Coconut source)
async def three() -> AccumT:  #32 (line in Coconut source)
    return pure((await fresh("x"), await fresh("y"), await fresh("x")))  #33 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(three)  #31 (line in Coconut source)


def test_accum() -> None:  #36 (line in Coconut source)
    assert runAccum(three(), ["y",]) == (("x", "y'", "x'"), ["x", "y'", "x'"])  #37 (line in Coconut source)
    assert runAccum(looks(len), "abc") == (3, mempty)  #38 (line in Coconut source)
    assert execAccum((seqM)(accum(lambda w: (w, w + "!")), add("?")), "a") == "a!?"  #39 (line in Coconut source)
    assert unIO(execAccumT((bind)(liftIO(IO(lambda: 1)), (lambda x: add([x,]))), [])) == [1,]  #40 (line in Coconut source)
    assert runAccumT((seqM)(add("a"), lift(nothing)), "") == nothing  #41 (line in Coconut source)
    assert runAccumT((alt)(empty, add("a")), "").val[1] == "a"  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accum)  #36 (line in Coconut source)


def test_accum_conversions() -> None:  #45 (line in Coconut source)
    assert runStateT(accumToStateT((seqM)(add([2,]), look)), [1,]).val == ([1, 2], [1, 2])  #46 (line in Coconut source)
    assert runAccum((bind)(readerToAccumT(asks(len)), (lambda n: writerToAccumT(tell([n,])))), [0, 0]) == ((), [2,])  #47 (line in Coconut source)
    assert evalAccumT(mapAccumT(ident, (seqM)(add([1,]), look)), [0,]) == pure([0, 1])  #48 (line in Coconut source)
# lifted through another transformer
    assert runAccum(runMaybeT((seqM)((seqM)(add([1,]), MaybeT(pure(nothing))), add([2,]))), []) == (nothing, [1,])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accum_conversions)  #45 (line in Coconut source)


def test_accum_stack_safety() -> None:  #53 (line in Coconut source)
    n = 5000  #54 (line in Coconut source)
    assert execAccum(mapM_(lambda _: add(Sum(1)), range(n)), Sum(0)) == Sum(n)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accum_stack_safety)  #53 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def minimize(options: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> SelectT[_coconut_typevar_A_0]:  #58 (line in Coconut source)
    return _coconut_tail_call_of(select)(lambda score: min(options, key=score))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimize)  #58 (line in Coconut source)


@do  #61 (line in Coconut source)
async def closest() -> SelectT[(_coconut.typing.Tuple[int, int])]:  #62 (line in Coconut source)
    x = await minimize(range(10))  #63 (line in Coconut source)
    y = await minimize(range(10))  #64 (line in Coconut source)
    return pure((x, y))  #65 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(closest)  #61 (line in Coconut source)


def test_select() -> None:  #68 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(abs(x * y - 42)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #69 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
            _coconut_match_check_0 = False  #69 (line in Coconut source)
            _coconut_match_temp_0 = False  #69 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #69 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                x = _coconut_sentinel  #69 (line in Coconut source)
                y = _coconut_sentinel  #69 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #69 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #69 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #69 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #69 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #69 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #69 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #69 (line in Coconut source)
                    y = _coconut_match_set_name_y  #69 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #69 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert runSelect(closest(), def ((x, y)) => abs(x * y - 42)) == (6, 7)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
            if _coconut_match_check_0 is False:  #69 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert runSelect(closest(), def ((x, y)) => abs(x * y - 42)) == (6, 7)', _coconut_match_args)  #69 (line in Coconut source)
            return abs(x * y - 42)  #69 (line in Coconut source)

    assert runSelect(closest(), ((lambda _coconut_lambda_arg_0: ([(abs(x * y - 42)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)) == (6, 7)  #69 (line in Coconut source)
    assert runSelect((bind)(minimize([1, 2, 3]), (lambda x: pure(-x))), ident) == -3  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select)  #68 (line in Coconut source)


@do  #73 (line in Coconut source)
async def satisfy(n: int) -> SelectT[T.Tuple[bool, ...]]:  #74 (line in Coconut source)
    """An assignment of n variables that satisfies the score, if there is one."""  #75 (line in Coconut source)
    if n == 0:  #76 (line in Coconut source)
        return pure(())  #77 (line in Coconut source)
    x = await select(lambda score: score(True))  #78 (line in Coconut source)
    return (bind)(satisfy(n - 1), (lambda xs: pure((x, *xs))))  #79 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #73 (line in Coconut source)


def test_select_sat() -> None:  #82 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #83 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        _coconut_match_check_1 = False  #83 (line in Coconut source)
        _coconut_match_temp_2 = False  #83 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #83 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #83 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_sentinel  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            a = _coconut_sentinel  #83 (line in Coconut source)
            b = _coconut_sentinel  #83 (line in Coconut source)
            c = _coconut_sentinel  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #83 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if _coconut_match_args_len == 1:  #83 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #83 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 3):  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #83 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_3[0]  #83 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_3[1]  #83 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_3[2]  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
        if _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #83 (line in Coconut source)
                a = _coconut_match_set_name_a  #83 (line in Coconut source)
            if _coconut_match_set_name_b is not _coconut_sentinel:  #83 (line in Coconut source)
                b = _coconut_match_set_name_b  #83 (line in Coconut source)
            if _coconut_match_set_name_c is not _coconut_sentinel:  #83 (line in Coconut source)
                c = _coconut_match_set_name_c  #83 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_2):  #83 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'formula = def ((a, b, c)) => (a or b) and not (a and c) and (c or not b) and (b or c)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
        if _coconut_match_check_1 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('formula = def ((a, b, c)) => (a or b) and not (a and c) and (c or not b) and (b or c)', _coconut_match_args)  #83 (line in Coconut source)
        return (a or b) and not (a and c) and (c or not b) and (b or c)  #83 (line in Coconut source)

    formula = _coconut_lambda_1  #83 (line in Coconut source)
    solution = runSelect(satisfy(3), formula)  #84 (line in Coconut source)
    assert solution == (False, True, True)  #85 (line in Coconut source)
    assert formula(solution)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select_sat)  #82 (line in Coconut source)


def test_selectT_effects(capsys: T.Any) -> None:  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def verbose(score: T.Any) -> IO[bool]:  #90 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(putStrLn("trying"), score(True))  #91 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose, None, {"T": lambda: T, "IO": lambda: IO, "bool": lambda: bool})  #90 (line in Coconut source)


    prog = (bind)(SelectT(verbose), (lambda x: pure(not x)))  #93 (line in Coconut source)
    assert unIO(runSelectT(prog, pure)) is True  #94 (line in Coconut source)
    assert capsys.readouterr().out == "trying\n"  #95 (line in Coconut source)
    assert unIO(runSelectT(liftIO(IO(lambda: 3)), pure)) == 3  #96 (line in Coconut source)
    assert runSelectT(lift(Just(1)), pure) == Just(1)  #97 (line in Coconut source)
    assert unIO(evalContT(selectToContT(minimize([3, 1, 2])))) == 1  #98 (line in Coconut source)
    assert unIO(runSelectT(mapSelectT(ident, minimize([3, 1])), pure)) == 1  #99 (line in Coconut source)
    assert "expected no effects" in str(raised(lambda: runSelect(liftIO(IO(lambda: 3)), ident)))  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selectT_effects)  #89 (line in Coconut source)
