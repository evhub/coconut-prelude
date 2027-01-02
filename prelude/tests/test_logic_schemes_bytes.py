#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae66ef64

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_logic_schemes_bytes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Logic, Data.Functor.Foldable, and Data.ByteString."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import copy  #3 (line in Coconut source)
import pickle  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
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
@_coconut_lazy_annotated  #31 (line in Coconut source)
def pythagorean() -> T.Generator[T.Any, T.Any, T.Any]:  #31 (line in Coconut source)
    c = yield L.choose(_count(1))  #32 (line in Coconut source)
    b = yield L.choose(range(1, c))  #33 (line in Coconut source)
    a = yield L.choose(range(1, b))  #34 (line in Coconut source)
    yield guard(a**2 + b**2 == c**2)  #35 (line in Coconut source)
    return (a, b, c)  #36 (line in Coconut source)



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
    assert (  #58 (line in Coconut source)
        L.observeAll(copy.copy(xs))  #59 (line in Coconut source)
        == L.observeAll(pickle.loads(pickle.dumps(xs)))  #60 (line in Coconut source)
        == [1, 2, 3])  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_basics)  #39 (line in Coconut source)


def test_logic_fairness() -> None:  #65 (line in Coconut source)
    nats = L.choose(_count())  #66 (line in Coconut source)
    assert L.observeMany(4, L.interleave(nats, L.choose("ab"))) == [0, "a", 1, "b"]  #67 (line in Coconut source)
    assert L.observeMany(6, (_coconut_op_U3e_U3e_U2d)(L.choose([0, 1]), (lambda s: L.choose(_count(s, 2))))) == [  #68 (line in Coconut source)
        0, 1, 2, 3, 4, 5]  #69 (line in Coconut source)
    # the logict docs' example: unfair bind never gets past the first branch
    odds = L.choose(_count(1, 2))  #72 (line in Coconut source)
    odds_plus = (lambda n: (bind)(odds, (lambda a: pure(a + n))))  #73 (line in Coconut source)
    even = (lambda x: pure(x) if x % 2 == 0 else empty)  #74 (line in Coconut source)
    assert L.observe((bind)((_coconut_op_U3e_U3e_U2d)(((alt)(L.asLogic(pure(0)), pure(1))), odds_plus), even)) == 2  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_fairness)  #65 (line in Coconut source)


def test_logic_pruning() -> None:  #78 (line in Coconut source)
    xs = L.choose([1, 2])  #79 (line in Coconut source)
    assert L.observeAll(L.ifte(xs, lambda x: pure(x * 10), pure(0))) == [10, 20]  #80 (line in Coconut source)
    assert L.observeAll(L.ifte(empty, pure, pure(0))) == [0,]  #81 (line in Coconut source)
    assert L.observeAll(L.once(L.choose(_count(7)))) == [7,]  #82 (line in Coconut source)
    assert L.observeAll(L.lnot(empty)) == [(),]  #83 (line in Coconut source)
    assert L.observeAll(L.lnot(xs)) == []  #84 (line in Coconut source)
    assert L.observeAll((bind)(L.msplit(xs), L.reflect)) == [1, 2]  #85 (line in Coconut source)
    assert L.observeAll(L.msplit(empty)) == [nothing,]  #86 (line in Coconut source)
    with pytest.raises(Exception, match="No answer"):  #87 (line in Coconut source)
        L.observe(empty)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_pruning)  #78 (line in Coconut source)


def test_logic_stack_safety() -> None:  #91 (line in Coconut source)
    limit = sys.getrecursionlimit()  #92 (line in Coconut source)
    sys.setrecursionlimit(400)  #93 (line in Coconut source)
    try:  #94 (line in Coconut source)
        assert (  #95 (line in Coconut source)
            L.observe((bind)(nats_from(0), (lambda x: pure(x) if x > 20000 else empty)))  #96 (line in Coconut source)
            == 20001)  #97 (line in Coconut source)
        assert len(L.observeMany(20000, (_coconut_op_U3e_U3e_U2d)(L.choose(_count()), pure))) == 20000  #99 (line in Coconut source)
        deep = reduce(  #100 (line in Coconut source)
            lambda m, _: (bind)(m, (lambda x: pure(x + 1))), range(20000), L.asLogic(pure(0)))  #101 (line in Coconut source)
        assert L.observe(deep) == 20000  #103 (line in Coconut source)
    finally:  #104 (line in Coconut source)
        sys.setrecursionlimit(limit)  #105 (line in Coconut source)


# Data.Functor.Foldable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_stack_safety)  #91 (line in Coconut source)


class _coconut_union_ExprF(_coconut.union_base):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Lit], _coconut.typing.Type[Add], _coconut.typing.Type[Mul]], ...]]'  #111 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExprF]]'  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        _coconut_union_variants = ('Lit', 'Add', 'Mul')  #111 (line in Coconut source)

    if TYPE_CHECKING:  #117 (line in Coconut source)
        def __fmap__(self: ExprF, f: _coconut.typing.Callable[[T.Any], T.Any]) -> ExprF:  # pyright: ignore[reportGeneralTypeIssues]  #117 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #117 (line in Coconut source)
                if _coconut.isinstance(self, Add) or _coconut.isinstance(self, Mul) or _coconut.isinstance(self, Lit):  #117 (line in Coconut source)
                    pass  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #117 (line in Coconut source)
            if _coconut.isinstance(self, Add):  #119 (line in Coconut source)
                a = self.a  #119 (line in Coconut source)
                b = self.b  #119 (line in Coconut source)
                return Add(f(a), f(b))  #119 (line in Coconut source)
            if _coconut.isinstance(self, Mul):  #120 (line in Coconut source)
                c = self.c  #120 (line in Coconut source)
                d = self.d  #120 (line in Coconut source)
                return Mul(f(c), f(d))  #120 (line in Coconut source)
            if _coconut.isinstance(self, Lit):  #121 (line in Coconut source)
                n = self.n  #121 (line in Coconut source)
                return Lit(n)  #121 (line in Coconut source)


            raise _coconut.NotImplementedError  #117 (line in Coconut source)
    else:  #117 (line in Coconut source)
        @_coconut_match_params('1 self, f', {"f": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'ExprF'}, classdict=_coconut.locals())  #117 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #117 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #117 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
            if not _coconut_match_check_0:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #119 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #119 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Add):  #119 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Add and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Add, 'Add', 2)  #119 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_1  #119 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #119 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #119 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_2[1]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_0 = True  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    a = _coconut_match_set_name_a  #119 (line in Coconut source)
                    b = _coconut_match_set_name_b  #119 (line in Coconut source)
                    f = _coconut_match_set_name_f  #119 (line in Coconut source)

                    return Add(f(a), f(b))  #119 (line in Coconut source)

            if not _coconut_match_check_0:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #120 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #120 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Mul):  #120 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Mul and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Mul, 'Mul', 2)  #120 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_4  #120 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #120 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_5[0]  #120 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_5[1]  #120 (line in Coconut source)
                            if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                _coconut_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_match_check_0:  #120 (line in Coconut source)
                    c = _coconut_match_set_name_c  #120 (line in Coconut source)
                    d = _coconut_match_set_name_d  #120 (line in Coconut source)
                    f = _coconut_match_set_name_f  #120 (line in Coconut source)

                    return Mul(f(c), f(d))  #120 (line in Coconut source)

            if not _coconut_match_check_0:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #121 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Lit):  #121 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Lit and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Lit, 'Lit', 1)  #121 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #121 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_7[0]  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_0 = True  #121 (line in Coconut source)
                if _coconut_match_check_0:  #121 (line in Coconut source)
                    n = _coconut_match_set_name_n  #121 (line in Coconut source)

                    return Lit(n)  #121 (line in Coconut source)



            if _coconut_match_check_0 is False:  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExprF = _coconut.class_named(_coconut_py_str('ExprF'))(_coconut_union_ExprF)  #111 (line in Coconut source)
class Lit(_coconut_union_ExprF, _coconut.NamedTuple("Lit", [("n", 'int')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('n',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        n: int  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #112 (line in Coconut source)
class Add(_coconut_union_ExprF, _coconut.NamedTuple("Add", [("a", 'T.Any'), ("b", 'T.Any')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('a', 'b')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        a: T.Any  #113 (line in Coconut source)
        b: T.Any  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #113 (line in Coconut source)
class Mul(_coconut_union_ExprF, _coconut.NamedTuple("Mul", [("c", 'T.Any'), ("d", 'T.Any')]), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('c', 'd')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        c: T.Any  #114 (line in Coconut source)
        d: T.Any  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c, d,) = _coconut.data_field_getters(2)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c', 'd'))  #114 (line in Coconut source)

if TYPE_CHECKING:  #111 (line in Coconut source)
    ExprF: _coconut.typing.TypeAlias = Lit | Add | Mul  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _coconut_union_ExprF.__union_variants__ = (Lit, Add, Mul)  #111 (line in Coconut source)
    _coconut_union_ExprF.__union__ = _coconut_union_ExprF  #111 (line in Coconut source)
    ExprF = _coconut_union_ExprF  #111 (line in Coconut source)

if TYPE_CHECKING:  #124 (line in Coconut source)
    def eval_alg(e: ExprF) -> int:  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(e, Add) or _coconut.isinstance(e, Mul) or _coconut.isinstance(e, Lit):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(e)  #124 (line in Coconut source)
        if _coconut.isinstance(e, Add):  #126 (line in Coconut source)
            _coconut_case_a_0 = e.a  #126 (line in Coconut source)
            _coconut_case_b_0 = e.b  #126 (line in Coconut source)
            return _coconut_case_a_0 + _coconut_case_b_0  #126 (line in Coconut source)
        if _coconut.isinstance(e, Mul):  #127 (line in Coconut source)
            _coconut_case_a_1 = e.c  #127 (line in Coconut source)
            _coconut_case_b_1 = e.d  #127 (line in Coconut source)
            return _coconut_case_a_1 * _coconut_case_b_1  #127 (line in Coconut source)
        if _coconut.isinstance(e, Lit):  #128 (line in Coconut source)
            n = e.n  #128 (line in Coconut source)
            return n  #128 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'ExprF', "return": 'int'})  #124 (line in Coconut source)
    def eval_alg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Add):  #126 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Add and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Add, 'Add', 2)  #126 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_9[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                a = _coconut_match_set_name_a  #126 (line in Coconut source)
                b = _coconut_match_set_name_b  #126 (line in Coconut source)

                return a + b  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Mul):  #127 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Mul and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Mul, 'Mul', 2)  #127 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #127 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[1]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                a = _coconut_match_set_name_a  #127 (line in Coconut source)
                b = _coconut_match_set_name_b  #127 (line in Coconut source)

                return a * b  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Lit):  #128 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Lit and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Lit, 'Lit', 1)  #128 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_13[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                n = _coconut_match_set_name_n  #128 (line in Coconut source)

                return n  #128 (line in Coconut source)



        if _coconut_match_check_1 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eval_alg', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




if TYPE_CHECKING:  #131 (line in Coconut source)
    def sum_alg(layer: T.Any) -> int:  #131 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, R.Cons, 'R.Cons', 2)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut.isinstance(layer, R.Cons):  #133 (line in Coconut source)
            h = _coconut.data_fields_tuple(_coconut.fields_of(R.Cons)(layer))[0]  #133 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(R.Cons)(layer))[1]  #133 (line in Coconut source)
            return h + t  #133 (line in Coconut source)
        return 0  #134 (line in Coconut source)


else:  #131 (line in Coconut source)
    @_coconut_match_params('1 layer', {"layer": 'T.Any', "return": 'int'})  #131 (line in Coconut source)
    def sum_alg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_2:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_14, R.Cons):  #133 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, R.Cons, 'R.Cons', 2)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_15[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_15[1]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_2 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #133 (line in Coconut source)
                        _coconut_match_check_2 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, R.Cons, 'R.Cons', 2, ())  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                h = _coconut_match_set_name_h  #133 (line in Coconut source)
                t = _coconut_match_set_name_t  #133 (line in Coconut source)

                return h + t  #133 (line in Coconut source)

        if not _coconut_match_check_2:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_2 = True  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)

                return 0  #134 (line in Coconut source)



        if not _coconut_match_check_2:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sum_alg', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #131 (line in Coconut source)




def test_recursion_schemes_folds() -> None:  #137 (line in Coconut source)
    expr = R.Fix(Add(R.Fix(Lit(2)), R.Fix(Mul(R.Fix(Lit(3)), R.Fix(Lit(4))))))  #138 (line in Coconut source)
    assert R.cata(eval_alg, expr) == 14  #139 (line in Coconut source)
    assert R.cata(sum_alg, [1, 2, 3]) == 6  #140 (line in Coconut source)
    assert R.cata(sum_alg, R.refix([1, 2, 3])) == 6  #141 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        _coconut_lambda_0 = (lambda layer: ([layer.tail[0],] + layer.tail[  #145 (line in Coconut source)
                        1  #146 (line in Coconut source)
                    ] if (isinstance)(layer, R.Cons) else []))  #147 (line in Coconut source)
    else:  #145 (line in Coconut source)
        def _coconut_lambda_0(layer):  #145 (line in Coconut source)
            return [layer.tail[0],] + layer.tail[  #145 (line in Coconut source)
                            1  #146 (line in Coconut source)
                        ] if (isinstance)(layer, R.Cons) else []  #147 (line in Coconut source)

    assert (  #142 (line in Coconut source)
        R.para((  #143 (line in Coconut source)
                ((lambda layer: ([layer.tail[0],] + layer.tail[  #145 (line in Coconut source)
                    1  #146 (line in Coconut source)
                ] if (isinstance)(layer, R.Cons) else [])) if TYPE_CHECKING else _coconut_lambda_0)),  #147 (line in Coconut source)
            [1, 2, 3])  #149 (line in Coconut source)
        == [[2, 3], [3,], []])  #151 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        _coconut_lambda_1 = (lambda m: ((m.x[0] + 1) * m.x[1] if (isinstance)(m, Just) else 1))  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        def _coconut_lambda_1(m):  #154 (line in Coconut source)
            return (m.x[0] + 1) * m.x[1] if (isinstance)(m, Just) else 1  #154 (line in Coconut source)

    assert (  #153 (line in Coconut source)
        R.para((((lambda m: ((m.x[0] + 1) * m.x[1] if (isinstance)(m, Just) else 1)) if TYPE_CHECKING else _coconut_lambda_1)), 5)  #154 (line in Coconut source)
        == 120)  #155 (line in Coconut source)

    if TYPE_CHECKING:  #158 (line in Coconut source)
        def fib_alg(m: T.Any) -> int:  #158 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, R.Cofree, 'R.Cofree', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
            if _coconut.isinstance(m, Just) and _coconut.bool():  #160 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(m))[0]  #160 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, R.Cofree)  #160 (line in Coconut source)
                _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(R.Cofree)(_coconut_case_item_0))[1]  #160 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Just)  #160 (line in Coconut source)
                _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #160 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, R.Cofree)  #160 (line in Coconut source)
                a = _coconut.data_fields_tuple(_coconut.fields_of(R.Cofree)(_coconut_case_item_0))[0]  #160 (line in Coconut source)
                b = _coconut.data_fields_tuple(_coconut.fields_of(R.Cofree)(_coconut_case_item_2))[0]  #160 (line in Coconut source)
                return a + b  #160 (line in Coconut source)
            if _coconut.isinstance(m, Just):  #161 (line in Coconut source)
                return 1  #161 (line in Coconut source)
            return 0  #162 (line in Coconut source)

    else:  #158 (line in Coconut source)
        @_coconut_match_params('1 m', {"m": 'T.Any', "return": 'int'}, closure={"T": lambda: T, "int": lambda: int})  #158 (line in Coconut source)
        def fib_alg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #158 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
            if not TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_sentinel  #158 (line in Coconut source)
            if not _coconut_match_check_3:  #160 (line in Coconut source)
                if not TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 1 else False  #160 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #160 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0]  #160 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #160 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #160 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_16[0]  #160 (line in Coconut source)
                                if _coconut_isinstance(_coconut_match_temp_18, R.Cofree):  #160 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, R.Cofree, 'R.Cofree', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                                    if _coconut_match_temp_19 is not None:  #160 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_19[0]  #160 (line in Coconut source)
                                        _coconut_match_temp_20 = _coconut_match_temp_19[1]  #160 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_20, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
                                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                                            if _coconut_match_temp_21 is not None:  #160 (line in Coconut source)
                                                _coconut_match_temp_22 = _coconut_match_temp_21[0]  #160 (line in Coconut source)
                                                if _coconut_isinstance(_coconut_match_temp_22, R.Cofree):  #160 (line in Coconut source)
                                                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, R.Cofree, 'R.Cofree', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                                                    if _coconut_match_temp_23 is not None:  #160 (line in Coconut source)
                                                        _coconut_match_set_name_b = _coconut_match_temp_23[0]  #160 (line in Coconut source)
                                                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                                            _coconut_match_check_3 = True  #160 (line in Coconut source)
                                                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #160 (line in Coconut source)
                                                        _coconut_match_check_3 = None  #160 (line in Coconut source)
                                                        _coconut_match_left_out_1 = (_coconut_match_temp_22, R.Cofree, 'R.Cofree', 2, ())  #160 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #160 (line in Coconut source)
                                                _coconut_match_check_3 = None  #160 (line in Coconut source)
                                                _coconut_match_left_out_1 = (_coconut_match_temp_20, Just, 'Just', 1, ())  #160 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #160 (line in Coconut source)
                                        _coconut_match_check_3 = None  #160 (line in Coconut source)
                                        _coconut_match_left_out_1 = (_coconut_match_temp_18, R.Cofree, 'R.Cofree', 2, ())  #160 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #160 (line in Coconut source)
                                _coconut_match_check_3 = None  #160 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #160 (line in Coconut source)
                    if _coconut_match_check_3:  #160 (line in Coconut source)
                        a = _coconut_match_set_name_a  #160 (line in Coconut source)
                        b = _coconut_match_set_name_b  #160 (line in Coconut source)

                        return a + b  #160 (line in Coconut source)

            if not _coconut_match_check_3:  #161 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #161 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[0]  #161 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #161 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #161 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #161 (line in Coconut source)
                                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                    _coconut_match_check_3 = True  #161 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #161 (line in Coconut source)
                                _coconut_match_check_3 = None  #161 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #161 (line in Coconut source)
                    if _coconut_match_check_3:  #161 (line in Coconut source)

                        return 1  #161 (line in Coconut source)

            if not _coconut_match_check_3:  #162 (line in Coconut source)
                if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_3 = True  #162 (line in Coconut source)
                if _coconut_match_check_3:  #162 (line in Coconut source)

                    return 0  #162 (line in Coconut source)


            if not _coconut_match_check_3:  #158 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def fib_alg', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #158 (line in Coconut source)




    assert [R.histo(fib_alg, n) for n in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]  #164 (line in Coconut source)
    tree = Node(1, [Node(2, [Node(4),]), Node(3)])  #165 (line in Coconut source)
    assert R.cata(lambda layer: layer.rootLabel + sum(layer.subForest), tree) == 10  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion_schemes_folds)  #137 (line in Coconut source)


def test_recursion_schemes_unfolds() -> None:  #169 (line in Coconut source)
    range_coalg = (lambda n: R.Nil() if n == 0 else R.Cons(n, n - 1))  #170 (line in Coconut source)
    assert R.ana(range_coalg, 5) == [5, 4, 3, 2, 1]  #171 (line in Coconut source)
    assert R.ana(lambda n: nothing if n == 0 else Just(n - 1), 7) == 7  #172 (line in Coconut source)
    assert R.hylo(sum_alg, range_coalg, 100) == 5050  #173 (line in Coconut source)

    if TYPE_CHECKING:  #175 (line in Coconut source)
        @_coconut_tco  #175 (line in Coconut source)
        def insert_coalg(x: int, xs: T.List[int]) -> R.ListF:  #175 (line in Coconut source)

            _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #177 (line in Coconut source)
            if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 0:  #177 (line in Coconut source)
                return R.Cons(x, Left([]))  #177 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #178 (line in Coconut source)
            _coconut_case_item_3 = xs  #178 (line in Coconut source)
            if _coconut.bool():  #178 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #178 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_3) >= 1  #178 (line in Coconut source)
                _coconut_case_y_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)
                _coconut_case_ys_0 = _coconut.list(_coconut_case_item_3)[1:]  #178 (line in Coconut source)
                if x <= _coconut_case_y_0:  #178 (line in Coconut source)
                    return R.Cons(x, Left([_coconut_case_y_0,] + _coconut_case_ys_0))  #178 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #179 (line in Coconut source)
            if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #179 (line in Coconut source)
                _coconut_case_y_1 = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
                _coconut_case_ys_1 = _coconut.list(xs)[1:]  #179 (line in Coconut source)
                return R.Cons(_coconut_case_y_1, Right(_coconut_case_ys_1))  #179 (line in Coconut source)

            raise _coconut.NotImplementedError  #175 (line in Coconut source)
    else:  #175 (line in Coconut source)
        @_coconut_tco  #175 (line in Coconut source)
        @_coconut_match_params('2 x, xs', {"x": 'int', "xs": 'T.List[int]', "return": 'R.ListF'}, closure={"int": lambda: int, "T": lambda: T, "R": lambda: R})  #175 (line in Coconut source)
        def insert_coalg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #175 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
            if not _coconut_match_check_4:  #177 (line in Coconut source)
                if not TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #177 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #177 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #177 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[1]  #177 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 0):  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_4 = True  #177 (line in Coconut source)
                    if _coconut_match_check_4:  #177 (line in Coconut source)
                        x = _coconut_match_set_name_x  #177 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #177 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                        return _coconut_tail_call_of(R.Cons)(x, Left([]))  #177 (line in Coconut source)

            if not _coconut_match_check_4:  #178 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #178 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #178 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[1]  #178 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) >= 1):  #178 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_27[0]  #178 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.list(_coconut_match_temp_27)[1:]  #178 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_28  #178 (line in Coconut source)
                            if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                _coconut_match_check_4 = True  #178 (line in Coconut source)
                    if _coconut_match_check_4:  #178 (line in Coconut source)
                        x = _coconut_match_set_name_x  #178 (line in Coconut source)
                        y = _coconut_match_set_name_y  #178 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #178 (line in Coconut source)
                        if x <= y:  #178 (line in Coconut source)
                            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #178 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, [y] + ys if x <= y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                            return _coconut_tail_call_of(R.Cons)(x, Left([y,] + ys))  #178 (line in Coconut source)
                        else:  #178 (line in Coconut source)
                            _coconut_match_check_4 = False  #178 (line in Coconut source)
                            if not TYPE_CHECKING:  #178 (line in Coconut source)
                                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #178 (line in Coconut source)

            if not _coconut_match_check_4:  #179 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #179 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #179 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[1]  #179 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #179 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_29[0]  #179 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_29)[1:]  #179 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_30  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_4 = True  #179 (line in Coconut source)
                    if _coconut_match_check_4:  #179 (line in Coconut source)
                        x = _coconut_match_set_name_x  #179 (line in Coconut source)
                        y = _coconut_match_set_name_y  #179 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #179 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #179 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, [y] + ys)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)

                        return _coconut_tail_call_of(R.Cons)(y, Right(ys))  #179 (line in Coconut source)


            if _coconut_match_check_4 is False:  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def insert_coalg', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




    assert R.apo(_coconut_partial(insert_coalg, 3), [1, 2, 4, 5]) == [1, 2, 3, 4, 5]  #181 (line in Coconut source)
    assert R.ana(lambda n: R.NodeF(n, [2 * n, 2 * n + 1] if n < 2 else []), 1) == Node(  #182 (line in Coconut source)
        1, [Node(2), Node(3)])  #183 (line in Coconut source)
    assert R.project([1, 2]) == R.Cons(1, [2,])  #185 (line in Coconut source)
    assert R.embed(R.Cons(0, [1,])) == [0, 1]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion_schemes_unfolds)  #169 (line in Coconut source)


def test_recursion_schemes_stack_safety() -> None:  #189 (line in Coconut source)
    deep = reduce(  #190 (line in Coconut source)
        lambda acc, i: R.Fix(Add(R.Fix(Lit(i)), acc)), range(20000), R.Fix(Lit(0)))  #191 (line in Coconut source)
    assert R.cata(eval_alg, deep) == sum(range(20000))  #193 (line in Coconut source)
    assert len(R.ana(lambda n: R.Nil() if n == 0 else R.Cons(n, n - 1), 20000)) == 20000  #194 (line in Coconut source)


# Data.ByteString:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion_schemes_stack_safety)  #189 (line in Coconut source)


def test_bytestring() -> None:  #200 (line in Coconut source)
    assert B.pack([104, 105]) == b"hi"  #201 (line in Coconut source)
    assert B.unpack(b"hi") == [104, 105]  #202 (line in Coconut source)
    assert B.head(b"abc") == 97  #203 (line in Coconut source)
    assert B.uncons(b"ab") == Just((97, b"b"))  #204 (line in Coconut source)
    assert B.uncons(b"") == nothing  #205 (line in Coconut source)
    assert B.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), b"HAL") == b"IBM"  #206 (line in Coconut source)
    assert B.intersperse(44, b"abc") == b"a,b,c"  #207 (line in Coconut source)
    assert B.split(ord(","), b"a,b,,c") == [b"a", b"b", b"", b"c"]  #208 (line in Coconut source)
    assert B.split(ord(","), b"") == []  #209 (line in Coconut source)
    assert B.splitWith(((lambda _: _ in b" ,") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in b" ,")), b"a b,c") == [b"a", b"b", b"c"]  #210 (line in Coconut source)
    assert B.breakSubstring(b"::", b"key::value") == (b"key", b"::value")  #211 (line in Coconut source)
    assert B.span(((lambda _: _ < 100) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ < 100)), b"abcdef") == (b"abc", b"def")  #212 (line in Coconut source)
    assert B.spanEnd(((lambda _: _ > 100) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ > 100)), b"abcdef") == (b"abcd", b"ef")  #213 (line in Coconut source)
    assert B.group(b"aabccc") == [b"aa", b"b", b"ccc"]  #214 (line in Coconut source)
    assert B.foldr(lambda w, acc: acc + [w,], [], b"ab") == [98, 97]  #215 (line in Coconut source)
    assert B.scanl((_coconut.operator.add), 0, b"\x01\x02\x03") == b"\x00\x01\x03\x06"  #216 (line in Coconut source)
    assert B.mapAccumL(lambda acc, w: (acc + w, w * 2), 0, b"\x01\x02") == (3, b"\x02\x04")  #217 (line in Coconut source)
    assert B.unfoldr(lambda n: Just((n, n + 1)) if n < 3 else nothing, 0) == b"\x00\x01\x02"  #218 (line in Coconut source)
    assert B.unfoldrN(2, lambda n: Just((n, n + 1)), 0) == (b"\x00\x01", Just(2))  #219 (line in Coconut source)
    assert B.unfoldrN(5, lambda n: Just((n, n + 1)) if n < 3 else nothing, 0) == (  #220 (line in Coconut source)
        b"\x00\x01\x02", nothing)  #221 (line in Coconut source)
    assert B.elemIndex(ord("c"), b"abcabc") == Just(2)  #223 (line in Coconut source)
    assert B.elemIndexEnd(ord("c"), b"abcabc") == Just(5)  #224 (line in Coconut source)
    assert B.findIndex(((lambda _: _ > 200) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ > 200)), b"abc") == nothing  #225 (line in Coconut source)
    assert B.count(ord("a"), b"banana") == 3  #226 (line in Coconut source)
    assert B.indexMaybe(b"ab", 2) == nothing  #227 (line in Coconut source)
    assert B.takeEnd(2, b"abcd") == b"cd"  #228 (line in Coconut source)
    assert B.stripSuffix(b"cd", b"abcd") == Just(b"ab")  #229 (line in Coconut source)
    assert B.isValidUtf8("é".encode()) and not B.isValidUtf8(b"\xff")  #230 (line in Coconut source)
    assert B.transpose([b"abc", b"de"]) == [b"ad", b"be", b"c"]  #231 (line in Coconut source)
    assert B.sort(b"cab") == b"abc"  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring)  #200 (line in Coconut source)


def test_bytestring_char8(tmp_path: T.Any) -> None:  #235 (line in Coconut source)
    assert C.pack("hi there") == b"hi there"  #236 (line in Coconut source)
    assert C.unpack(b"hi") == "hi"  #237 (line in Coconut source)
    assert C.pack("Ł") == b"A"  # only the low 8 bits, as in Haskell  #238 (line in Coconut source)
    assert C.head(b"xyz") == "x"  #239 (line in Coconut source)
    assert C.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), b"abc") == b"ABC"  #240 (line in Coconut source)
    assert C.filter(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), b"a1b2") == b"ab"  #241 (line in Coconut source)
    assert C.words(b"  one two\nthree ") == [b"one", b"two", b"three"]  #242 (line in Coconut source)
    assert C.lines(b"a\nb\n") == [b"a", b"b"]  #243 (line in Coconut source)
    assert C.lines(b"a\n\nb") == [b"a", b"", b"b"]  #244 (line in Coconut source)
    assert C.unlines([b"a", b"b"]) == b"a\nb\n"  #245 (line in Coconut source)
    assert C.readInt(b"-42 rest") == Just((-42, b" rest"))  #246 (line in Coconut source)
    assert C.readInt(b"x") == nothing  #247 (line in Coconut source)
    assert C.split(",", b"a,b") == [b"a", b"b"]  #248 (line in Coconut source)
    assert C.find(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), b"ab3") == Just("3")  #249 (line in Coconut source)
    assert C.foldr(lambda c, acc: acc + c, "", b"abc") == "cba"  #250 (line in Coconut source)
    assert C.unfoldrN(2, lambda n: Just((str(n), n + 1)), 0) == (b"01", Just(2))  #251 (line in Coconut source)
    assert C.dropSpace(b"  x ") == b"x "  #252 (line in Coconut source)
    path = str(tmp_path / "data.bin")  #253 (line in Coconut source)
    from prelude.base.io import unIO  #254 (line in Coconut source)
    unIO(C.writeFile(path, b"\x00\xffabc"))  #255 (line in Coconut source)
    unIO(C.appendFile(path, b"!"))  #256 (line in Coconut source)
    assert unIO(B.readFile(path)) == b"\x00\xffabc!"  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring_char8)  #235 (line in Coconut source)
