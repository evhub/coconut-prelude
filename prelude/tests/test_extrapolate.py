#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8af82285

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_extrapolate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Test.Extrapolate, whose examples, and what they print, are from the extrapolate package.
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import Nothing  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.Data.Express import unfoldApp  #9 (line in Coconut source)
from prelude.Data.Express import val  #9 (line in Coconut source)
from prelude.Data.List import nub  #10 (line in Coconut source)
from prelude.Data.List import sort  #10 (line in Coconut source)
from prelude.Data.List import union  #10 (line in Coconut source)
from prelude.Data.Maybe import isJust  #11 (line in Coconut source)
from prelude.Test.Extrapolate import check  #12 (line in Coconut source)
from prelude.Test.Extrapolate import checkFor  #12 (line in Coconut source)
from prelude.Test.Extrapolate import checkResult  #12 (line in Coconut source)
from prelude.Test.Extrapolate import checkResultFor  #12 (line in Coconut source)
from prelude.Test.Extrapolate import constant  #12 (line in Coconut source)
from prelude.Test.Extrapolate import counterExampleWithGeneralizations  #12 (line in Coconut source)
from prelude.Test.Extrapolate import Expr  #12 (line in Coconut source)
import pytest  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def _checked(capsys: T.Any, prop: T.Any, **options: T.Any) -> _coconut.typing.Sequence[str]:  #24 (line in Coconut source)
    """What check prints, as paragraphs."""  #25 (line in Coconut source)
    unIO(check(prop, **options))  #26 (line in Coconut source)
    return _coconut_tail_call_of(capsys.readouterr().out.strip().split)("\n\n")  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #24 (line in Coconut source)


def _failed(after: int, example: str, *more: str) -> _coconut.typing.Sequence[str]:  #30 (line in Coconut source)
    return [f"*** Failed! Falsifiable (after {after} tests):\n{example}", *more]  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #30 (line in Coconut source)


def _general(shown: str) -> str:  #34 (line in Coconut source)
    return f"Generalization:\n{shown}"  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_general)  #34 (line in Coconut source)


def _conditional(shown: str) -> str:  #37 (line in Coconut source)
    return f"Conditional Generalization:\n{shown}"  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conditional)  #37 (line in Coconut source)


def _is_prefix(xs: T.Any, ys: T.Any) -> bool:  #40 (line in Coconut source)
    return ys[:len(xs)] == xs  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_prefix)  #40 (line in Coconut source)


def _coconut_lambda_0(x: int, y: int):  #46 (line in Coconut source)
    return x + y == y + x  #46 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #43 (line in Coconut source)



def _coconut_lambda_1(x: int, y: int, z: int):  #47 (line in Coconut source)
    return x * (y * z) == (x * y) * z  #47 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #43 (line in Coconut source)



def _coconut_lambda_2(xs: _coconut.typing.Sequence[int]):  #48 (line in Coconut source)
    return sort(sort(xs)) == sort(xs)  #48 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2)  #43 (line in Coconut source)



@_coconut_tco  #43 (line in Coconut source)
def _coconut_lambda_3(xs: _coconut.typing.Sequence[int], ys: _coconut.typing.Sequence[int]):  #49 (line in Coconut source)
    return _coconut_tail_call_of(_is_prefix)(xs, [*xs, *ys])  #49 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #43 (line in Coconut source)



@pytest.mark.parametrize(  #43 (line in Coconut source)
    "prop", [  #44 (line in Coconut source)
        (_coconut_lambda_0), (_coconut_lambda_1), (_coconut_lambda_2), (_coconut_lambda_3)])  #46 (line in Coconut source)
@_coconut_lazy_annotated  #52 (line in Coconut source)
def test_properties_that_hold(capsys: T.Any, prop: T.Any) -> None:  #52 (line in Coconut source)
    assert _checked(capsys, prop) == ["+++ OK, passed 500 tests.",]  #53 (line in Coconut source)



def test_exhausted(capsys: T.Any) -> None:  #56 (line in Coconut source)
    def _coconut_lambda_4(p: bool, q: bool):  #57 (line in Coconut source)
        return (p and q) == (q and p)  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"bool": lambda: bool})  #57 (line in Coconut source)



    assert _checked(capsys, _coconut_lambda_4) == [  #57 (line in Coconut source)
        "+++ OK, passed 4 tests (exhausted).",]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exhausted)  #56 (line in Coconut source)


def _coconut_lambda_5(x: int):  #65 (line in Coconut source)
    return x + 1 == x  #65 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5)  #62 (line in Coconut source)



def _coconut_lambda_6(x: int, y: int):  #62 (line in Coconut source)
    return x != y  #62 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6)  #62 (line in Coconut source)



def _coconut_lambda_7(x: int, y: int, z: int):  #68 (line in Coconut source)
    return x != y and y != z  #68 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7)  #62 (line in Coconut source)



def _coconut_lambda_8(p: (_coconut.typing.Tuple[int, int])):  #62 (line in Coconut source)
    return p[0] != p[1]  #62 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8)  #62 (line in Coconut source)



def _coconut_lambda_9(p: (_coconut.typing.Tuple[int, int, int])):  #74 (line in Coconut source)
    return p[0] != p[1] and p[1] != p[2]  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9)  #62 (line in Coconut source)



@pytest.mark.parametrize(  #62 (line in Coconut source)
    "prop, example, generalizations", [  #63 (line in Coconut source)
        ((_coconut_lambda_5), "0", ["_",]), ((_coconut_lambda_6)  #65 (line in Coconut source)
        , "0 0", ["x x",]), ((_coconut_lambda_7),  #66 (line in Coconut source)
            "0 0 0",  #69 (line in Coconut source)
            ["_ x x", "x x _"]), ((_coconut_lambda_8)  #70 (line in Coconut source)
        , "(0,0)", ["(x,x)",]), ((_coconut_lambda_9),  #72 (line in Coconut source)
            "(0,0,0)",  #75 (line in Coconut source)
            ["(_,x,x)", "(x,x,_)"])])  #76 (line in Coconut source)
@_coconut_lazy_annotated  #80 (line in Coconut source)
def test_ints(capsys: T.Any, prop: T.Any, example: str, generalizations: _coconut.typing.Sequence[str]) -> None:  #80 (line in Coconut source)
    assert _checked(capsys, prop) == _failed(  #81 (line in Coconut source)
        1, example, *map(_general, generalizations))  #82 (line in Coconut source)



def _coconut_lambda_10(xs: _coconut.typing.Sequence[int], ys: _coconut.typing.Sequence[int]):  #90 (line in Coconut source)
    return list(union(xs, ys)) == list(union(ys, xs))  #90 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10)  #86 (line in Coconut source)



def _coconut_lambda_11(xs: _coconut.typing.Sequence[int]):  #100 (line in Coconut source)
    return xs[::-1] == xs  #100 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11)  #86 (line in Coconut source)



def _coconut_lambda_12(xs: _coconut.typing.Sequence[int]):  #105 (line in Coconut source)
    return nub(xs) == xs  #105 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12)  #86 (line in Coconut source)



def _coconut_lambda_13(xs: _coconut.typing.Sequence[int]):  #110 (line in Coconut source)
    return not xs  #110 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_13)  #86 (line in Coconut source)



@_coconut_tco  #86 (line in Coconut source)
def _coconut_lambda_14(xs: _coconut.typing.Sequence[int], ys: _coconut.typing.Sequence[int]):  #115 (line in Coconut source)
    return _coconut_tail_call_of(_is_prefix)([*xs, *ys], xs)  #115 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14)  #86 (line in Coconut source)



@pytest.mark.parametrize(  #86 (line in Coconut source)
    "prop, tests, shown", [(  #87 (line in Coconut source)
            (_coconut_lambda_10),  #90 (line in Coconut source)
            4, [  #91 (line in Coconut source)
                "[] [0,0]",  #93 (line in Coconut source)
                _general("xs (x:x:xs)"),  #94 (line in Coconut source)
                _general("[] (x:x:_)"),  #95 (line in Coconut source)
                _conditional("xs (_:xs)  when  xs /= []")]), ((_coconut_lambda_11),  #96 (line in Coconut source)
            6,  #101 (line in Coconut source)
            ["[0,1]", _conditional("[x,y]  when  x /= y")]), ((_coconut_lambda_12),  #102 (line in Coconut source)
            3,  #106 (line in Coconut source)
            ["[0,0]", _general("x:x:_"), _conditional("x:xs  when  elem x xs")]), ((_coconut_lambda_13),  #107 (line in Coconut source)
            2,  #111 (line in Coconut source)
            ["[0]", _general("_:_"), _conditional("xs  when  xs /= []")]), ((_coconut_lambda_14),  #112 (line in Coconut source)
            2,  #116 (line in Coconut source)
            ["[] [0]", _general("_ (_:_)"), _conditional("_ xs  when  xs /= []")])])  #117 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
def test_lists(capsys: T.Any, prop: T.Any, tests: int, shown: _coconut.typing.Sequence[str]) -> None:  #121 (line in Coconut source)
    assert _checked(capsys, prop) == _failed(tests, *shown)  #122 (line in Coconut source)



def _sorted_once(xs: T.Any) -> T.Any:  #125 (line in Coconut source)
    """A faulty sort, which loses what's repeated."""  #126 (line in Coconut source)
    return [  #127 (line in Coconut source)
        *_sorted_once([x for x in xs if x < xs[0]]),  #128 (line in Coconut source)
        xs[0],  #129 (line in Coconut source)
        *_sorted_once([x for x in xs if x > xs[0]])  #130 (line in Coconut source)
        ] if xs else []  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_once)  #125 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _count(x: T.Any, xs: T.Any) -> int:  #134 (line in Coconut source)
    return _coconut_tail_call_of(list(xs).count)(x)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #134 (line in Coconut source)


def test_sorting(capsys: T.Any) -> None:  #137 (line in Coconut source)
    def _coconut_lambda_15(x: int, xs: _coconut.typing.Sequence[int]):  #138 (line in Coconut source)
        return _count(x, _sorted_once(xs)) == _count(x, xs)  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #138 (line in Coconut source)



    prop = (_coconut_lambda_15)  #138 (line in Coconut source)
    assert _checked(capsys, prop) == _failed(  #139 (line in Coconut source)
        4, "0 [0,0]", _general("x (x:x:_)"), _conditional("x (x:xs)  when  elem x xs"))  #140 (line in Coconut source)
    def _coconut_lambda_16(p: bool, ps: _coconut.typing.Sequence[bool]):  #142 (line in Coconut source)
        return _sorted_once(ps).count(p) == ps.count(p)  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16, None, lambda: {"bool": lambda: bool, "_coconut": lambda: _coconut})  #142 (line in Coconut source)



    bools = (_coconut_lambda_16)  #142 (line in Coconut source)
    assert _checked(capsys, bools, maxTests=99) == _failed(  #143 (line in Coconut source)
        7,  #144 (line in Coconut source)
        "False [False,False]",  #145 (line in Coconut source)
        _general("p (p:p:_)"),  #146 (line in Coconut source)
        _conditional("p (p:ps)  when  elem p ps"))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sorting)  #137 (line in Coconut source)


def test_background(capsys: T.Any) -> None:  #151 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[int]], bool]  #152 (line in Coconut source)
    has_dups = constant("hasDups", (lambda xs: nub(xs) != xs), _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[int]], bool]', _coconut_type_expr_0])  #152 (line in Coconut source)
    def _coconut_lambda_17(xs: _coconut.typing.Sequence[int]):  #154 (line in Coconut source)
        return nub(xs) == xs  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_17, None,  #153 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #154 (line in Coconut source)



    assert _checked(  #153 (line in Coconut source)
        capsys, (_coconut_lambda_17), background=[has_dups,]  #154 (line in Coconut source)
        ) == _failed(3, "[0,0]", _general("x:x:_"), _conditional("xs  when  hasDups xs"))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_background)  #151 (line in Coconut source)


class _coconut_union_Exp(_coconut.union_base):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    if TYPE_CHECKING:  #158 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[C], _coconut.typing.Type[Add], _coconut.typing.Type[Div]], ...]]'  #158 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Exp]]'  #158 (line in Coconut source)
    else:  #158 (line in Coconut source)
        _coconut_union_variants = ('C', 'Add', 'Div')  #158 (line in Coconut source)

    @staticmethod  #163 (line in Coconut source)
    def __background__() -> _coconut.typing.Sequence[Expr]:  #164 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Exp], bool]  #165 (line in Coconut source)
        return [constant("noDiv0", _no_division_by_0, _coconut.Annotated['_coconut.typing.Callable[[Exp], bool]', _coconut_type_expr_1]),]  #165 (line in Coconut source)


    @staticmethod  #167 (line in Coconut source)
    def __variableName__() -> str:  #168 (line in Coconut source)
        return "e1"  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #158 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Exp = _coconut.class_named(_coconut_py_str('Exp'))(_coconut_union_Exp)  #158 (line in Coconut source)
class C(_coconut_union_Exp, _coconut.NamedTuple("C", [("n", 'int')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('n',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        n: int  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #159 (line in Coconut source)
class Add(_coconut_union_Exp, _coconut.NamedTuple("Add", [("x", 'Exp'), ("y", 'Exp')]), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('x', 'y')  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        x: Exp  #160 (line in Coconut source)
        y: Exp  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #160 (line in Coconut source)
class Div(_coconut_union_Exp, _coconut.NamedTuple("Div", [("x", 'Exp'), ("y", 'Exp')]), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('x', 'y')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        x: Exp  #161 (line in Coconut source)
        y: Exp  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #161 (line in Coconut source)
if TYPE_CHECKING:  #158 (line in Coconut source)
    Exp: _coconut.typing.TypeAlias = C | Add | Div  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    _coconut_union_Exp.__union_variants__ = (C, Add, Div)  #158 (line in Coconut source)
    _coconut_union_Exp.__union__ = _coconut_union_Exp  #158 (line in Coconut source)
    Exp = _coconut_union_Exp  #158 (line in Coconut source)

if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _evaluated(e: Exp) -> Maybe[int]:  #171 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #171 (line in Coconut source)
            if _coconut.isinstance(e, C) or _coconut.isinstance(e, Add) or _coconut.isinstance(e, Div):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(e)  #171 (line in Coconut source)
        if _coconut.isinstance(e, C):  #173 (line in Coconut source)
            n = e.n  #173 (line in Coconut source)
            return Just(n)  #173 (line in Coconut source)
        if _coconut.isinstance(e, Add):  #174 (line in Coconut source)
            _coconut_case_x_0 = e.x  #174 (line in Coconut source)
            _coconut_case_y_0 = e.y  #174 (line in Coconut source)
            return _evaluated(_coconut_case_x_0).__bind__(lambda m: _evaluated(_coconut_case_y_0).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ()))))  #174 (line in Coconut source)
        if _coconut.isinstance(e, Div):  #175 (line in Coconut source)
            _coconut_case_x_1 = e.x  #175 (line in Coconut source)
            _coconut_case_y_1 = e.y  #175 (line in Coconut source)
            _coconut_where_divisor_0 = _evaluated(_coconut_case_y_1)  #179 (line in Coconut source)


            return (nothing if _coconut_where_divisor_0 == Just(0)  #176 (line in Coconut source)
                else _evaluated(_coconut_case_x_1).__bind__(lambda m: _coconut_where_divisor_0.__fmap__(_coconut_left_section(_coconut.operator.floordiv, m))))  #177 (line in Coconut source)

        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Exp', "return": 'Maybe[int]'})  #171 (line in Coconut source)
    def _evaluated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, C):  #173 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is C and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, C, 'C', 1)  #173 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                n = _coconut_match_set_name_n  #173 (line in Coconut source)

                return _coconut_tail_call_of(Just)(n)  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Add):  #174 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Add and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Add, 'Add', 2)  #174 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)
                y = _coconut_match_set_name_y  #174 (line in Coconut source)

                return _coconut_tail_call_of(_evaluated(x).__bind__)(lambda m: _evaluated(y).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ()))))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Div):  #175 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Div and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Div, 'Div', 2)  #175 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #175 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5[1]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)
                y = _coconut_match_set_name_y  #175 (line in Coconut source)

                _coconut_where_divisor_0 = _evaluated(y)  #179 (line in Coconut source)


                if _coconut_where_divisor_0 == Just(0):  #176 (line in Coconut source)
                    return nothing  #176 (line in Coconut source)
                return _coconut_tail_call_of(_evaluated(x).__bind__)(lambda m: _coconut_where_divisor_0.__fmap__(_coconut_left_section(_coconut.operator.floordiv, m)))  #177 (line in Coconut source)


        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _evaluated', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def _no_division_by_0(e: Exp) -> bool:  #182 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #182 (line in Coconut source)
            if _coconut.isinstance(e, C) or _coconut.isinstance(e, Div) or _coconut.isinstance(e, Add):  #182 (line in Coconut source)
                pass  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(e)  #182 (line in Coconut source)
        if _coconut.isinstance(e, C):  #184 (line in Coconut source)
            return True  #184 (line in Coconut source)
        if _coconut.isinstance(e, Div) and _coconut.isinstance(e.y, C) and e.y.n == 0 and _coconut.bool():  #185 (line in Coconut source)
            return False  #185 (line in Coconut source)
        if (_coconut.isinstance(e, Add) or _coconut.isinstance(e, Div)):  #186 (line in Coconut source)
            x = y = _coconut_sentinel  #186 (line in Coconut source)
            return _no_division_by_0(x) and _no_division_by_0(y)  #186 (line in Coconut source)


        raise _coconut.NotImplementedError  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Exp', "return": 'bool'})  #182 (line in Coconut source)
    def _no_division_by_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)

        while True:  #182 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #182 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
            if not _coconut_match_check_1:  #184 (line in Coconut source)
                if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #184 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, C):  #184 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is C and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, C, 'C', 1)  #184 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #184 (line in Coconut source)
                            if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                _coconut_match_check_1 = True  #184 (line in Coconut source)
                if _coconut_match_check_1:  #184 (line in Coconut source)

                    return True  #184 (line in Coconut source)

            if not _coconut_match_check_1:  #185 (line in Coconut source)
                if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #185 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Div):  #185 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Div and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Div, 'Div', 2)  #185 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #185 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[1]  #185 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, C):  #185 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is C and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, C, 'C', 1)  #185 (line in Coconut source)
                                if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[0] == 0):  #185 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                        _coconut_match_check_1 = True  #185 (line in Coconut source)
                if _coconut_match_check_1:  #185 (line in Coconut source)

                    return False  #185 (line in Coconut source)

            if not _coconut_match_check_1:  #186 (line in Coconut source)
                if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
                if _coconut_match_check_1:  #186 (line in Coconut source)
                    _coconut_match_check_1 = False  #186 (line in Coconut source)
                    if not _coconut_match_check_1:  #186 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Add):  #186 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Add and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Add, 'Add', 2)  #186 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #186 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #186 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_13[1]  #186 (line in Coconut source)
                                _coconut_match_check_1 = True  #186 (line in Coconut source)
                        if _coconut_match_check_1:  #186 (line in Coconut source)
                            x = _coconut_match_set_name_x  #186 (line in Coconut source)
                            y = _coconut_match_set_name_y  #186 (line in Coconut source)

                    if not _coconut_match_check_1:  #186 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12  #186 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Div):  #186 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Div and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, Div, 'Div', 2)  #186 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #186 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_15[0]  #186 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_15[1]  #186 (line in Coconut source)
                                _coconut_match_check_1 = True  #186 (line in Coconut source)
                        if _coconut_match_check_1:  #186 (line in Coconut source)
                            x = _coconut_match_set_name_x  #186 (line in Coconut source)
                            y = _coconut_match_set_name_y  #186 (line in Coconut source)

                if _coconut_match_check_1:  #186 (line in Coconut source)

                    if TYPE_CHECKING:  #186 (line in Coconut source)
                        return _no_division_by_0(x) and _no_division_by_0(y)  #186 (line in Coconut source)
                    else:  #186 (line in Coconut source)
                        _coconut_tail_operand_0 = _no_division_by_0(x)  #186 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #186 (line in Coconut source)
                            return _coconut_tail_operand_0  #186 (line in Coconut source)
                        try:  #186 (line in Coconut source)
                            _coconut_tre_check_0 = _no_division_by_0 is _coconut_recursive_func_0  #186 (line in Coconut source)
                        except _coconut.NameError:  #186 (line in Coconut source)
                            _coconut_tre_check_0 = False  #186 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #186 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (y,), {}  #186 (line in Coconut source)
                            continue  #186 (line in Coconut source)
                        else:  #186 (line in Coconut source)
                            return _coconut_tail_call_of(_no_division_by_0)(y)  #186 (line in Coconut source)




            if _coconut_match_check_1 is False:  #182 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _no_division_by_0', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)
            return None  #182 (line in Coconut source)

    _coconut_recursive_func_0 = _no_division_by_0  #182 (line in Coconut source)



def test_calculator(capsys: T.Any) -> None:  #189 (line in Coconut source)
    def _coconut_lambda_18(e: Exp):  #190 (line in Coconut source)
        return not _no_division_by_0(e) or _evaluated(e) != nothing  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_18, None, lambda: {"Exp": lambda: Exp})  #190 (line in Coconut source)



    prop = (_coconut_lambda_18)  #190 (line in Coconut source)
    assert _checked(capsys, prop)[1:] == [  #191 (line in Coconut source)
        _general("Div (C _) (Add (C 0) (C 0))"),  #192 (line in Coconut source)
        _conditional("Div e1 (Add (C 0) (C 0))  when  noDiv0 e1")]  #193 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def _coconut_lambda_19(e: Exp):  #195 (line in Coconut source)
        return _coconut_tail_call_of(isJust)(_evaluated(e))  #195 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_19, None, lambda: {"Exp": lambda: Exp})  #195 (line in Coconut source)



    assert _checked(capsys, _coconut_lambda_19)[1:] == [  #195 (line in Coconut source)
        _general("Div _ (C 0)"), _conditional("e1  when  not (noDiv0 e1)")]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_calculator)  #189 (line in Coconut source)


def test_errors(capsys: T.Any) -> None:  #200 (line in Coconut source)
    def _coconut_lambda_20(xs: _coconut.typing.Sequence[int]):  #201 (line in Coconut source)
        return xs[0] == xs[0]  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_20, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #201 (line in Coconut source)



    shown = _checked(capsys, _coconut_lambda_20)  #201 (line in Coconut source)
    assert shown[0].startswith("*** Failed! Exception 'IndexError: ")  #202 (line in Coconut source)
    assert shown[0].endswith("' (after 1 tests):\n[]")  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #200 (line in Coconut source)


def test_curried_properties(capsys: T.Any) -> None:  #206 (line in Coconut source)
    def _coconut_lambda_21(x: int):  #207 (line in Coconut source)
        def _coconut_lambda_22(y: int):  #207 (line in Coconut source)
            return x != y  #207 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_22, None, lambda: {"int": lambda: int})  #207 (line in Coconut source)




        return _coconut_lambda_22  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_21, None, lambda: {"int": lambda: int})  #207 (line in Coconut source)



    prop = (_coconut_lambda_21)  #207 (line in Coconut source)
    assert _checked(capsys, prop) == _failed(1, "0 0", _general("x x"))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_curried_properties)  #206 (line in Coconut source)


def test_results(capsys: T.Any) -> None:  #211 (line in Coconut source)
    def _coconut_lambda_23(x: int):  #212 (line in Coconut source)
        return x < 30  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_23, None, lambda: {"int": lambda: int})  #212 (line in Coconut source)



    prop = (_coconut_lambda_23)  #212 (line in Coconut source)
    assert unIO(checkResult(prop)) is False  #213 (line in Coconut source)
    assert unIO(checkResultFor(9, prop)) is True  #214 (line in Coconut source)
    unIO(checkFor(9, prop))  #215 (line in Coconut source)
    assert capsys.readouterr().out.endswith("+++ OK, passed 9 tests.\n\n")  #216 (line in Coconut source)
    def _coconut_lambda_24(x: int, y: int):  #217 (line in Coconut source)
        return x != y  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_24, None, lambda: {"int": lambda: int})  #217 (line in Coconut source)




    _coconut_case_match_to_0 = counterExampleWithGeneralizations(_coconut_lambda_24)  #217 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #218 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #218 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #218 (line in Coconut source)
        _coconut_match_set_name_others = _coconut.unmatched  #218 (line in Coconut source)
        found = _coconut.unmatched  #218 (line in Coconut source)
        others = _coconut.unmatched  #218 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #218 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #218 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #218 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #218 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_17[0]  #218 (line in Coconut source)
                _coconut_match_set_name_others = _coconut_match_temp_17[1]  #218 (line in Coconut source)
                _coconut_case_match_check_0 = True  #218 (line in Coconut source)
    if _coconut_case_match_check_0:  #218 (line in Coconut source)
        found = _coconut_match_set_name_found  #218 (line in Coconut source)
        others = _coconut_match_set_name_others  #218 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #218 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((found, others))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #218 (line in Coconut source)
        assert unfoldApp(found)[1:] == [val(0), val(0)]  #219 (line in Coconut source)
        assert len(others) == 1  #220 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #221 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #221 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #221 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #221 (line in Coconut source)
                _coconut_case_match_check_0 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #221 (line in Coconut source)
            assert False  #222 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #217 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #217 (line in Coconut source)
                _coconut.match_already_handled()  #217 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #217 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #217 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #217 (line in Coconut source)
                    _coconut.match_already_handled()  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #217 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #217 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #217 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #211 (line in Coconut source)
