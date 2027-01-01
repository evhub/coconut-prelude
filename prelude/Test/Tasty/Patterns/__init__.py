#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde496c8d

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Test/Tasty/Patterns/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Patterns: selecting tests, with the -p option or with after.

A pattern of only letters, digits, spaces, and any of ._- selects the tests
that have it in their name, after the names of the groups they're in, with
dots between them. Anything else is an awk expression, in which $0 is all of
that name, and $1, $2, ... are its parts: $2 == "Lists" && /sort/.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import re as _re  #10 (line in Coconut source)

from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.foldable import foldr1  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Control.Applicative import some  #15 (line in Coconut source)
from prelude.Options.Applicative import metavar  #16 (line in Coconut source)
from prelude.Options.Applicative import short  #16 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #17 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #17 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Eval import asB  #18 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Eval import eval_  #18 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Eval import withFields  #18 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Parser import parseAwkExpr  #19 (line in Coconut source)
# (after the submodule Parser, which would hide it otherwise)
from prelude.Options.Applicative import Parser  #21 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #22 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #22 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #22 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Path  #22 (line in Coconut source)


class TestPattern(_coconut.NamedTuple("TestPattern", [("expr", 'Maybe[Expr]')]), IsOption):  #25 (line in Coconut source)
    """
    newtype TestPattern = TestPattern (Maybe Expr)
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('expr',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        expr: Maybe[Expr]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expr,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)
    __optionName__ = "pattern"  #29 (line in Coconut source)
    __optionHelp__ = "Select only tests which satisfy a pattern or awk expression."  #30 (line in Coconut source)

    @staticmethod  #32 (line in Coconut source)
    def __defaultValue__() -> TestPattern:  #33 (line in Coconut source)
        return noPattern  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[TestPattern]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(parseTestPattern)(text)  #36 (line in Coconut source)


    @classmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #39 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #40 (line in Coconut source)
            _all_of,  #41 (line in Coconut source)
            some(mkOptionCLParser(cls, (mappend)(short("p"), metavar("PATTERN")))))  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expr',))  #40 (line in Coconut source)

def _all_of(patterns: _coconut.typing.Sequence[TestPattern]) -> TestPattern:  #45 (line in Coconut source)
    """What matches all of some patterns."""  #46 (line in Coconut source)
    _coconut_where_exprs_0 = [e for p in patterns for e in p.expr]  #48 (line in Coconut source)


    #: noPattern :: TestPattern
    return TestPattern(Just(foldr1(And, _coconut_where_exprs_0)) if _coconut_where_exprs_0 else nothing)  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #45 (line in Coconut source)


noPattern = TestPattern(nothing)  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def parseExpr(text: str) -> Maybe[Expr]:  #55 (line in Coconut source)
    """
    parseExpr :: String -> Maybe Expr
    """  #58 (line in Coconut source)
    if _re.fullmatch(r"[\w. -]*", text):  #59 (line in Coconut source)
        return _coconut_tail_call_of(Just)(ERE(text))  #59 (line in Coconut source)
    return _coconut_tail_call_of(parseAwkExpr)(text)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseExpr)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def parseTestPattern(text: str) -> Maybe[TestPattern]:  #62 (line in Coconut source)
    """
    parseTestPattern :: String -> Maybe TestPattern
    """  #65 (line in Coconut source)
    if text:  #66 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda e: TestPattern(Just(e)), parseExpr(text))  #66 (line in Coconut source)
    return _coconut_tail_call_of(Just)(noPattern)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTestPattern)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def exprMatches(e: Expr, path: Path) -> bool:  #69 (line in Coconut source)
    """
    exprMatches :: Expr -> Path -> Bool
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, asB, withFields(path, eval_(e)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exprMatches)  #69 (line in Coconut source)


def testPatternMatches(pattern: TestPattern, path: Path) -> bool:  #76 (line in Coconut source)
    """
    testPatternMatches :: TestPattern -> Path -> Bool
    """  #79 (line in Coconut source)
    return all((exprMatches(e, path) for e in pattern.expr))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPatternMatches)  #76 (line in Coconut source)


__all__ = [  #83 (line in Coconut source)
    "TestPattern",  #84 (line in Coconut source)
    "noPattern",  #85 (line in Coconut source)
    "parseExpr",  #86 (line in Coconut source)
    "parseTestPattern",  #87 (line in Coconut source)
    "exprMatches",  #88 (line in Coconut source)
    "testPatternMatches"]  #89 (line in Coconut source)
