#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac45ccc4

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_memo_combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.MemoCombinators."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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

import prelude.Data.MemoCombinators as Memo  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.tests.helpers import raised  #7 (line in Coconut source)


def _counted(func: T.Any) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #10 (line in Coconut source)
    """A function that notes what it's called with, and the notes."""  #11 (line in Coconut source)
    calls: T.List[T.Any] = []  #12 (line in Coconut source)

    @_coconut_tco  #14 (line in Coconut source)
    def noted(*args) -> T.Any:  #14 (line in Coconut source)
        calls.append(args)  # NOQA (counting calls is the point)  #15 (line in Coconut source)
        return _coconut_tail_call_of(func)(*args)  #16 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(noted, None, lambda: {"T": lambda: T})  #14 (line in Coconut source)


    return (noted, calls)  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counted)  #10 (line in Coconut source)


def _calls(memo: T.Any, func: T.Any, *arguments: T.Any) -> T.List[T.Any]:  #21 (line in Coconut source)
    """What func is called with when its memoized version gets each of the arguments, twice."""  #22 (line in Coconut source)
    noted, calls = _counted(func)  #23 (line in Coconut source)
    remembered = memo(noted)  #24 (line in Coconut source)
    twice = [*arguments, *arguments]  #25 (line in Coconut source)
    assert [remembered(*args) for args in twice] == [func(*args) for args in twice]  #26 (line in Coconut source)
    return calls  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calls)  #21 (line in Coconut source)


def test_recursion() -> None:  #30 (line in Coconut source)
    @Memo.integral  #31 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int})  #32 (line in Coconut source)
    def fib(n: int) -> int:  #32 (line in Coconut source)
        return n if n < 2 else fib(n - 1) + fib(n - 2)  #32 (line in Coconut source)


    assert fib(100) == 354224848179261915075  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion)  #30 (line in Coconut source)


def test_combinators() -> None:  #37 (line in Coconut source)
    assert _calls(Memo.bool, (_coconut.operator.not_), (True,), (False,)) == [(True,), (False,)]  #38 (line in Coconut source)
    assert _calls(Memo.memo2(Memo.char, Memo.integral), (_coconut.operator.mul), ("a", 2), ("a", 3)) == [  #39 (line in Coconut source)
        ("a", 2),  #40 (line in Coconut source)
        ("a", 3)]  #41 (line in Coconut source)
    assert (  #43 (line in Coconut source)
        _calls(Memo.memo3(*[Memo.integral,] * 3), lambda x, y, z: x + y * z, (1, 2, 3))  #44 (line in Coconut source)
        == [(1, 2, 3),])  #45 (line in Coconut source)
    assert _calls(Memo.pair(Memo.char, Memo.char), "".join, (("a", "b"),), (("b", "a"),)) == [  #47 (line in Coconut source)
        (("a", "b"),), (("b", "a"),)]  #48 (line in Coconut source)
    # (an argument that isn't hashable)
    assert _calls(Memo.list(Memo.integral), sum, ([1, 2],), ([],), ([1,],)) == [([1, 2],), ([],), ([1,],)]  #51 (line in Coconut source)
    assert _calls(Memo.list(Memo.list(Memo.char)), len, ([["a",], []],)) == [  #56 (line in Coconut source)
        ([["a",], []],),]  #57 (line in Coconut source)
    assert len(_calls(Memo.list(Memo.integral), len, (range(5000),))) == 1  #59 (line in Coconut source)
    assert _calls(Memo.boundedList(1, Memo.integral), sum, ([1,],), ([1, 2],)) == [([1,]  #60 (line in Coconut source)
        ,), ([1, 2],), ([1, 2],)]  #61 (line in Coconut source)
    either = Memo.either(Memo.integral, Memo.char)  #63 (line in Coconut source)
    assert _calls(either, repr, (Left(1),), (Right("a"),)) == [(Left(1),), (Right("a"),)]  #64 (line in Coconut source)
    assert _calls(Memo.maybe(Memo.integral), repr, (nothing,), (Just(1),)) == [  #65 (line in Coconut source)
        (nothing,),  #66 (line in Coconut source)
        (Just(1),)]  #67 (line in Coconut source)
    assert _calls(Memo.unit, len, ((),)) == [((),),]  #69 (line in Coconut source)
    by_digits = Memo.wrap(int, str, Memo.char)  #70 (line in Coconut source)
    assert _calls(by_digits, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (12,)) == [(12,),]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combinators)  #37 (line in Coconut source)


def test_ranges() -> None:  #74 (line in Coconut source)
    assert _calls(Memo.arrayRange((0, 1)), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (0,), (5,)) == [(0,), (5,), (5,)]  #75 (line in Coconut source)
    even = Memo.switch(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ())), ((_coconut.operator.not_), 0, False)), Memo.integral, ident)  #76 (line in Coconut source)
    assert _calls(even, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (0,), (1,)) == [(0,), (1,), (1,)]  #77 (line in Coconut source)
    tables = Memo.chunks(Memo.unsafeArrayRange, [(0, 3), (10, 13)])  #78 (line in Coconut source)
    assert _calls(tables, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (1,), (11,)) == [(1,), (11,)]  #79 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: tables(ident)(5)), IndexError)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ranges)  #74 (line in Coconut source)
