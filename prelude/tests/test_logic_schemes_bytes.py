#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3be5eb1

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/tests/test_logic_schemes_bytes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Logic, Data.Functor.Foldable, and Data.ByteString."""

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



import copy  #3 (line in Coconut source)
import pickle  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
from itertools import count as _count  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import empty  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import guard  #11 (line in Coconut source)
from prelude.base.classes import alt  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.foldable import toList  #14 (line in Coconut source)
from prelude.Data.Tree import Node  #15 (line in Coconut source)
import prelude.Control.Monad.Logic as L  #16 (line in Coconut source)
from prelude.Control.Monad.Logic import _coconut_op_U3e_U3e_U2d  #17 (line in Coconut source)
import prelude.Data.Functor.Foldable as R  #18 (line in Coconut source)
import prelude.Data.ByteString as B  #19 (line in Coconut source)
import prelude.Data.ByteString.Char8 as C  #20 (line in Coconut source)


# Control.Monad.Logic:


@_coconut_tco  #26 (line in Coconut source)
def nats_from(n: int) -> L.Logic:  #26 (line in Coconut source)
    return _coconut_tail_call_of(alt)(L.asLogic(pure(n)), L.delay(lambda: nats_from(n + 1)))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nats_from)  #26 (line in Coconut source)


@do  #30 (line in Coconut source)
def pythagorean() -> T.Generator[T.Any, T.Any, T.Any]:  #31 (line in Coconut source)
    c = yield L.choose(_count(1))  #32 (line in Coconut source)
    b = yield L.choose(range(1, c))  #33 (line in Coconut source)
    a = yield L.choose(range(1, b))  #34 (line in Coconut source)
    yield guard(a**2 + b**2 == c**2)  #35 (line in Coconut source)
    return (a, b, c)  #36 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pythagorean)  #30 (line in Coconut source)


def test_logic_basics() -> None:  #39 (line in Coconut source)
    xs = L.choose([1, 2, 3])  #40 (line in Coconut source)
    assert L.observeAll(xs) == [1, 2, 3]  #41 (line in Coconut source)
    assert L.observeAll(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), xs)) == [10, 20, 30]  #42 (line in Coconut source)
    assert L.observeAll((bind)(xs, (lambda x: L.choose([x, -x])))) == [1, -1, 2, -2, 3, -3]  #43 (line in Coconut source)
    assert L.observeAll(alt(xs, L.choose("ab"))) == [1, 2, 3, "a", "b"]  #44 (line in Coconut source)
    assert L.observe(xs) == 1  #45 (line in Coconut source)
    assert L.observeMany(2, xs) == [1, 2]  #46 (line in Coconut source)
    assert L.observeAll(L.asLogic(empty)) == []  #47 (line in Coconut source)
    assert list(toList(xs)) == [1, 2, 3]  #48 (line in Coconut source)
    assert L.observeMany(2, pythagorean()) == [(3, 4, 5), (6, 8, 10)]  #49 (line in Coconut source)
# a one-shot iterator is cached, so every run and branch sees all of it
    odds = L.choose(_count(1, 2))  #51 (line in Coconut source)
    assert L.observeMany(3, odds) == L.observeMany(3, odds) == [1, 3, 5]  #52 (line in Coconut source)
# results runs a computation lazily
    assert list(_coconut_iter_getitem(L.results(nats_from(0)), _coconut.slice(None, 3))) == [0, 1, 2]  #54 (line in Coconut source)
    assert _coconut_iter_getitem(L.results(nats_from(0)), 5) == 5  #55 (line in Coconut source)
    assert list(L.results(xs)) == [1, 2, 3]  #56 (line in Coconut source)
# (and computations still copy and pickle)
    assert L.observeAll(copy.copy(xs)) == L.observeAll(pickle.loads(pickle.dumps(xs))) == [1, 2, 3]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_basics)  #39 (line in Coconut source)


def test_logic_fairness() -> None:  #61 (line in Coconut source)
    nats = L.choose(_count())  #62 (line in Coconut source)
    assert L.observeMany(4, L.interleave(nats, L.choose("ab"))) == [0, "a", 1, "b"]  #63 (line in Coconut source)
    assert L.observeMany(6, (_coconut_op_U3e_U3e_U2d)(L.choose([0, 1]), (lambda s: L.choose(_count(s, 2))))) == [0, 1, 2, 3, 4, 5]  #64 (line in Coconut source)
# the logict docs' example: unfair bind never gets past the first branch
    odds = L.choose(_count(1, 2))  #66 (line in Coconut source)
    odds_plus = (lambda n: (bind)(odds, (lambda a: pure(a + n))))  #67 (line in Coconut source)
    even = (lambda x: pure(x) if x % 2 == 0 else empty)  #68 (line in Coconut source)
    assert L.observe((bind)((_coconut_op_U3e_U3e_U2d)(((alt)(L.asLogic(pure(0)), pure(1))), odds_plus), even)) == 2  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_fairness)  #61 (line in Coconut source)


def test_logic_pruning() -> None:  #72 (line in Coconut source)
    xs = L.choose([1, 2])  #73 (line in Coconut source)
    assert L.observeAll(L.ifte(xs, lambda x: pure(x * 10), pure(0))) == [10, 20]  #74 (line in Coconut source)
    assert L.observeAll(L.ifte(empty, pure, pure(0))) == [0,]  #75 (line in Coconut source)
    assert L.observeAll(L.once(L.choose(_count(7)))) == [7,]  #76 (line in Coconut source)
    assert L.observeAll(L.lnot(empty)) == [(),]  #77 (line in Coconut source)
    assert L.observeAll(L.lnot(xs)) == []  #78 (line in Coconut source)
    assert L.observeAll((bind)(L.msplit(xs), L.reflect)) == [1, 2]  #79 (line in Coconut source)
    assert L.observeAll(L.msplit(empty)) == [nothing,]  #80 (line in Coconut source)
    with pytest.raises(Exception, match="No answer"):  #81 (line in Coconut source)
        L.observe(empty)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_pruning)  #72 (line in Coconut source)


def test_logic_stack_safety() -> None:  #85 (line in Coconut source)
    limit = sys.getrecursionlimit()  #86 (line in Coconut source)
    sys.setrecursionlimit(400)  #87 (line in Coconut source)
    try:  #88 (line in Coconut source)
        assert L.observe((bind)(nats_from(0), (lambda x: pure(x) if x > 20000 else empty))) == 20001  #89 (line in Coconut source)
        assert len(L.observeMany(20000, (_coconut_op_U3e_U3e_U2d)(L.choose(_count()), pure))) == 20000  #90 (line in Coconut source)
        deep = reduce(lambda m, _: (bind)(m, (lambda x: pure(x + 1))), range(20000), L.asLogic(pure(0)))  #91 (line in Coconut source)
        assert L.observe(deep) == 20000  #92 (line in Coconut source)
    finally:  #93 (line in Coconut source)
        sys.setrecursionlimit(limit)  #94 (line in Coconut source)


# Data.Functor.Foldable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_stack_safety)  #85 (line in Coconut source)


class _coconut_union_ExprF(_coconut.union_base):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Lit], _coconut.typing.Type[Add], _coconut.typing.Type[Mul]], ...]]'  #100 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExprF]]'  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        _coconut_union_variants = ('Lit', 'Add', 'Mul')  #100 (line in Coconut source)

    if TYPE_CHECKING:  #106 (line in Coconut source)
        def __fmap__(self: ExprF, f: _coconut.typing.Callable[[T.Any], T.Any]) -> ExprF:  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #106 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: ExprF, f: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            if _coconut.isinstance(self, Add) or _coconut.isinstance(self, Mul) or _coconut.isinstance(self, Lit):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(self)  #106 (line in Coconut source)

    else:  #106 (line in Coconut source)
        @_coconut_match_params('1 self, f', {"f": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'ExprF'}, classdict=_coconut.locals())  #106 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #106 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #106 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #106 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
            if not _coconut_match_check_0:  #108 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], Add)):  #108 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #108 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #108 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #108 (line in Coconut source)
                    if TYPE_CHECKING:  #108 (line in Coconut source)
                        a = _coconut_sentinel  #108 (line in Coconut source)
                        b = _coconut_sentinel  #108 (line in Coconut source)
                        f = _coconut_sentinel  #108 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #108 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #108 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, Add):  #108 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Add, 'Add', 2)  #108 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_1  #108 (line in Coconut source)
                            if _coconut_match_temp_2 is not None:  #108 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_2[0]  #108 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_2[1]  #108 (line in Coconut source)
                                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                    _coconut_match_check_0 = True  #108 (line in Coconut source)
                    if _coconut_match_check_0:  #108 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #108 (line in Coconut source)
                            a = _coconut_match_set_name_a  #108 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #108 (line in Coconut source)
                            b = _coconut_match_set_name_b  #108 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #108 (line in Coconut source)
                            f = _coconut_match_set_name_f  #108 (line in Coconut source)

                if _coconut_match_check_0:  #108 (line in Coconut source)

                        return Add(f(a), f(b))  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], Mul)):  #109 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #109 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #109 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #109 (line in Coconut source)
                    if TYPE_CHECKING:  #109 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                        c = _coconut_sentinel  #109 (line in Coconut source)
                        d = _coconut_sentinel  #109 (line in Coconut source)
                        f = _coconut_sentinel  #109 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #109 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #109 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Mul):  #109 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Mul, 'Mul', 2)  #109 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_4  #109 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #109 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_5[0]  #109 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_5[1]  #109 (line in Coconut source)
                                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                    _coconut_match_check_0 = True  #109 (line in Coconut source)
                    if _coconut_match_check_0:  #109 (line in Coconut source)
                        if _coconut_match_set_name_c is not _coconut_sentinel:  #109 (line in Coconut source)
                            c = _coconut_match_set_name_c  #109 (line in Coconut source)
                        if _coconut_match_set_name_d is not _coconut_sentinel:  #109 (line in Coconut source)
                            d = _coconut_match_set_name_d  #109 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #109 (line in Coconut source)
                            f = _coconut_match_set_name_f  #109 (line in Coconut source)

                if _coconut_match_check_0:  #109 (line in Coconut source)

                        return Mul(f(c), f(d))  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Lit)):  #110 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #110 (line in Coconut source)
                    if TYPE_CHECKING:  #110 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                        n = _coconut_sentinel  #110 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #110 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Lit):  #110 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Lit, 'Lit', 1)  #110 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #110 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_7[0]  #110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                    _coconut_match_check_0 = True  #110 (line in Coconut source)
                    if _coconut_match_check_0:  #110 (line in Coconut source)
                        if _coconut_match_set_name_n is not _coconut_sentinel:  #110 (line in Coconut source)
                            n = _coconut_match_set_name_n  #110 (line in Coconut source)

                if _coconut_match_check_0:  #110 (line in Coconut source)

                        return Lit(n)  #110 (line in Coconut source)



            if _coconut_match_check_0 is False:  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args)  #106 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #100 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExprF'))(_coconut_union_ExprF)  #100 (line in Coconut source)
class Lit(_coconut_union_ExprF, _coconut.typing.NamedTuple("Lit", [("n", 'int')]), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('n',)  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        n: int  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #101 (line in Coconut source)
class Add(_coconut_union_ExprF, _coconut.typing.NamedTuple("Add", [("a", 'T.Any'), ("b", 'T.Any')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('a', 'b')  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        a: T.Any  #102 (line in Coconut source)
        b: T.Any  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #102 (line in Coconut source)
class Mul(_coconut_union_ExprF, _coconut.typing.NamedTuple("Mul", [("c", 'T.Any'), ("d", 'T.Any')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('c', 'd')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        c: T.Any  #103 (line in Coconut source)
        d: T.Any  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c, d,) = _coconut.data_field_getters(2)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c', 'd'))  #103 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    ExprF = Lit | Add | Mul  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _coconut_union_ExprF.__union_variants__ = (Lit, Add, Mul)  #100 (line in Coconut source)
    _coconut_union_ExprF.__union__ = _coconut_union_ExprF  #100 (line in Coconut source)
    ExprF = _coconut_union_ExprF  #100 (line in Coconut source)

if TYPE_CHECKING:  #113 (line in Coconut source)
    def eval_alg(e: ExprF) -> int:  #113 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #113 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(e: ExprF) -> None:  #113 (line in Coconut source)
        if _coconut.isinstance(e, Add) or _coconut.isinstance(e, Mul) or _coconut.isinstance(e, Lit):  #113 (line in Coconut source)
            pass  #113 (line in Coconut source)
        else:  #113 (line in Coconut source)
            _coconut.match_must_be_total(e)  #113 (line in Coconut source)

else:  #113 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'ExprF', "return": 'int'})  #113 (line in Coconut source)
    def eval_alg(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #113 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #113 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #113 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if not TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Add)):  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    a = _coconut_sentinel  #115 (line in Coconut source)
                    b = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Add):  #115 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Add, 'Add', 2)  #115 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_9[0]  #115 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_9[1]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_1 = True  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #115 (line in Coconut source)
                        a = _coconut_match_set_name_a  #115 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #115 (line in Coconut source)
                        b = _coconut_match_set_name_b  #115 (line in Coconut source)

            if _coconut_match_check_1:  #115 (line in Coconut source)

                    return a + b  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Mul)):  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                    a = _coconut_sentinel  #116 (line in Coconut source)
                    b = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Mul):  #116 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, Mul, 'Mul', 2)  #116 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_11[0]  #116 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_11[1]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #116 (line in Coconut source)
                        a = _coconut_match_set_name_a  #116 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #116 (line in Coconut source)
                        b = _coconut_match_set_name_b  #116 (line in Coconut source)

            if _coconut_match_check_1:  #116 (line in Coconut source)

                    return a * b  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Lit)):  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                    n = _coconut_sentinel  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Lit):  #117 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Lit, 'Lit', 1)  #117 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_13[0]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_1 = True  #117 (line in Coconut source)
                if _coconut_match_check_1:  #117 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #117 (line in Coconut source)
                        n = _coconut_match_set_name_n  #117 (line in Coconut source)

            if _coconut_match_check_1:  #117 (line in Coconut source)

                    return n  #117 (line in Coconut source)



        if _coconut_match_check_1 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eval_alg:', _coconut_match_args)  #113 (line in Coconut source)




if TYPE_CHECKING:  #120 (line in Coconut source)
    def sum_alg(layer: T.Any) -> int:  #120 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_match_params('1 layer', {"layer": 'T.Any', "return": 'int'})  #120 (line in Coconut source)
    def sum_alg(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #120 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #120 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #120 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_2:  #122 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], R.Cons)):  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #122 (line in Coconut source)
                if TYPE_CHECKING:  #122 (line in Coconut source)
                    h = _coconut_sentinel  #122 (line in Coconut source)
                    t = _coconut_sentinel  #122 (line in Coconut source)
                if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, R.Cons):  #122 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, R.Cons, 'R.Cons', 2)  #122 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_match_temp_15[0]  #122 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_15[1]  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_2 = True  #122 (line in Coconut source)
                if _coconut_match_check_2:  #122 (line in Coconut source)
                    if _coconut_match_set_name_h is not _coconut_sentinel:  #122 (line in Coconut source)
                        h = _coconut_match_set_name_h  #122 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #122 (line in Coconut source)
                        t = _coconut_match_set_name_t  #122 (line in Coconut source)

            if _coconut_match_check_2:  #122 (line in Coconut source)

                    return h + t  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_2 = True  #123 (line in Coconut source)

            if _coconut_match_check_2:  #123 (line in Coconut source)

                    return 0  #123 (line in Coconut source)



        if _coconut_match_check_2 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sum_alg:', _coconut_match_args)  #120 (line in Coconut source)




def test_recursion_schemes_folds() -> None:  #126 (line in Coconut source)
    expr = R.Fix(Add(R.Fix(Lit(2)), R.Fix(Mul(R.Fix(Lit(3)), R.Fix(Lit(4))))))  #127 (line in Coconut source)
    assert R.cata(eval_alg, expr) == 14  #128 (line in Coconut source)
    assert R.cata(sum_alg, [1, 2, 3]) == 6  #129 (line in Coconut source)
    assert R.cata(sum_alg, R.refix([1, 2, 3])) == 6  #130 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_lambda_0 = (lambda layer: ([layer.tail[0],] + layer.tail[1] if (isinstance)(layer, R.Cons) else []))  #131 (line in Coconut source)
    else:  #131 (line in Coconut source)
        def _coconut_lambda_0(layer):  #131 (line in Coconut source)
            return [layer.tail[0],] + layer.tail[1] if (isinstance)(layer, R.Cons) else []  #131 (line in Coconut source)

    assert (R.para((((lambda layer: ([layer.tail[0],] + layer.tail[1] if (isinstance)(layer, R.Cons) else [])) if TYPE_CHECKING else _coconut_lambda_0)), [1, 2, 3]) == [[2, 3], [3,], []])  #131 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_lambda_1 = (lambda m: ((m.x[0] + 1) * m.x[1] if (isinstance)(m, Just) else 1))  #135 (line in Coconut source)
    else:  #135 (line in Coconut source)
        def _coconut_lambda_1(m):  #135 (line in Coconut source)
            return (m.x[0] + 1) * m.x[1] if (isinstance)(m, Just) else 1  #135 (line in Coconut source)

    assert R.para((((lambda m: ((m.x[0] + 1) * m.x[1] if (isinstance)(m, Just) else 1)) if TYPE_CHECKING else _coconut_lambda_1)), 5) == 120  #135 (line in Coconut source)

    if TYPE_CHECKING:  #137 (line in Coconut source)
        def fib_alg(m: T.Any) -> int:  #137 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        @_coconut_match_params('1 m', {"m": 'T.Any', "return": 'int'}, closure={"T": lambda: T, "int": lambda: int})  #137 (line in Coconut source)
        def fib_alg(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #137 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #137 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #137 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #137 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
            if not _coconut_match_check_3:  #139 (line in Coconut source)
                if not TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut_match_args_len == 1)  #139 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], Just)):  #139 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #139 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #139 (line in Coconut source)
                    if TYPE_CHECKING:  #139 (line in Coconut source)
                        a = _coconut_sentinel  #139 (line in Coconut source)
                        b = _coconut_sentinel  #139 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[0]  #139 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Just):  #139 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  #139 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #139 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_17[0]  #139 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_18, R.Cofree):  #139 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, R.Cofree, 'R.Cofree', 2)  #139 (line in Coconut source)
                                    if _coconut_match_temp_19 is not None:  #139 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_19[0]  #139 (line in Coconut source)
                                        _coconut_match_temp_20 = _coconut_match_temp_19[1]  #139 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_20, Just):  #139 (line in Coconut source)
                                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  #139 (line in Coconut source)
                                            if _coconut_match_temp_21 is not None:  #139 (line in Coconut source)
                                                _coconut_match_temp_22 = _coconut_match_temp_21[0]  #139 (line in Coconut source)
                                                if _coconut.isinstance(_coconut_match_temp_22, R.Cofree):  #139 (line in Coconut source)
                                                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, R.Cofree, 'R.Cofree', 2)  #139 (line in Coconut source)
                                                    if _coconut_match_temp_23 is not None:  #139 (line in Coconut source)
                                                        _coconut_match_set_name_b = _coconut_match_temp_23[0]  #139 (line in Coconut source)
                                                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                                            _coconut_match_check_3 = True  #139 (line in Coconut source)
                    if _coconut_match_check_3:  #139 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #139 (line in Coconut source)
                            a = _coconut_match_set_name_a  #139 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #139 (line in Coconut source)
                            b = _coconut_match_set_name_b  #139 (line in Coconut source)

                if _coconut_match_check_3:  #139 (line in Coconut source)

                        return a + b  #139 (line in Coconut source)

            if not _coconut_match_check_3:  #140 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], Just)):  #140 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                    if TYPE_CHECKING:  #140 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[0]  #140 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_24, Just):  #140 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  #140 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #140 (line in Coconut source)
                                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                    _coconut_match_check_3 = True  #140 (line in Coconut source)

                if _coconut_match_check_3:  #140 (line in Coconut source)

                        return 1  #140 (line in Coconut source)

            if not _coconut_match_check_3:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_3 = True  #141 (line in Coconut source)

                if _coconut_match_check_3:  #141 (line in Coconut source)

                        return 0  #141 (line in Coconut source)


            if _coconut_match_check_3 is False:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def fib_alg:', _coconut_match_args)  #137 (line in Coconut source)




    assert [R.histo(fib_alg, n) for n in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]  #143 (line in Coconut source)
    tree = Node(1, [Node(2, [Node(4),]), Node(3)])  #144 (line in Coconut source)
    assert R.cata(lambda layer: layer.rootLabel + sum(layer.subForest), tree) == 10  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion_schemes_folds)  #126 (line in Coconut source)


def test_recursion_schemes_unfolds() -> None:  #148 (line in Coconut source)
    range_coalg = (lambda n: R.Nil() if n == 0 else R.Cons(n, n - 1))  #149 (line in Coconut source)
    assert R.ana(range_coalg, 5) == [5, 4, 3, 2, 1]  #150 (line in Coconut source)
    assert R.ana(lambda n: nothing if n == 0 else Just(n - 1), 7) == 7  #151 (line in Coconut source)
    assert R.hylo(sum_alg, range_coalg, 100) == 5050  #152 (line in Coconut source)

    if TYPE_CHECKING:  #154 (line in Coconut source)
        @_coconut_tco  #154 (line in Coconut source)
        def insert_coalg(x: int, xs: T.List[int]) -> R.ListF:  #154 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        @_coconut_tco  #154 (line in Coconut source)
        @_coconut_match_params('2 x, xs', {"x": 'int', "xs": 'T.List[int]', "return": 'R.ListF'}, closure={"int": lambda: int, "T": lambda: T, "R": lambda: R})  #155 (line in Coconut source)
        def insert_coalg(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #154 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #154 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #154 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
            if not _coconut_match_check_4:  #156 (line in Coconut source)
                if not TYPE_CHECKING:  #156 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut_match_args_len == 2)  #156 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 0):  #156 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                    _coconut_match_temp_26 = False  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
                    if TYPE_CHECKING:  #156 (line in Coconut source)
                        x = _coconut_sentinel  #156 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #156 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #156 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[1]  #156 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_27, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 0):  #156 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_4 = True  #156 (line in Coconut source)
                    if _coconut_match_check_4:  #156 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #156 (line in Coconut source)
                            x = _coconut_match_set_name_x  #156 (line in Coconut source)
                    if _coconut_match_check_4 and (_coconut_match_temp_26):  #156 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def insert_coalg:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)

                if _coconut_match_check_4:  #156 (line in Coconut source)

                        return _coconut_tail_call_of(R.Cons)(x, Left([]))  #156 (line in Coconut source)

            if not _coconut_match_check_4:  #157 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) >= 1):  #157 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
                    _coconut_match_temp_28 = False  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #157 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_sentinel  #157 (line in Coconut source)
                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                        x = _coconut_sentinel  #157 (line in Coconut source)
                        y = _coconut_sentinel  #157 (line in Coconut source)
                        ys = _coconut_sentinel  #157 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #157 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[1]  #157 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #157 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)  #157 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_29[0]  #157 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_29[1:])  #157 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_30  #157 (line in Coconut source)
                            if not _coconut_match_kwargs:  #157 (line in Coconut source)
                                _coconut_match_check_4 = True  #157 (line in Coconut source)
                    if _coconut_match_check_4:  #157 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #157 (line in Coconut source)
                            x = _coconut_match_set_name_x  #157 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #157 (line in Coconut source)
                            y = _coconut_match_set_name_y  #157 (line in Coconut source)
                        if _coconut_match_set_name_ys is not _coconut_sentinel:  #157 (line in Coconut source)
                            ys = _coconut_match_set_name_ys  #157 (line in Coconut source)
                    if _coconut_match_check_4 and not (x <= y):  #157 (line in Coconut source)
                        _coconut_match_check_4 = False  #157 (line in Coconut source)
                    if _coconut_match_check_4 and (_coconut_match_temp_28):  #157 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def insert_coalg:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)

                if _coconut_match_check_4:  #157 (line in Coconut source)

                        if TYPE_CHECKING:  #157 (line in Coconut source)
                            assert x <= y  #157 (line in Coconut source)
                        return _coconut_tail_call_of(R.Cons)(x, Left([y,] + ys))  #157 (line in Coconut source)

            if not _coconut_match_check_4:  #158 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) >= 1):  #158 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
                    _coconut_match_temp_31 = False  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #158 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_sentinel  #158 (line in Coconut source)
                    if TYPE_CHECKING:  #158 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                        x = _coconut_sentinel  #158 (line in Coconut source)
                        y = _coconut_sentinel  #158 (line in Coconut source)
                        ys = _coconut_sentinel  #158 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #158 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[1]  #158 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_32, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) >= 1):  #158 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)  #158 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_32[0]  #158 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut.list(_coconut_match_temp_32[1:])  #158 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_33  #158 (line in Coconut source)
                            if not _coconut_match_kwargs:  #158 (line in Coconut source)
                                _coconut_match_check_4 = True  #158 (line in Coconut source)
                    if _coconut_match_check_4:  #158 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #158 (line in Coconut source)
                            x = _coconut_match_set_name_x  #158 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #158 (line in Coconut source)
                            y = _coconut_match_set_name_y  #158 (line in Coconut source)
                        if _coconut_match_set_name_ys is not _coconut_sentinel:  #158 (line in Coconut source)
                            ys = _coconut_match_set_name_ys  #158 (line in Coconut source)
                    if _coconut_match_check_4 and (_coconut_match_temp_31):  #158 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def insert_coalg:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)

                if _coconut_match_check_4:  #158 (line in Coconut source)

                        return _coconut_tail_call_of(R.Cons)(y, Right(ys))  #158 (line in Coconut source)


            if _coconut_match_check_4 is False:  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def insert_coalg:', _coconut_match_args)  #154 (line in Coconut source)




    assert R.apo(_coconut_partial(insert_coalg, 3), [1, 2, 4, 5]) == [1, 2, 3, 4, 5]  #160 (line in Coconut source)
    assert R.ana(lambda n: R.NodeF(n, [2 * n, 2 * n + 1] if n < 2 else []), 1) == Node(1, [Node(2), Node(3)])  #161 (line in Coconut source)
    assert R.project([1, 2]) == R.Cons(1, [2,])  #162 (line in Coconut source)
    assert R.embed(R.Cons(0, [1,])) == [0, 1]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion_schemes_unfolds)  #148 (line in Coconut source)


def test_recursion_schemes_stack_safety() -> None:  #166 (line in Coconut source)
    deep = reduce(lambda acc, i: R.Fix(Add(R.Fix(Lit(i)), acc)), range(20000), R.Fix(Lit(0)))  #167 (line in Coconut source)
    assert R.cata(eval_alg, deep) == sum(range(20000))  #168 (line in Coconut source)
    assert len(R.ana(lambda n: R.Nil() if n == 0 else R.Cons(n, n - 1), 20000)) == 20000  #169 (line in Coconut source)


# Data.ByteString:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion_schemes_stack_safety)  #166 (line in Coconut source)


def test_bytestring() -> None:  #175 (line in Coconut source)
    assert B.pack([104, 105]) == b"hi"  #176 (line in Coconut source)
    assert B.unpack(b"hi") == [104, 105]  #177 (line in Coconut source)
    assert B.head(b"abc") == 97  #178 (line in Coconut source)
    assert B.uncons(b"ab") == Just((97, b"b"))  #179 (line in Coconut source)
    assert B.uncons(b"") == nothing  #180 (line in Coconut source)
    assert B.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), b"HAL") == b"IBM"  #181 (line in Coconut source)
    assert B.intersperse(44, b"abc") == b"a,b,c"  #182 (line in Coconut source)
    assert B.split(ord(","), b"a,b,,c") == [b"a", b"b", b"", b"c"]  #183 (line in Coconut source)
    assert B.split(ord(","), b"") == []  #184 (line in Coconut source)
    assert B.splitWith(((lambda _: _ in b" ,") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in b" ,")), b"a b,c") == [b"a", b"b", b"c"]  #185 (line in Coconut source)
    assert B.breakSubstring(b"::", b"key::value") == (b"key", b"::value")  #186 (line in Coconut source)
    assert B.span(((lambda _: _ < 100) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ < 100)), b"abcdef") == (b"abc", b"def")  #187 (line in Coconut source)
    assert B.spanEnd(((lambda _: _ > 100) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ > 100)), b"abcdef") == (b"abcd", b"ef")  #188 (line in Coconut source)
    assert B.group(b"aabccc") == [b"aa", b"b", b"ccc"]  #189 (line in Coconut source)
    assert B.foldr(lambda w, acc: acc + [w,], [], b"ab") == [98, 97]  #190 (line in Coconut source)
    assert B.scanl((_coconut.operator.add), 0, b"\x01\x02\x03") == b"\x00\x01\x03\x06"  #191 (line in Coconut source)
    assert B.mapAccumL(lambda acc, w: (acc + w, w * 2), 0, b"\x01\x02") == (3, b"\x02\x04")  #192 (line in Coconut source)
    assert B.unfoldr(lambda n: Just((n, n + 1)) if n < 3 else nothing, 0) == b"\x00\x01\x02"  #193 (line in Coconut source)
    assert B.unfoldrN(2, lambda n: Just((n, n + 1)), 0) == (b"\x00\x01", Just(2))  #194 (line in Coconut source)
    assert B.unfoldrN(5, lambda n: Just((n, n + 1)) if n < 3 else nothing, 0) == (b"\x00\x01\x02", nothing)  #195 (line in Coconut source)
    assert B.elemIndex(ord("c"), b"abcabc") == Just(2)  #196 (line in Coconut source)
    assert B.elemIndexEnd(ord("c"), b"abcabc") == Just(5)  #197 (line in Coconut source)
    assert B.findIndex(((lambda _: _ > 200) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ > 200)), b"abc") == nothing  #198 (line in Coconut source)
    assert B.count(ord("a"), b"banana") == 3  #199 (line in Coconut source)
    assert B.indexMaybe(b"ab", 2) == nothing  #200 (line in Coconut source)
    assert B.takeEnd(2, b"abcd") == b"cd"  #201 (line in Coconut source)
    assert B.stripSuffix(b"cd", b"abcd") == Just(b"ab")  #202 (line in Coconut source)
    assert B.isValidUtf8("é".encode()) and not B.isValidUtf8(b"\xff")  #203 (line in Coconut source)
    assert B.transpose([b"abc", b"de"]) == [b"ad", b"be", b"c"]  #204 (line in Coconut source)
    assert B.sort(b"cab") == b"abc"  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring)  #175 (line in Coconut source)


def test_bytestring_char8(tmp_path: T.Any) -> None:  #208 (line in Coconut source)
    assert C.pack("hi there") == b"hi there"  #209 (line in Coconut source)
    assert C.unpack(b"hi") == "hi"  #210 (line in Coconut source)
    assert C.pack("Ł") == b"A"  # only the low 8 bits, as in Haskell  #211 (line in Coconut source)
    assert C.head(b"xyz") == "x"  #212 (line in Coconut source)
    assert C.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), b"abc") == b"ABC"  #213 (line in Coconut source)
    assert C.filter(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), b"a1b2") == b"ab"  #214 (line in Coconut source)
    assert C.words(b"  one two\nthree ") == [b"one", b"two", b"three"]  #215 (line in Coconut source)
    assert C.lines(b"a\nb\n") == [b"a", b"b"]  #216 (line in Coconut source)
    assert C.lines(b"a\n\nb") == [b"a", b"", b"b"]  #217 (line in Coconut source)
    assert C.unlines([b"a", b"b"]) == b"a\nb\n"  #218 (line in Coconut source)
    assert C.readInt(b"-42 rest") == Just((-42, b" rest"))  #219 (line in Coconut source)
    assert C.readInt(b"x") == nothing  #220 (line in Coconut source)
    assert C.split(",", b"a,b") == [b"a", b"b"]  #221 (line in Coconut source)
    assert C.find(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), b"ab3") == Just("3")  #222 (line in Coconut source)
    assert C.foldr(lambda c, acc: acc + c, "", b"abc") == "cba"  #223 (line in Coconut source)
    assert C.unfoldrN(2, lambda n: Just((str(n), n + 1)), 0) == (b"01", Just(2))  #224 (line in Coconut source)
    assert C.dropSpace(b"  x ") == b"x "  #225 (line in Coconut source)
    path = str(tmp_path / "data.bin")  #226 (line in Coconut source)
    from prelude.base.io import unIO  #227 (line in Coconut source)
    unIO(C.writeFile(path, b"\x00\xffabc"))  #228 (line in Coconut source)
    unIO(C.appendFile(path, b"!"))  #229 (line in Coconut source)
    assert unIO(B.readFile(path)) == b"\x00\xffabc!"  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring_char8)  #208 (line in Coconut source)
