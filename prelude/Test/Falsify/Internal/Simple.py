#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfba9cb98

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Test/Falsify/Internal/Simple.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Internal.Simple: falsify's generators of single values, and those
that choose how something shrinks.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import builtins as _builtins  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.Falsify.ProperFraction import ProperFraction  #12 (line in Coconut source)
from prelude.Data.Falsify.WordN import Precision  #13 (line in Coconut source)
from prelude.Data.Falsify.WordN import WordN  #13 (line in Coconut source)
from prelude.Data.Falsify.WordN import forgetPrecision  #13 (line in Coconut source)
from prelude.Data.Falsify.WordN import toProperFraction  #13 (line in Coconut source)
from prelude.Data.Falsify.WordN import truncateAt  #13 (line in Coconut source)
from prelude.Test.Falsify.Context import Execution  #16 (line in Coconut source)
from prelude.Test.Falsify.Context import Final  #16 (line in Coconut source)
from prelude.Test.Falsify.Context import Initial  #16 (line in Coconut source)
from prelude.Test.Falsify.Context import Shrinking  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Candidate  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import candidates  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import captureLocalTree  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import evaluate  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import primWith  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import wholeTree  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import withoutShrinking  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Search import binarySearch  #27 (line in Coconut source)
from prelude.Test.Falsify.Range import Range  #28 (line in Coconut source)
from prelude.Test.Falsify.Range import eval  #28 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import NotShrunk  #29 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import SampleTree  #29 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import Shrunk  #29 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import sampleValue  #29 (line in Coconut source)
from prelude.Test.Falsify.ShrinkTree import ShrinkTree  #32 (line in Coconut source)
from prelude.Test.Falsify.ShrinkTree import unfold  #32 (line in Coconut source)


# Numbers:


@_coconut_tco  #38 (line in Coconut source)
def wordN(p: Precision) -> Gen[WordN]:  #38 (line in Coconut source)
    """
    wordN :: Precision -> Gen WordN
    -- any word of p bits, shrinking towards 0
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(primWith(  #43 (line in Coconut source)
        _coconut_base_compose(sampleValue, (_coconut_partial(truncateAt, p), 0, False), (forgetPrecision, 0, False), (binarySearch, 0, False))  #44 (line in Coconut source)
        ).__fmap__)(_coconut_base_compose(sampleValue, (_coconut_partial(truncateAt, p), 0, False)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wordN)  #38 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def properFraction(p: Precision) -> Gen[ProperFraction]:  #48 (line in Coconut source)
    """
    properFraction :: Precision -> Gen ProperFraction
    -- one that p bits (at least 1) can tell apart, shrinking towards 0
    """  #52 (line in Coconut source)
    if p > 0:  #53 (line in Coconut source)
        return _coconut_tail_call_of(wordN(p).__fmap__)(toProperFraction)  #53 (line in Coconut source)
    return _coconut_tail_call_of(error)("fraction: 0 precision")  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(properFraction)  #48 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def inRange(r: Range[_coconut_typevar_A_0]) -> Gen[_coconut_typevar_A_0]:  #56 (line in Coconut source)
    """
    inRange :: Range a -> Gen a
    -- a value from the range, shrinking towards its origin
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(eval)(wordN, r)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def int(r: Range[_builtins.int]) -> Gen[_builtins.int]:  #64 (line in Coconut source)
    """
    int :: Range Int -> Gen Int
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(inRange)(r)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(int)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def bool(target: _builtins.bool) -> Gen[_builtins.bool]:  #71 (line in Coconut source)
    """
    bool :: Bool -> Gen Bool
    -- either of the two, shrinking towards target
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(primWith(lambda s: () if s == Shrunk(0) else (0,)).__fmap__)(  #76 (line in Coconut source)
        lambda s: not target if s.sample >> 63 else target)  #77 (line in Coconut source)


# How things shrink:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #71 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def shrinkToOneOf(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Gen[_coconut_typevar_A_1]:  #84 (line in Coconut source)
    """
    shrinkToOneOf :: a -> [a] -> Gen a
    -- x, which shrinks to one of xs, which then doesn't shrink any more. The
    --  simplest value is the first of xs, if there is one.
    """  #89 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #90 (line in Coconut source)
        else:  #90 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #90 (line in Coconut source)
            except _coconut.NameError: pass  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_lambda_0 = (lambda i, _: (i))  #91 (line in Coconut source)
        else:  #91 (line in Coconut source)
            def _coconut_lambda_0(i, _):  #91 (line in Coconut source)
                return i  #91 (line in Coconut source)

        return _coconut_lambda_0  #91 (line in Coconut source)
    return _coconut_tail_call_of(primWith(  #90 (line in Coconut source)
        lambda s: () if (isinstance)(s, Shrunk) else map((((lambda i, _: (i)) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, ))))), count(), xs)  #91 (line in Coconut source)
        ).__fmap__)(lambda s: x if (isinstance)(s, NotShrunk) else _nth(s.sample, x, xs))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkToOneOf)  #84 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)

def _nth(n: _builtins.int, x: _coconut_typevar_A_2, xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #95 (line in Coconut source)
    """
    The element of xs at n, or the last one if there aren't as many (if the
    sample shrank for some other generator), or x if there are none.
    """  #99 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_lambda_1 = (lambda _, y: (y))  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        def _coconut_lambda_1(_, y):  #100 (line in Coconut source)
            return y  #100 (line in Coconut source)

    return reduce((((lambda _, y: (y)) if TYPE_CHECKING else _coconut_lambda_1)), _coconut_iter_getitem(xs, _coconut.slice(None, n + 1)), x)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nth)  #95 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def firstThen(x: _coconut_typevar_A_3, y: _coconut_typevar_A_3) -> Gen[_coconut_typevar_A_3]:  #103 (line in Coconut source)
    """
    firstThen :: a -> a -> Gen a
    -- x, which shrinks to y
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(shrinkToOneOf)(x, [y,])  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstThen)  #103 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def shrinkToNothing(gen: Gen[_coconut_typevar_A_4]) -> Gen[Maybe[_coconut_typevar_A_4]]:  #111 (line in Coconut source)
    """
    shrinkToNothing :: Gen a -> Gen (Maybe a)
    -- a Just, which shrinks to Nothing
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(firstThen(Just, lambda _: nothing).__ap__)(gen)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkToNothing)  #111 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def shrinkWith(shrinker: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut.typing.Iterable[_coconut_typevar_A_5]], gen: Gen[_coconut_typevar_A_5]) -> Gen[_coconut_typevar_A_5]:  #119 (line in Coconut source)
    """
    shrinkWith :: (a -> [a]) -> Gen a -> Gen a
    -- shrinks with a function, as QuickCheck does, instead of gen's own way
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(withoutShrinking(gen).__bind__)(lambda x: fromShrinkTree(unfold(x, shrinker)))  #124 (line in Coconut source)


# Shrink trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkWith)  #119 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #131 (line in Coconut source)

@do  #130 (line in Coconut source)
@_coconut_lazy_annotated  #131 (line in Coconut source)
async def fromShrinkTree(tree: ShrinkTree[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #131 (line in Coconut source)
    """
    fromShrinkTree :: ShrinkTree a -> Gen a
    -- a value that shrinks as the tree does
    """  #135 (line in Coconut source)
    choice: Maybe[ShrinkTree[_coconut_typevar_A_6]] = await shrinkToOneOf(  #136 (line in Coconut source)
        nothing, map(Just, tree.shrinks()))  #137 (line in Coconut source)
    _coconut_case_match_to_0 = choice  #139 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #140 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #140 (line in Coconut source)
            _coconut_case_match_check_0 = True  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
        return pure(tree.value)  #141 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
            _coconut_match_set_name_smaller = _coconut.unmatched  #142 (line in Coconut source)
            smaller = _coconut.unmatched  #142 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #142 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #142 (line in Coconut source)
                _coconut_match_set_name_smaller = _coconut_match_temp_1[0]  #142 (line in Coconut source)
                _coconut_case_match_check_0 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_0:  #142 (line in Coconut source)
            smaller = _coconut_match_set_name_smaller  #142 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
            return fromShrinkTree(smaller)  #143 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #139 (line in Coconut source)
                _coconut.match_already_handled()  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #139 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #139 (line in Coconut source)
            assert not _coconut.isinstance(choice, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #139 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def toShrinkTree(gen: Gen[_coconut_typevar_A_7]) -> Gen[ShrinkTree[_coconut_typevar_A_7]]:  #146 (line in Coconut source)
    """
    toShrinkTree :: Gen a -> Gen (ShrinkTree a)
    -- a value with everything that gen could shrink it to
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(toShrinkTreeWithContext(False, lambda _: gen).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut.operator.itemgetter((1))))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toShrinkTree)  #146 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def toShrinkTreeWithContext(  #154 (line in Coconut source)
    includeFinal: _builtins.bool,  #155 (line in Coconut source)
    gen: _coconut.typing.Callable[[Execution], Gen[_coconut_typevar_A_8]]  #156 (line in Coconut source)
    ) -> Gen[ShrinkTree[(_coconut.typing.Tuple[Execution, _coconut_typevar_A_8])]]:  #157 (line in Coconut source)
    """
    toShrinkTreeWithContext :: Bool -> (Execution -> Gen a) -> Gen (ShrinkTree (Execution, a))
    -- toShrinkTree for a generator that depends on which run it is, with the
    --  last run as well if includeFinal
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(captureLocalTree.__fmap__)(_coconut_partial(_shrink_tree, includeFinal, gen, Initial()))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toShrinkTreeWithContext)  #154 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _shrink_tree(  #166 (line in Coconut source)
    include_final: _builtins.bool,  #167 (line in Coconut source)
    gen: _coconut.typing.Callable[[Execution], Gen[T.Any]],  #168 (line in Coconut source)
    execution: Execution,  #169 (line in Coconut source)
    tree: SampleTree  #170 (line in Coconut source)
    ) -> ShrinkTree[T.Any]:  #171 (line in Coconut source)
    x, shrinks = evaluate(gen(execution), tree)  #172 (line in Coconut source)
    return _coconut_tail_call_of(ShrinkTree)(  #173 (line in Coconut source)
        (execution, x),  #174 (line in Coconut source)
        lambda: _later_trees(  #175 (line in Coconut source)
            include_final, gen, execution, tree, reiterable(candidates(shrinks))))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tree)  #166 (line in Coconut source)


def _later_trees(  #181 (line in Coconut source)
    include_final: _builtins.bool,  #182 (line in Coconut source)
    gen: _coconut.typing.Callable[[Execution], Gen[T.Any]],  #183 (line in Coconut source)
    execution: Execution,  #184 (line in Coconut source)
    tree: SampleTree,  #185 (line in Coconut source)
    smaller: _coconut.typing.Iterable[Candidate]) -> _coconut.typing.Iterable[ShrinkTree[T.Any]]:  #186 (line in Coconut source)
    if (isinstance)(execution, Final):  #188 (line in Coconut source)
        return ()  #189 (line in Coconut source)
    steps = execution.step + 1 if (isinstance)(execution, Shrinking) else 0  #190 (line in Coconut source)
    if any((True for _ in _coconut_iter_getitem(smaller, _coconut.slice(None, 1)))):  #191 (line in Coconut source)
        return map(  #192 (line in Coconut source)
            _coconut_base_compose(wholeTree, (_coconut_partial(_shrink_tree, include_final, gen, Shrinking(steps)), 0, False)), smaller)  #193 (line in Coconut source)
    return (  #195 (line in Coconut source)
        (_shrink_tree(include_final, gen, Final(steps), tree),) if include_final else ())  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later_trees)  #181 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "wordN",  #201 (line in Coconut source)
    "properFraction",  #202 (line in Coconut source)
    "inRange",  #203 (line in Coconut source)
    "int",  #204 (line in Coconut source)
    "bool",  #205 (line in Coconut source)
    "shrinkToOneOf",  #206 (line in Coconut source)
    "firstThen",  #207 (line in Coconut source)
    "shrinkToNothing",  #208 (line in Coconut source)
    "shrinkWith",  #209 (line in Coconut source)
    "fromShrinkTree",  #210 (line in Coconut source)
    "toShrinkTree",  #211 (line in Coconut source)
    "toShrinkTreeWithContext"]  #212 (line in Coconut source)
