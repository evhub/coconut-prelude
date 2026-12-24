#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd494f486

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_hedgehog.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Hedgehog, many of them the package's own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import re  #4 (line in Coconut source)
import threading  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import EQ  #9 (line in Coconut source)
from prelude import GT  #9 (line in Coconut source)
from prelude import IO  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import LT  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Ordering  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import Unit  #9 (line in Coconut source)
from prelude import liftA2  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude import show  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.Control.Monad import replicateM  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #27 (line in Coconut source)
from prelude.Data.Foldable import traverse_  #28 (line in Coconut source)
from prelude.Data.IORef import IORef  #29 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #29 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #29 (line in Coconut source)
from prelude.Data.IORef import readIORef  #29 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #29 (line in Coconut source)
from prelude.Hedgehog import eval  #36 (line in Coconut source)
from prelude.Hedgehog import property  #36 (line in Coconut source)
from prelude.Hedgehog import Command  #36 (line in Coconut source)
from prelude.Hedgehog import Ensure  #36 (line in Coconut source)
from prelude.Hedgehog import Gen  #36 (line in Coconut source)
from prelude.Hedgehog import Group  #36 (line in Coconut source)
from prelude.Hedgehog import PropertyT  #36 (line in Coconut source)
from prelude.Hedgehog import Property  #36 (line in Coconut source)
from prelude.Hedgehog import Range  #36 (line in Coconut source)
from prelude.Hedgehog import Require  #36 (line in Coconut source)
from prelude.Hedgehog import Seed  #36 (line in Coconut source)
from prelude.Hedgehog import SkipNothing  #36 (line in Coconut source)
from prelude.Hedgehog import SkipToShrink  #36 (line in Coconut source)
from prelude.Hedgehog import SkipToTest  #36 (line in Coconut source)
from prelude.Hedgehog import Update  #36 (line in Coconut source)
from prelude.Hedgehog import Var  #36 (line in Coconut source)
from prelude.Hedgehog import annotate  #36 (line in Coconut source)
from prelude.Hedgehog import annotateShow  #36 (line in Coconut source)
from prelude.Hedgehog import assert_  #36 (line in Coconut source)
from prelude.Hedgehog import check  #36 (line in Coconut source)
from prelude.Hedgehog import checkParallel  #36 (line in Coconut source)
from prelude.Hedgehog import checkSequential  #36 (line in Coconut source)
from prelude.Hedgehog import classify  #36 (line in Coconut source)
from prelude.Hedgehog import collect  #36 (line in Coconut source)
from prelude.Hedgehog import concrete  #36 (line in Coconut source)
from prelude.Hedgehog import cover  #36 (line in Coconut source)
from prelude.Hedgehog import diff  #36 (line in Coconut source)
from prelude.Hedgehog import discard  #36 (line in Coconut source)
from prelude.Hedgehog import discover  #36 (line in Coconut source)
from prelude.Hedgehog import discoverPrefix  #36 (line in Coconut source)
from prelude.Hedgehog import evalEither  #36 (line in Coconut source)
from prelude.Hedgehog import evalIO  #36 (line in Coconut source)
from prelude.Hedgehog import evalMaybe  #36 (line in Coconut source)
from prelude.Hedgehog import evalNF  #36 (line in Coconut source)
from prelude.Hedgehog import executeParallel  #36 (line in Coconut source)
from prelude.Hedgehog import executeSequential  #36 (line in Coconut source)
from prelude.Hedgehog import failure  #36 (line in Coconut source)
from prelude.Hedgehog import footnote  #36 (line in Coconut source)
from prelude.Hedgehog import forAll  #36 (line in Coconut source)
from prelude.Hedgehog import forAllWith  #36 (line in Coconut source)
from prelude.Hedgehog import label  #36 (line in Coconut source)
from prelude.Hedgehog import recheckAt  #36 (line in Coconut source)
from prelude.Hedgehog import success  #36 (line in Coconut source)
from prelude.Hedgehog import tripping  #36 (line in Coconut source)
from prelude.Hedgehog import verifiedTermination  #36 (line in Coconut source)
from prelude.Hedgehog import withConfidence  #36 (line in Coconut source)
from prelude.Hedgehog import withDiscards  #36 (line in Coconut source)
from prelude.Hedgehog import withRetries  #36 (line in Coconut source)
from prelude.Hedgehog import withShrinks  #36 (line in Coconut source)
from prelude.Hedgehog import withSkip  #36 (line in Coconut source)
from prelude.Hedgehog import withTests  #36 (line in Coconut source)
from prelude.Hedgehog import _coconut_op_U3d_U3d_U3d  #84 (line in Coconut source)
from prelude.Hedgehog import _coconut_op_U2f_U3d_U3d  #84 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as SeedM  #85 (line in Coconut source)
from prelude.Hedgehog.Internal import Shrink  #85 (line in Coconut source)
from prelude.Hedgehog.Internal import Tree  #85 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import fromTree  #86 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import toTree  #86 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Skip  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipCompress  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipDecompress  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Failed  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import FailureReport  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import GaveUp  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import OK  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Report  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Result  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import checkReport  #96 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import diffOf  #97 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import renderLineDiff  #97 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import renderValueDiff  #97 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import toLineDiff  #97 (line in Coconut source)
from prelude.Hedgehog.Main import defaultMain  #103 (line in Coconut source)
from prelude.Test import Tasty  #104 (line in Coconut source)
from prelude.System.Environment import withArgs  #105 (line in Coconut source)
import prelude.Test.Tasty.Hedgehog as HH  #106 (line in Coconut source)
from prelude.tests.helpers import raised  #107 (line in Coconut source)


SEED = Seed(1234567, 12297829382473034411)  #110 (line in Coconut source)


# (the status is Any, to look at a failure without matching on it)
@_coconut_tco  #114 (line in Coconut source)
def report_of(prop: Property, seed: Seed=SEED) -> Report[T.Any]:  #114 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(checkReport(prop.propertyConfig, 0, seed, prop.propertyTest, const(None)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report_of)  #114 (line in Coconut source)


def failure_of(prop: Property) -> FailureReport:  #118 (line in Coconut source)
    report = report_of(prop)  #119 (line in Coconut source)
    _coconut_match_to_0 = T.cast(Result, report.reportStatus)  #120 (line in Coconut source)
    _coconut_match_check_0 = False  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #120 (line in Coconut source)
        found = _coconut_sentinel  #120 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Failed):  #120 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Failed, 'Failed', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #120 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #120 (line in Coconut source)
            _coconut_match_check_0 = True  #120 (line in Coconut source)
    if _coconut_match_check_0:  #120 (line in Coconut source)
        found = _coconut_match_set_name_found  #120 (line in Coconut source)
    if _coconut_match_check_0:  #120 (line in Coconut source)
        return found  #121 (line in Coconut source)
    raise AssertionError(f"didn't fail: {report}")  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure_of)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def shown(tree: T.Any) -> str:  #125 (line in Coconut source)
    return _coconut_tail_call_of(Tree.render)(Tree.mapNode(show, tree))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #125 (line in Coconut source)


def values(node: Tree.Node[T.Any]) -> T.List[T.Any]:  #128 (line in Coconut source)
    """The values of a tree, from the root down."""  #129 (line in Coconut source)
    return [node.value,] + [x for child in Tree.forced(node) for x in values(child)]  #130 (line in Coconut source)


# Its own tests, as Hedgehog properties:


#: https://stackoverflow.com/questions/54412108
if not TYPE_CHECKING: _coconut_lazy_annotate_def(values)  #128 (line in Coconut source)


@property  #137 (line in Coconut source)
async def prop_filter_repetition() -> PropertyT[IO, Unit]:  #138 (line in Coconut source)
    tree = await forAllWith(shown, toTree(Gen.filter((_coconut_complex_partial(_coconut_in, {1: "x"}, 2, ())), Gen.element("yx"))))  #139 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)(Tree.depth(tree), 1)  #140 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_filter_repetition)  #137 (line in Coconut source)


@property  #143 (line in Coconut source)
async def prop_filter_even() -> PropertyT[IO, Unit]:  #144 (line in Coconut source)
    tree = await forAllWith(  #145 (line in Coconut source)
        shown, toTree(Gen.filter((lambda n: n % 2 == 0), Gen.int(Range.constant(0, 8)))))  #146 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)({n for n in range(0, tree.value + 1) if n % 2 == 0}, {*values(tree)})  #148 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_filter_even)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def mk_tree(n: int) -> Tree.Node[int]:  #151 (line in Coconut source)
    return _coconut_tail_call_of(Tree.expand)(_coconut_partial(Shrink.towards, 0), Tree.Node(n))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mk_tree)  #151 (line in Coconut source)


@_coconut_partial(withTests, 1)  #154 (line in Coconut source)
@property  #155 (line in Coconut source)
async def prop_mapMaybe() -> PropertyT[IO, Unit]:  #156 (line in Coconut source)
    original = mk_tree(5)  #157 (line in Coconut source)
    mapped = Tree.mapMaybe((lambda n: Just(str(n)) if n % 2 else nothing), original)  #158 (line in Coconut source)
    if mapped is None:  #159 (line in Coconut source)
        return failure()  #160 (line in Coconut source)
    await annotate(shown(original))  #161 (line in Coconut source)
    await annotate(shown(mapped))  #162 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)(["5", "3", "1", "1", "3", "1"], values(mapped))  #163 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_mapMaybe)  #154 (line in Coconut source)


@_coconut_partial(withTests, 30)  #166 (line in Coconut source)
@property  #167 (line in Coconut source)
async def prop_gen_applicative() -> PropertyT[IO, Unit]:  #168 (line in Coconut source)
    n = await forAll(Gen.int(Range.constant(1, 5)))  #169 (line in Coconut source)
    m = await forAll(Gen.int(Range.constant(1, 5)))  #170 (line in Coconut source)
    pairs = Gen.renderTree(  #171 (line in Coconut source)
        0,  #172 (line in Coconut source)
        Seed(0, 0),  #173 (line in Coconut source)
        liftA2(lambda a, b: (a, b), fromTree(mk_tree(n)), fromTree(mk_tree(m))))  #174 (line in Coconut source)
    zipped = shown(Tree.zipNodes(tuple, [mk_tree(n), mk_tree(m)]))  #176 (line in Coconut source)
    bound = Gen.renderTree(0, Seed(0, 0), fromTree(mk_tree(n)).__bind__(  #177 (line in Coconut source)
        lambda a: fromTree(mk_tree(m)).__fmap__(lambda b: (a, b))))  #178 (line in Coconut source)
    await annotate(zipped)  #180 (line in Coconut source)
    await ((_coconut_op_U3d_U3d_U3d)(pairs, zipped))  #181 (line in Coconut source)
    return (_coconut_op_U2f_U3d_U3d)(pairs, bound)  #182 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_gen_applicative)  #166 (line in Coconut source)


@verifiedTermination  #185 (line in Coconut source)
@_coconut_partial(withConfidence, 10**9)  #186 (line in Coconut source)
@property  #187 (line in Coconut source)
async def prop_with_confidence() -> PropertyT[IO, Unit]:  #188 (line in Coconut source)
    number = await forAll(Gen.int(Range.linear(1, 10)))  #189 (line in Coconut source)
    return cover(20, "number == 1", number == 1)  #190 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_with_confidence)  #185 (line in Coconut source)


@_coconut_partial(withConfidence, 10**9)  #193 (line in Coconut source)
@_coconut_partial(withTests, 1000)  #194 (line in Coconut source)
@property  #195 (line in Coconut source)
async def prop_with_confidence_and_min_tests() -> PropertyT[IO, Unit]:  #196 (line in Coconut source)
    number = await forAll(Gen.int(Range.linear(1, 10)))  #197 (line in Coconut source)
    return cover(10, "number == 2", number == 2)  #198 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_with_confidence_and_min_tests)  #193 (line in Coconut source)


gen_path: T.Any = Gen.list(Range.linear(0, 100), Gen.int(Range.linear(0, 100))).__fmap__(  #201 (line in Coconut source)
    tuple)  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
gen_count = Gen.int(Range.linear(0, 100))  #204 (line in Coconut source)


@property  #207 (line in Coconut source)
async def prop_compressSkip() -> PropertyT[IO, Unit]:  #208 (line in Coconut source)
    skip: T.Any = await forAll(Gen.choice([  #209 (line in Coconut source)
        Gen.constant(SkipNothing()),  #210 (line in Coconut source)
        liftA2(SkipToTest, gen_count, gen_count),  #211 (line in Coconut source)
        gen_count.__bind__(lambda n: liftA2(_coconut_partial(SkipToShrink, n), gen_count, gen_path))]))  #212 (line in Coconut source)
    return tripping(skip, skipCompress, skipDecompress)  #214 (line in Coconut source)


#: x :<- y, from the tests of Hedgehog.Applicative

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_compressSkip)  #207 (line in Coconut source)


class Assigned(_coconut.typing.NamedTuple("Assigned", [("var", 'int'), ("command", 'str')])):  #218 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('var', 'command')  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        var: int  #218 (line in Coconut source)
        command: str  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var, command,) = _coconut.data_field_getters(2)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var', 'command'))  #218 (line in Coconut source)


@property  #221 (line in Coconut source)
async def prop_state_outside() -> PropertyT[IO, Unit]:  #222 (line in Coconut source)
    commands: T.Any = Gen.int(Range.constant(0, 3)).__bind__(lambda n: evalStateT(replicateM(n, liftA2(  #223 (line in Coconut source)
        Assigned,  #224 (line in Coconut source)
        (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), get),  #225 (line in Coconut source)
        StateT.__lift__(Gen.element(["Add", "Remove"]))))  #226 (line in Coconut source)
        , 0))  #227 (line in Coconut source)
    tree = await forAllWith(shown, toTree(commands))  #228 (line in Coconut source)
    return traverse_(  #229 (line in Coconut source)
        (lambda xs: (_coconut_op_U3d_U3d_U3d)([x.var for x in xs], sorted({x.var for x in xs}))),  #230 (line in Coconut source)
        values(Tree.prune(3, tree)))  #231 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_state_outside)  #221 (line in Coconut source)


@pytest.mark.parametrize("name, prop", discover().groupProperties)  #235 (line in Coconut source)
def test_property(name: str, prop: Property):  #236 (line in Coconut source)
    assert report_of(prop).reportStatus == OK()  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_property)  #235 (line in Coconut source)


def test_groups(capsys):  #240 (line in Coconut source)
    group = Group("some", [  #241 (line in Coconut source)
        (name, prop)  #242 (line in Coconut source)
        for name, prop in [("good", property(success)), ("bad", property(failure()))]])  #243 (line in Coconut source)
    assert not unIO(checkSequential(group))  #245 (line in Coconut source)
    out = capsys.readouterr().out  #246 (line in Coconut source)
    assert out.startswith("━━━ some ━━━\n  ✓ good passed 100 tests.\n  ✗ bad failed")  #247 (line in Coconut source)
    assert out.endswith("  ✗ 1 failed, 1 succeeded.\n")  #248 (line in Coconut source)
    assert unIO(checkParallel(group._replace(groupProperties=group.groupProperties[:1])))  #249 (line in Coconut source)
    assert capsys.readouterr().out.endswith("  ✓ 1 succeeded.\n")  #250 (line in Coconut source)
    assert unIO(checkSequential(Group("none", [])))  #251 (line in Coconut source)
    assert [name for name, _ in discoverPrefix("prop_filter").groupProperties] == [  #252 (line in Coconut source)
        "prop_filter_repetition", "prop_filter_even"]  #253 (line in Coconut source)
    defaultMain([IO.__pure__(True),])  #255 (line in Coconut source)
    assert (  #256 (line in Coconut source)
        (isinstance)(  #258 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: defaultMain([IO.__pure__(True), IO.__pure__(False)]))),  #257 (line in Coconut source)
        SystemExit))  #258 (line in Coconut source)


# Seeds and skips:



def test_seeds_avoid_pathological_gammas():  #265 (line in Coconut source)
    cases = [  #266 (line in Coconut source)
        (0x61c8864680b583eb, 15210016002011668638, 12297829382473034411),  #267 (line in Coconut source)
        (0xf8364607e9c949bd, 11409286845259996466, 12297829382473034411),  #268 (line in Coconut source)
        (0x88e48f4fcc823718, 1931727433621677744, 12297829382473034411),  #269 (line in Coconut source)
        (0x7f83ab8da2e71dd1, 307741759840609752, 12297829382473034411),  #270 (line in Coconut source)
        (0x7957d809e827ff4c, 8606169619657412120, 12297829382473034413),  #271 (line in Coconut source)
        (0xf8d059aee4c53639, 13651108307767328632, 12297829382473034413),  #272 (line in Coconut source)
        (0x9cd9f015db4e58b7, 125750466559701114, 12297829382473034413),  #273 (line in Coconut source)
        (0xf4077b0dbebc73c0, 6781260234005250507, 12297829382473034413),  #274 (line in Coconut source)
        (0x305cb877109d0686, 15306535823716590088, 12297829382473034405),  #275 (line in Coconut source)
        (0x359e58eeafebd527, 7344074043290227165, 12297829382473034405),  #276 (line in Coconut source)
        (0xbeb721c511b0da6d, 9920554987610416076, 12297829382473034405),  #277 (line in Coconut source)
        (0x86466fd0fcc363a6, 3341781972484278810, 12297829382473034405),  #278 (line in Coconut source)
        (0xefee3e7b93db3075, 12360157267739240775, 12297829382473034421),  #279 (line in Coconut source)
        (0x79629ee76aa83059, 600595566262245170, 12297829382473034421),  #280 (line in Coconut source)
        (0x05d507d05e785673, 1471112649570176389, 12297829382473034421),  #281 (line in Coconut source)
        (0x76442b62dddf926c, 8100917074368564322, 12297829382473034421)]  #282 (line in Coconut source)
    assert [SeedM.from_(n) for n, _, _ in cases] == [Seed(value, gamma) for _, value, gamma in cases]  #284 (line in Coconut source)



def test_compress_examples():  #287 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[Skip, str, T.List[str]])] = [  #288 (line in Coconut source)
        (SkipNothing(), "", []),  #289 (line in Coconut source)
        (SkipToTest(3, 0), "3", ["03", "003", "3/0", "03/00"]),  #290 (line in Coconut source)
        (SkipToTest(197, 1), "197/1", ["0197/1", "00197/01"]),  #291 (line in Coconut source)
        (SkipToShrink(5, 0, (2, 3, 0)), "5:cDa", ["5:CdA", "05:c1b0D1A1"]),  #292 (line in Coconut source)
        (SkipToShrink(21, 3, (5, 3, 27, 27, 26)), "21/3:fDbb2BA", ["21/3:fDbbBBba",]),  #293 (line in Coconut source)
        (SkipToShrink(3, 0, ()), "3:", [])]  #294 (line in Coconut source)
    assert [skipCompress(skip) for skip, _, _ in cases] == [text for _, text, _ in cases]  #296 (line in Coconut source)
    assert [  #297 (line in Coconut source)
        [skipDecompress(other) for other in [text, *others]] for _, text, others in cases  #298 (line in Coconut source)
        ] == [[Just(skip),] * (len(others) + 1) for skip, _, others in cases]  #299 (line in Coconut source)
    assert skipDecompress("x") == nothing == skipDecompress("3:!")  #300 (line in Coconut source)



if TYPE_CHECKING:  #303 (line in Coconut source)
    Tried = _coconut.TypeAliasType("Tried", '(_coconut.typing.Tuple[int, int, bool, bool])')  # type: _coconut.typing.TypeAlias  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    Tried = _coconut_type_alias('Tried', '(_coconut.typing.Tuple[int, int, bool, bool])', _coconut.globals())  #303 (line in Coconut source)



def skip_test(log: IORef[T.List[Tried]]) -> Property:  #306 (line in Coconut source)
    """
    Discards at size 1, and fails at size 2. Its shrinks alternate between
    passing and failing.
    """  #310 (line in Coconut source)

    @_coconut_partial(withTests, 5)  #312 (line in Coconut source)
    @property  #313 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #314 (line in Coconut source)
        size = await forAll(Gen.sized(Gen.constant))  #315 (line in Coconut source)
        should_pass, shrinks = await forAll(liftA2(  #316 (line in Coconut source)
            lambda a, b: (a, b),  #317 (line in Coconut source)
            Gen.shrink((lambda b: [] if b else [True,]), Gen.constant(size != 2)),  #318 (line in Coconut source)
            Gen.shrink((lambda n: range(n - 1, -1, -1)), Gen.constant(3))))  #319 (line in Coconut source)
# (which isn't checked for a failure)
        await cover(100, "Not 4", size != 4)  #322 (line in Coconut source)
        await evalIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(size, shrinks, size == 1, should_pass),]}, 2, ()))))  #323 (line in Coconut source)
        if size == 1:  #324 (line in Coconut source)
            return discard  #325 (line in Coconut source)
        return assert_(should_pass)  #326 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #312 (line in Coconut source)


    return prop  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip_test)  #306 (line in Coconut source)


def skip_run(skip: str) -> (_coconut.typing.Tuple[T.Any, T.List[Tried]]):  #331 (line in Coconut source)
    log: IORef[T.List[Tried]] = IORef([])  #332 (line in Coconut source)
    status: T.Any = report_of(withSkip(skip, skip_test(log))).reportStatus  #333 (line in Coconut source)
    return (status, unIO(readIORef(log)))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip_run)  #331 (line in Coconut source)


_shrinking = [(2, n, False, passes) for n in [3, 2, 1, 0] for passes in [False, True]]  #337 (line in Coconut source)


def test_skip():  #340 (line in Coconut source)
    runs = [skip_run(skip) for skip in ["", "3", "3:", "3:b2", "4", "3:bA"]]  #341 (line in Coconut source)
    assert [status.failure.failureShrinkPath for status, _ in runs[:4]] == [  #342 (line in Coconut source)
        (1, 1, 1), (1, 1, 1), (), (1, 1)]  #343 (line in Coconut source)
    assert [status for status, _ in runs[4:]] == [OK(), OK()]  #345 (line in Coconut source)
    assert [log for _, log in runs] == [  #346 (line in Coconut source)
        [(0, 3, False, True), (1, 3, True, True)] + _shrinking,  #347 (line in Coconut source)
        _shrinking,  #348 (line in Coconut source)
        [(2, 3, False, False),],  #349 (line in Coconut source)
        [(2, 3, False, False), (2, 2, False, False), (2, 1, False, False)],  #350 (line in Coconut source)
        [(3, 3, False, True), (4, 3, False, True)],  #351 (line in Coconut source)
        [(2, 3, False, False), (2, 2, False, False), (2, 2, False, True)]]  #352 (line in Coconut source)



def test_skip_to_reported():  #356 (line in Coconut source)
    log: IORef[T.List[Tried]] = IORef([])  #357 (line in Coconut source)
    report1 = report_of(skip_test(log))  #358 (line in Coconut source)
    failure1 = failure_of(skip_test(log))  #359 (line in Coconut source)
    skip = SkipToShrink(  #360 (line in Coconut source)
        report1.reportTests, report1.reportDiscards, failure1.failureShrinkPath)  #361 (line in Coconut source)
    report2 = report_of(withSkip(skip, skip_test(log)))  #363 (line in Coconut source)
    assert (  #364 (line in Coconut source)
        (report1.reportTests, report1.reportDiscards)  #365 (line in Coconut source)
        == (2, 1)  #366 (line in Coconut source)
        == (report2.reportTests, report2.reportDiscards))  #367 (line in Coconut source)
    assert report2.reportStatus.failure.failureShrinkPath == failure1.failureShrinkPath, _coconut_assert_msg('report2.reportStatus.failure.failureShrinkPath == failure1.failureShrinkPath', 'report2.reportStatus.failure.failureShrinkPath', report2.reportStatus.failure.failureShrinkPath, 'failure1.failureShrinkPath', failure1.failureShrinkPath)  #369 (line in Coconut source)
    assert report2.reportStatus.failure.failureLocation == failure1.failureLocation, _coconut_assert_msg('report2.reportStatus.failure.failureLocation == failure1.failureLocation', 'report2.reportStatus.failure.failureLocation', report2.reportStatus.failure.failureLocation, 'failure1.failureLocation', failure1.failureLocation)  #370 (line in Coconut source)


# Generators:



def test_shrink():  #376 (line in Coconut source)
    assert list(Shrink.towards(0, 100)) == [0, 50, 75, 88, 94, 97, 99]  #377 (line in Coconut source)
    assert list(Shrink.towards(500, 1000)) == [  #378 (line in Coconut source)
        500, 750, 875, 938, 969, 985, 993, 997, 999]  #379 (line in Coconut source)
    assert list(Shrink.towards(-50, -26)) == [-50, -38, -32, -29, -27]  #381 (line in Coconut source)
    assert list(Shrink.halves(15)) == [15, 7, 3, 1]  #382 (line in Coconut source)
    assert list(Shrink.list_("abc")) == [[], ["b", "c"], ["a", "c"], ["a", "b"]]  #383 (line in Coconut source)



def test_render_tree():  #386 (line in Coconut source)
    assert Gen.renderTree(0, SEED, fromTree(mk_tree(3))) == """
 3
 ├╼ 0
 └╼ 2
    ├╼ 0
    └╼ 1
       └╼ 0
"""[1:]  #394 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #397 (line in Coconut source)

def sampled(g: Gen.Gen[_coconut_typevar_A_0], n: int=200) -> T.List[_coconut_typevar_A_0]:  #397 (line in Coconut source)
    return [  #398 (line in Coconut source)
        found.x.value for i in range(n)  #399 (line in Coconut source)
        for found in [Gen.evalGen(i % 100, SeedM.from_(i), g),] if  #400 (line in Coconut source)
        (isinstance)(found, Just)]  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampled)  #397 (line in Coconut source)


def test_generators():  #405 (line in Coconut source)
    assert {*sampled(Gen.enumBounded(Ordering))} == {LT(), EQ(), GT()}  #406 (line in Coconut source)
    assert all((c in "0123456789abcdefABCDEF" for c in sampled(Gen.hexit)))  #407 (line in Coconut source)
    assert all((-5 <= x < 5 for x in sampled(Gen.double(Range.constant(-5.0, 5.0)))))  #408 (line in Coconut source)
    assert all(  #409 (line in Coconut source)
        (3 <= len(xs) <= 6 for xs in sampled(Gen.list(Range.constant(3, 6), Gen.bool))))  #410 (line in Coconut source)
    assert all(  #412 (line in Coconut source)
        (len(xs) == 5  #413 (line in Coconut source)
        for xs in sampled(Gen.set(Range.singleton(5), Gen.int(Range.constant(0, 9))))))  #414 (line in Coconut source)
    assert all((sorted(xs) == list("abcd") for xs in sampled(Gen.shuffle("abcd"))))  #416 (line in Coconut source)
    assert all((xs == sorted(xs) for xs in sampled(Gen.subsequence(range(10)))))  #417 (line in Coconut source)
    assert len(sampled(Gen.filter((_coconut_complex_partial(_coconut.operator.eq, {1: 7}, 2, ())), Gen.int(Range.constant(0, 9))))) == 200  #418 (line in Coconut source)
    assert sampled(Gen.discard) == []  #419 (line in Coconut source)
    assert {*sampled(Gen.maybe(Gen.constant(1)))} == {nothing, Just(1)}  #420 (line in Coconut source)
    assert {*map(type, sampled(Gen.either(Gen.bool, Gen.alpha)))} == {Left, Right}  #421 (line in Coconut source)



def test_ranges():  #424 (line in Coconut source)
    assert Range.bounds(99, Range.linear(0, 10)) == (0, 10)  #425 (line in Coconut source)
    assert Range.bounds(50, Range.linearFrom(0, -10, 10)) == (-5, 5)  #426 (line in Coconut source)
    assert Range.bounds(0, Range.exponential(1, 512)) == (1, 1)  #427 (line in Coconut source)
    assert Range.bounds(99, Range.exponential(1, 512)) == (1, 512)  #428 (line in Coconut source)
    assert Range.origin(Range.constantFrom(2000, 1970, 2100)) == 2000  #429 (line in Coconut source)



class _coconut_union_Expr(_coconut.union_base):  #432 (line in Coconut source)
    __slots__ = ()  #432 (line in Coconut source)
    if TYPE_CHECKING:  #432 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Num], _coconut.typing.Type[Add], _coconut.typing.Type[Neg]], ...]]'  #432 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #432 (line in Coconut source)
    else:  #432 (line in Coconut source)
        _coconut_union_variants = ('Num', 'Add', 'Neg')  #432 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #432 (line in Coconut source)
class Num(_coconut_union_Expr, _coconut.typing.NamedTuple("Num", [("n", 'int')]), _coconut.union_variant):  #433 (line in Coconut source)
    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ('n',)  #433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        n: int  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #433 (line in Coconut source)
class Add(_coconut_union_Expr, _coconut.typing.NamedTuple("Add", [("a", 'Expr'), ("b", 'Expr')]), _coconut.union_variant):  #434 (line in Coconut source)
    __slots__ = ()  #434 (line in Coconut source)
    _coconut_is_data = True  #434 (line in Coconut source)
    __match_args__ = ('a', 'b')  #434 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #434 (line in Coconut source)
    def __eq__(self, other):  #434 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #434 (line in Coconut source)
    def __hash__(self):  #434 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #434 (line in Coconut source)
    if not TYPE_CHECKING:  #434 (line in Coconut source)
        a: Expr  #434 (line in Coconut source)
        b: Expr  #434 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #434 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #434 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #434 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #434 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #434 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #434 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #434 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #434 (line in Coconut source)
class Neg(_coconut_union_Expr, _coconut.typing.NamedTuple("Neg", [("e", 'Expr')]), _coconut.union_variant):  #435 (line in Coconut source)
    __slots__ = ()  #435 (line in Coconut source)
    _coconut_is_data = True  #435 (line in Coconut source)
    __match_args__ = ('e',)  #435 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #435 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #435 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #435 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #435 (line in Coconut source)
    def __eq__(self, other):  #435 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #435 (line in Coconut source)
    def __hash__(self):  #435 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #435 (line in Coconut source)
    if not TYPE_CHECKING:  #435 (line in Coconut source)
        e: Expr  #435 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #435 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #435 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #435 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #435 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #435 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (e,) = _coconut.data_field_getters(1)  #435 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #435 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('e',))  #435 (line in Coconut source)


if TYPE_CHECKING:  #432 (line in Coconut source)
    Expr = Num | Add | Neg  #432 (line in Coconut source)
else:  #432 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Num, Add, Neg)  #432 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #432 (line in Coconut source)
    Expr = _coconut_union_Expr  #432 (line in Coconut source)

if TYPE_CHECKING:  #438 (line in Coconut source)
    def size_of(e: Expr) -> int:  #438 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #438 (line in Coconut source)
            if _coconut.isinstance(e, Num) or _coconut.isinstance(e, Add) or _coconut.isinstance(e, Neg):  #438 (line in Coconut source)
                pass  #438 (line in Coconut source)
            else:  #438 (line in Coconut source)
                _coconut.match_must_be_total(e)  #438 (line in Coconut source)
        if _coconut.isinstance(e, Num):  #440 (line in Coconut source)
            return 1  #440 (line in Coconut source)
        if _coconut.isinstance(e, Add):  #441 (line in Coconut source)
            a = e.a  #441 (line in Coconut source)
            b = e.b  #441 (line in Coconut source)
            return 1 + size_of(a) + size_of(b)  #441 (line in Coconut source)
        if _coconut.isinstance(e, Neg):  #442 (line in Coconut source)
            _coconut_case_e_0 = e.e  #442 (line in Coconut source)
            return 1 + size_of(_coconut_case_e_0)  #442 (line in Coconut source)


        raise _coconut.NotImplementedError  #438 (line in Coconut source)
else:  #438 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'int'})  #438 (line in Coconut source)
    def size_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #438 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #438 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
        if not _coconut_match_check_1:  #440 (line in Coconut source)
            if _coconut_match_args_len == 1:  #440 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Num):  #440 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Num and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Num, 'Num', 1)  #440 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #440 (line in Coconut source)
                        if not _coconut_match_kwargs:  #440 (line in Coconut source)
                            _coconut_match_check_1 = True  #440 (line in Coconut source)
            if _coconut_match_check_1:  #440 (line in Coconut source)

                return 1  #440 (line in Coconut source)

        if not _coconut_match_check_1:  #441 (line in Coconut source)
            if _coconut_match_args_len == 1:  #441 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Add):  #441 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Add and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Add, 'Add', 2)  #441 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #441 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4[0]  #441 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_1 = True  #441 (line in Coconut source)
            if _coconut_match_check_1:  #441 (line in Coconut source)
                a = _coconut_match_set_name_a  #441 (line in Coconut source)
                b = _coconut_match_set_name_b  #441 (line in Coconut source)

                return 1 + size_of(a) + size_of(b)  #441 (line in Coconut source)

        if not _coconut_match_check_1:  #442 (line in Coconut source)
            if _coconut_match_args_len == 1:  #442 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #442 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Neg):  #442 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Neg and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Neg, 'Neg', 1)  #442 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #442 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_6[0]  #442 (line in Coconut source)
                        if not _coconut_match_kwargs:  #442 (line in Coconut source)
                            _coconut_match_check_1 = True  #442 (line in Coconut source)
            if _coconut_match_check_1:  #442 (line in Coconut source)
                e = _coconut_match_set_name_e  #442 (line in Coconut source)

                return 1 + size_of(e)  #442 (line in Coconut source)



        if _coconut_match_check_1 is False:  #438 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def size_of', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)




gen_expr: Gen.Gen[Expr] = Gen.recursive(  #445 (line in Coconut source)
    Gen.choice,  #446 (line in Coconut source)
    [Gen.int(Range.linear(0, 100)).__fmap__(Num),], _coconut_implicit_lambda(lambda _=None:  #447 (line in Coconut source)
    [Gen.subterm2(gen_expr, gen_expr, Add), Gen.subterm(gen_expr, Neg)]))  #448 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)


def test_recursive_shrinks_to_subterms():  #452 (line in Coconut source)
    if TYPE_CHECKING:  #453 (line in Coconut source)
        @_coconut_tco  #453 (line in Coconut source)
        def has_big_neg(e: Expr) -> bool:  #453 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #453 (line in Coconut source)
                if _coconut.isinstance(e, Neg) or _coconut.isinstance(e, Num) or _coconut.isinstance(e, Add):  #453 (line in Coconut source)
                    pass  #453 (line in Coconut source)
                else:  #453 (line in Coconut source)
                    _coconut.match_must_be_total(e)  #453 (line in Coconut source)
            if _coconut.isinstance(e, Neg) and _coconut.isinstance(e.e, Num) and _coconut.bool():  #455 (line in Coconut source)
                n = e.e.n  #455 (line in Coconut source)
                return n >= 10  #455 (line in Coconut source)
            if _coconut.isinstance(e, Neg):  #456 (line in Coconut source)
                _coconut_case_e_1 = _coconut_sentinel  #456 (line in Coconut source)
                return has_big_neg(_coconut_case_e_1)  #456 (line in Coconut source)
            if _coconut.isinstance(e, Num):  #457 (line in Coconut source)
                return False  #457 (line in Coconut source)
            if _coconut.isinstance(e, Add):  #458 (line in Coconut source)
                a = e.a  #458 (line in Coconut source)
                b = e.b  #458 (line in Coconut source)
                return has_big_neg(a) or has_big_neg(b)  #458 (line in Coconut source)

            raise _coconut.NotImplementedError  #453 (line in Coconut source)
    else:  #453 (line in Coconut source)
        @_coconut_tco  #453 (line in Coconut source)
        @_coconut_match_params('1 e', {"e": 'Expr', "return": 'bool'}, closure={"Expr": lambda: Expr, "bool": lambda: bool})  #453 (line in Coconut source)
        def has_big_neg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)

            def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #453 (line in Coconut source)
                return (_coconut_match_args, _coconut_match_kwargs,)  #453 (line in Coconut source)
            while True:  #453 (line in Coconut source)
                _coconut_match_check_2 = False  # type: _coconut.bool  #453 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #453 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
                if not _coconut_match_check_2:  #455 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #455 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #455 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Neg):  #455 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Neg and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Neg, 'Neg', 1)  #455 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #455 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_8[0]  #455 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_9, Num):  #455 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Num and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Num, 'Num', 1)  #455 (line in Coconut source)
                                    if _coconut_match_temp_10 is not None:  #455 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_10[0]  #455 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                                            _coconut_match_check_2 = True  #455 (line in Coconut source)
                    if _coconut_match_check_2:  #455 (line in Coconut source)
                        n = _coconut_match_set_name_n  #455 (line in Coconut source)

                        return n >= 10  #455 (line in Coconut source)

                if not _coconut_match_check_2:  #456 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #456 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #456 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Neg):  #456 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Neg and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Neg, 'Neg', 1)  #456 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #456 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_12[0]  #456 (line in Coconut source)
                                if not _coconut_match_kwargs:  #456 (line in Coconut source)
                                    _coconut_match_check_2 = True  #456 (line in Coconut source)
                    if _coconut_match_check_2:  #456 (line in Coconut source)
                        e = _coconut_match_set_name_e  #456 (line in Coconut source)

                        try:  #456 (line in Coconut source)
                            _coconut_tre_check_0 = has_big_neg is _coconut_recursive_func_0  #456 (line in Coconut source)
                        except _coconut.NameError:  #456 (line in Coconut source)
                            _coconut_tre_check_0 = False  #456 (line in Coconut source)
                        if _coconut_tre_check_0:  #456 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(e)  #456 (line in Coconut source)
                            continue  #456 (line in Coconut source)
                        else:  #456 (line in Coconut source)
                            return _coconut_tail_call_of(has_big_neg)(e)  #456 (line in Coconut source)


                if not _coconut_match_check_2:  #457 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #457 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #457 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, Num):  #457 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Num and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Num, 'Num', 1)  #457 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #457 (line in Coconut source)
                                if not _coconut_match_kwargs:  #457 (line in Coconut source)
                                    _coconut_match_check_2 = True  #457 (line in Coconut source)
                    if _coconut_match_check_2:  #457 (line in Coconut source)

                        return False  #457 (line in Coconut source)

                if not _coconut_match_check_2:  #458 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #458 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[0]  #458 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Add):  #458 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Add and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, Add, 'Add', 2)  #458 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #458 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_16[0]  #458 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_16[1]  #458 (line in Coconut source)
                                if not _coconut_match_kwargs:  #458 (line in Coconut source)
                                    _coconut_match_check_2 = True  #458 (line in Coconut source)
                    if _coconut_match_check_2:  #458 (line in Coconut source)
                        a = _coconut_match_set_name_a  #458 (line in Coconut source)
                        b = _coconut_match_set_name_b  #458 (line in Coconut source)

                        if TYPE_CHECKING:  #458 (line in Coconut source)
                            return has_big_neg(a) or has_big_neg(b)  #458 (line in Coconut source)
                        else:  #458 (line in Coconut source)
                            _coconut_tail_operand_0 = has_big_neg(a)  #458 (line in Coconut source)
                            if _coconut_tail_operand_0:  #458 (line in Coconut source)
                                return _coconut_tail_operand_0  #458 (line in Coconut source)
                            try:  #458 (line in Coconut source)
                                _coconut_tre_check_0 = has_big_neg is _coconut_recursive_func_0  #458 (line in Coconut source)
                            except _coconut.NameError:  #458 (line in Coconut source)
                                _coconut_tre_check_0 = False  #458 (line in Coconut source)
                            if _coconut_tre_check_0:  #458 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(b)  #458 (line in Coconut source)
                                continue  #458 (line in Coconut source)
                            else:  #458 (line in Coconut source)
                                return _coconut_tail_call_of(has_big_neg)(b)  #458 (line in Coconut source)



                if _coconut_match_check_2 is False:  #453 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def has_big_neg', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)
                return None  #453 (line in Coconut source)

        _coconut_recursive_func_0 = has_big_neg  #453 (line in Coconut source)



    @_coconut_partial(withTests, 1000)  #460 (line in Coconut source)
    @property  #461 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #462 (line in Coconut source)
        e = await forAll(gen_expr)  #463 (line in Coconut source)
        return assert_(not has_big_neg(e))  #464 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #460 (line in Coconut source)


    assert [note.text() for note in failure_of(prop).failureAnnotations] == [  #466 (line in Coconut source)
        "Neg (Num 10)",]  #467 (line in Coconut source)



def test_transformed_generators():  #471 (line in Coconut source)
# (a generator with IO in it)
    log: IORef[int] = IORef(0)  #473 (line in Coconut source)

    @property  #475 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #476 (line in Coconut source)
        n: int = await forAll(Gen.int(Range.linear(0, 10)).__bind__(  #477 (line in Coconut source)
            lambda n: Gen.GenT.__liftIO__(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))).__fmap__(const(n))))  #478 (line in Coconut source)
        return assert_(n <= 10)  #480 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #475 (line in Coconut source)


    assert report_of(prop).reportStatus == OK()  #482 (line in Coconut source)
    assert unIO(readIORef(log)) == 100  #483 (line in Coconut source)


# Properties:



def minimal(*gens, holds) -> T.List[str]:  #489 (line in Coconut source)
    """What the values that make a property fail shrink to."""  #490 (line in Coconut source)

    @property  #492 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #493 (line in Coconut source)
        found = await traverse_list(forAll, gens)  #494 (line in Coconut source)
        return assert_(holds(*found))  #495 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #492 (line in Coconut source)


    return [note.text() for note in failure_of(prop).failureAnnotations]  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimal)  #489 (line in Coconut source)


def traverse_list(func, gens) -> PropertyT[IO, T.Any]:  #500 (line in Coconut source)
    return reduce(  #501 (line in Coconut source)
        lambda acc, g: acc.__bind__(lambda xs: func(g).__fmap__(lambda x: xs + [x,])),  #502 (line in Coconut source)
        gens,  #503 (line in Coconut source)
        PropertyT.__pure__([]))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_list)  #500 (line in Coconut source)


def test_shrinks_to_minimal():  #508 (line in Coconut source)
    ints = Gen.list(Range.linear(0, 100), Gen.int(Range.linear(0, 1000)))  #509 (line in Coconut source)
    assert minimal(ints, holds=(lambda xs: sum(xs) < 50)) == ["[ 50 ]",]  #510 (line in Coconut source)
    assert minimal(ints, holds=(lambda xs: len(xs) < 3)) == ["[ 0 , 0 , 0 ]",]  #511 (line in Coconut source)
# (as in Haskell, the search for the smallest number goes on from where it was, so it might not be 1)
    assert re.fullmatch(  #513 (line in Coconut source)
        r"\[ \d+ , 0 \]", minimal(ints, holds=(lambda xs: sorted(xs) == xs))[0])  #514 (line in Coconut source)
    assert minimal(  #516 (line in Coconut source)
        Gen.int(Range.linear(0, 100)),  #517 (line in Coconut source)
        Gen.int(Range.linear(0, 100)),  #518 (line in Coconut source)
        holds=(lambda a, b: a <= b)  #519 (line in Coconut source)
        ) == ["1", "0"]  #520 (line in Coconut source)



def test_failures():  #523 (line in Coconut source)
    def error_of(thunk: _coconut.typing.Callable[[], T.Any]) -> str:  #524 (line in Coconut source)
        return failure_of(property(thunk)).failureMessage  #524 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_of, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str})  #524 (line in Coconut source)


    assert error_of(_coconut_implicit_lambda(lambda _=None: evalEither(Left("oh no")))) == '"oh no"'  #525 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalMaybe(nothing))) == "the value was Nothing"  #526 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: eval(_coconut_implicit_lambda(lambda _=None: 1 // 0)))).startswith(  #527 (line in Coconut source)
        "━━━ Exception (ZeroDivisionError) ━━━\n")  #528 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalIO(IO(_coconut_implicit_lambda(lambda _=None: 1 // 0))))).startswith(  #530 (line in Coconut source)
        "━━━ Exception (ZeroDivisionError) ━━━\n")  #531 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalNF(_coconut_implicit_lambda(lambda _=None: [x // 0 for x in (1, 2)])))).startswith(  #533 (line in Coconut source)
        "━━━ Value could not be evaluated to normal form ━━━\n━━━ Exception (ZeroDivisionError) ━━━\n")  #534 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: 1 // 0)).startswith("━━━ Exception (ZeroDivisionError) ━━━\n")  #536 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: PropertyT.__fail__("just because"))) == "just because"  #537 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: Gen.bool)).startswith("━━━ Exception (TypeError) ━━━\n")  #538 (line in Coconut source)
    assert [report_of(property(m)).reportStatus for m in [  #539 (line in Coconut source)
        evalEither(Right(1)),  #540 (line in Coconut source)
        evalMaybe(Just(1)),  #541 (line in Coconut source)
        evalNF(_coconut_implicit_lambda(lambda _=None: [1,])),  #542 (line in Coconut source)
        evalIO(pure(1)),  #543 (line in Coconut source)
        diff(1, (_coconut.operator.lt), 2), (_coconut_op_U2f_U3d_U3d)(1,  #544 (line in Coconut source)
        2),  #545 (line in Coconut source)
        tripping(3, show, (lambda s: Just(int(s))))  #546 (line in Coconut source)
        ]] == [OK(),] * 7  #547 (line in Coconut source)



def test_tripping_failure():  #550 (line in Coconut source)
    found = failure_of(property(tripping(123, (lambda n: str(n)[:2]), (lambda s: Just(int(s))))))  #551 (line in Coconut source)
    assert found.failureMessage == '━━━ Intermediate ━━━\n"12"', _coconut_assert_msg('found.failureMessage == \'\u2501\u2501\u2501 Intermediate \u2501\u2501\u2501\\n"12"\'', 'found.failureMessage', found.failureMessage)  #552 (line in Coconut source)
    assert found.failureDiff is not None, _coconut_assert_msg('found.failureDiff is not None', 'found.failureDiff', found.failureDiff)  #553 (line in Coconut source)



def test_giving_up():  #556 (line in Coconut source)
    report = report_of(withDiscards(20, property(discard)))  #557 (line in Coconut source)
    assert (report.reportStatus, report.reportTests, report.reportDiscards) == (  #558 (line in Coconut source)
        GaveUp(), 0, 20)  #559 (line in Coconut source)



def test_limits():  #563 (line in Coconut source)
    big = Gen.int(Range.constant(500, 1000))  #564 (line in Coconut source)

    @property  #566 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #567 (line in Coconut source)
        n = await forAll(big)  #568 (line in Coconut source)
        return assert_(n < 500)  #569 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #566 (line in Coconut source)


    assert failure_of(withShrinks(0, prop)).failureShrinks == 0  #571 (line in Coconut source)
    assert failure_of(prop).failureShrinks == 1  #572 (line in Coconut source)
    assert report_of(withTests(7, property(success))).reportTests == 7  #573 (line in Coconut source)



def test_coverage():  #576 (line in Coconut source)
    @property  #577 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #578 (line in Coconut source)
        n = await forAll(Gen.int(Range.constant(0, 9)))  #579 (line in Coconut source)
        await classify("even", n % 2 == 0)  #580 (line in Coconut source)
        await label("any")  #581 (line in Coconut source)
        await collect(n < 5)  #582 (line in Coconut source)
        return cover(95, "small", n < 9)  #583 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #577 (line in Coconut source)


    report = report_of(withTests(500, prop))  #585 (line in Coconut source)
    counts = {name: l.labelAnnotation for name, l in report.reportCoverage.items()}  #586 (line in Coconut source)
    assert counts["any"] == 500 == counts["True"] + counts["False"]  #587 (line in Coconut source)
    assert 200 < counts["even"] < 300  #588 (line in Coconut source)
    assert report.reportStatus.failure.failureMessage == "Labels not sufficiently covered after 500 tests", _coconut_assert_msg('report.reportStatus.failure.failureMessage == "Labels not sufficiently covered after 500 tests"', 'report.reportStatus.failure.failureMessage',  #589 (line in Coconut source)
        report.reportStatus.failure.failureMessage)  #590 (line in Coconut source)
    confident = report_of(verifiedTermination(withConfidence(1000, prop)))  #593 (line in Coconut source)
    assert confident.reportStatus.failure.failureMessage.startswith(  #594 (line in Coconut source)
        "Test coverage cannot be reached after ")  #595 (line in Coconut source)



def test_retries():  #599 (line in Coconut source)
# a test that only fails the second time that it sees each value
    seen: IORef[T.Dict[int, int]] = IORef({})  #601 (line in Coconut source)

    @property  #603 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #604 (line in Coconut source)
        n = await forAll(Gen.int(Range.constant(0, 100)))  #605 (line in Coconut source)
        times = await evalIO(readIORef(seen))  #606 (line in Coconut source)
        await evalIO(writeIORef(seen, {**times, n: times.get(n, 0) + 1}))  #607 (line in Coconut source)
        return assert_(times.get(n, 0) != 1)  #608 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #603 (line in Coconut source)


    assert failure_of(withRetries(3, prop)).failureShrinks > 0  #610 (line in Coconut source)


# Reports:



@property  #616 (line in Coconut source)
async def report_example() -> PropertyT[IO, Unit]:  #617 (line in Coconut source)
    n = await forAll(  #618 (line in Coconut source)
        Gen.int(Range.linear(0, 1000)))  #619 (line in Coconut source)
    await annotateShow(n + 1)  #621 (line in Coconut source)
    await footnote("a footnote")  #622 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)([n, 2], [min(n, 7), 2])  #623 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(report_example)  #616 (line in Coconut source)


def test_report(capsys):  #626 (line in Coconut source)
    unIO(recheckAt(SEED, "", report_example))  #627 (line in Coconut source)
    lines = capsys.readouterr().out.split("\n")  #628 (line in Coconut source)
    text = "\n".join((line.rstrip() for line in lines))  #629 (line in Coconut source)
    assert re.match(  #630 (line in Coconut source)
        r"  ✗ <interactive> failed at .*test_hedgehog\.\w+:\d+:5\n    after \d+ tests? and \d+ shrinks?",  #631 (line in Coconut source)
        text)  #632 (line in Coconut source)
    unnumbered = [re.sub(r"^ +\d* ┃ ?", "", line) for line in lines]  #634 (line in Coconut source)
    source = unnumbered[unnumbered.index("@property"):]  #635 (line in Coconut source)
    assert (  #636 (line in Coconut source)
        "async def report_example() -> PropertyT[IO, Unit]:" in source[1]  #637 (line in Coconut source)
        or "report_example" in source[1])  #638 (line in Coconut source)
    assert "    │ 8" in source and "    │ 9" in source  #640 (line in Coconut source)
    i = source.index("    │ ━━━ Failed (- lhs) (+ rhs) ━━━")  #641 (line in Coconut source)
    assert set(source[i - 1].strip()) == {"^"}  #642 (line in Coconut source)
    assert source[i + 1:i + 3] == ["    │ - [ 8 , 2 ]", "    │ + [ 7 , 2 ]"]  #643 (line in Coconut source)
    assert "\n    a footnote\n" in text, _coconut_assert_msg('"\\n    a footnote\\n" in text', 'text', text)  #644 (line in Coconut source)
    again = re.search(r'recheckAt\((Seed\(\d+, \d+\)), "(.*)", <property>\)', text)  #645 (line in Coconut source)
    assert again is not None, _coconut_assert_msg('again is not None', 'again', again)  #646 (line in Coconut source)
    assert Seed(*map(int, re.findall(r"\d+", again[1]))) == SEED  #647 (line in Coconut source)
    unIO(recheckAt(SEED, again[2], report_example))  #648 (line in Coconut source)
    assert again[0] in capsys.readouterr().out  #649 (line in Coconut source)



class Settings(_coconut.typing.NamedTuple("Settings", [("name", 'str'), ("sizes", 'T.List[int]'), ("notes", 'T.Dict[str, str]')])):  #652 (line in Coconut source)
    __slots__ = ()  #652 (line in Coconut source)
    _coconut_is_data = True  #652 (line in Coconut source)
    __match_args__ = ('name', 'sizes', 'notes')  #652 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #652 (line in Coconut source)
    def __eq__(self, other):  #652 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #652 (line in Coconut source)
    def __hash__(self):  #652 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #652 (line in Coconut source)
    if not TYPE_CHECKING:  #652 (line in Coconut source)
        name: str  #652 (line in Coconut source)
        sizes: T.List[int]  #652 (line in Coconut source)
        notes: T.Dict[str, str]  #652 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #652 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #652 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #652 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #652 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #652 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, sizes, notes,) = _coconut.data_field_getters(3)  #652 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #652 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'sizes', 'notes'))  #652 (line in Coconut source)


def test_line_diffs():  #655 (line in Coconut source)
    old = Settings("some name", list(range(1000, 1030)), {"a": "b"})  #656 (line in Coconut source)
    new = old._replace(sizes=[n if n != 1001 else 7 for n in old.sizes], notes={})  #657 (line in Coconut source)
    found = diffOf(old, new)  #658 (line in Coconut source)
    assert (isinstance)(found, Just)  #659 (line in Coconut source)
    lines = renderValueDiff(found.x).split("\n")  #660 (line in Coconut source)
    assert lines[:7] == [  #661 (line in Coconut source)
        "  Settings",  #662 (line in Coconut source)
        '    "some name" [',  #663 (line in Coconut source)
        "      1000",  #664 (line in Coconut source)
        "-   , 1001",  #665 (line in Coconut source)
        "+   , 7",  #666 (line in Coconut source)
        "    , 1002",  #667 (line in Coconut source)
        "    , 1003"]  #668 (line in Coconut source)
    assert lines[-4:] == [  #670 (line in Coconut source)
        "    ]", '-   fromList [ ( "a" , "b" ) ]', "+   fromList []", ""]  #671 (line in Coconut source)
    assert [renderLineDiff(line) for line in toLineDiff(found.x)] == lines[:-1]  #673 (line in Coconut source)



def test_report_of_exception(capsys):  #676 (line in Coconut source)
    @property  #677 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #678 (line in Coconut source)
        n = await forAll(Gen.int(Range.linear(0, 1000)))  #679 (line in Coconut source)
        [1, 2, 3][n]  #680 (line in Coconut source)
        return success  #681 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #677 (line in Coconut source)


    assert not unIO(check(prop))  #683 (line in Coconut source)
    out = capsys.readouterr().out  #684 (line in Coconut source)
    assert "│ 3\n" in out, _coconut_assert_msg('"\u2502 3\\n" in out', 'out', out)  #685 (line in Coconut source)
    assert re.search(  #686 (line in Coconut source)
        r"\^+\n.*│ ━━━ Exception \(IndexError\) ━━━\n.*│ list index out of range\n", out)  #687 (line in Coconut source)



def test_report_coverage(capsys):  #691 (line in Coconut source)
    @property  #692 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #693 (line in Coconut source)
        await cover(50, "always", True)  #694 (line in Coconut source)
        return cover(50, "never", False)  #695 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #692 (line in Coconut source)


    assert not unIO(check(prop))  #697 (line in Coconut source)
    out = capsys.readouterr().out  #698 (line in Coconut source)
    assert "    always 100% ████████████████████ ✓ 50%\n  ⚠ never    0% ···················· ✗ 50%\n" in out, _coconut_assert_msg('"    always 100% \u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588 \u2713 50%\\n  \u26a0 never    0% \xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7 \u2717 50%\\n" in out', 'out', out)  #699 (line in Coconut source)
    assert "Failed (0% coverage)" in out, _coconut_assert_msg('"Failed (0% coverage)" in out', 'out', out)  #703 (line in Coconut source)


# State machines:



class Put(_coconut.typing.NamedTuple("Put", [("key", 'Var[str]'), ("value", 'int')])):  #709 (line in Coconut source)
    __slots__ = ()  #709 (line in Coconut source)
    _coconut_is_data = True  #709 (line in Coconut source)
    __match_args__ = ('key', 'value')  #709 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #709 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #709 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #709 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #709 (line in Coconut source)
    def __eq__(self, other):  #709 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #709 (line in Coconut source)
    def __hash__(self):  #709 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #709 (line in Coconut source)
    if not TYPE_CHECKING:  #709 (line in Coconut source)
        key: Var[str]  #709 (line in Coconut source)
        value: int  #709 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #709 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #709 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #709 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #709 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #709 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #709 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #709 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #709 (line in Coconut source)
class Fetch(_coconut.typing.NamedTuple("Fetch", [("key", 'Var[str]')])):  #710 (line in Coconut source)
    __slots__ = ()  #710 (line in Coconut source)
    _coconut_is_data = True  #710 (line in Coconut source)
    __match_args__ = ('key',)  #710 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #710 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #710 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #710 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #710 (line in Coconut source)
    def __eq__(self, other):  #710 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #710 (line in Coconut source)
    def __hash__(self):  #710 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #710 (line in Coconut source)
    if not TYPE_CHECKING:  #710 (line in Coconut source)
        key: Var[str]  #710 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #710 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #710 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #710 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #710 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #710 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #710 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #710 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #710 (line in Coconut source)
class New(_coconut.typing.NamedTuple("New", [("name", 'str')])):  #711 (line in Coconut source)
    __slots__ = ()  #711 (line in Coconut source)
    _coconut_is_data = True  #711 (line in Coconut source)
    __match_args__ = ('name',)  #711 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #711 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #711 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #711 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #711 (line in Coconut source)
    def __eq__(self, other):  #711 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #711 (line in Coconut source)
    def __hash__(self):  #711 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #711 (line in Coconut source)
    if not TYPE_CHECKING:  #711 (line in Coconut source)
        name: str  #711 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #711 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #711 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #711 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #711 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #711 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #711 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #711 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #711 (line in Coconut source)


def store_commands(ref: IORef[T.Dict[str, int]], has_bug: bool) -> T.List[Command]:  #714 (line in Coconut source)
    """
    A store of ints: New gives a key, which Put and Fetch use. (The model's
    state has the keys, as Vars, with their values.)
    """  #718 (line in Coconut source)
    new = Command(  #719 (line in Coconut source)
        lambda state: Just(Gen.string(Range.linear(1, 5), Gen.lower).__fmap__(New)),  #720 (line in Coconut source)
        lambda input_: modifyIORef(ref, lambda d: {**d, input_.name: 0}).__fmap__(  #721 (line in Coconut source)
            const(input_.name)), [  #722 (line in Coconut source)
            Require(lambda state, input_: all((name != input_.name for name, _, _ in state))),  #725 (line in Coconut source)
            Update(lambda state, input_, output: state + [(input_.name, output, 0),])])  #726 (line in Coconut source)
    put = Command(  #729 (line in Coconut source)
        lambda state: Just(liftA2(  #730 (line in Coconut source)
            Put, Gen.element([var for _, var, _ in state]), Gen.int(Range.linear(0, 200))  #731 (line in Coconut source)
        )) if state else nothing,  #732 (line in Coconut source)
        lambda input_: modifyIORef(  #733 (line in Coconut source)
            ref,  #734 (line in Coconut source)
            lambda d: {  #735 (line in Coconut source)
                **d,  #736 (line in Coconut source)
                concrete(input_.key): min(  #737 (line in Coconut source)
                    input_.value, 100  #738 (line in Coconut source)
                ) if has_bug else input_.value}), [  #739 (line in Coconut source)
            Require(lambda state, input_: any((var == input_.key for _, var, _ in state))),  #743 (line in Coconut source)
            Update(lambda state, input_, output: [  #744 (line in Coconut source)
                (name, var, input_.value if var == input_.key else value)  #745 (line in Coconut source)
                for name, var, value in state])])  #746 (line in Coconut source)
    fetch = Command(  #750 (line in Coconut source)
        lambda state: Just(  #751 (line in Coconut source)
            Gen.element([var for _, var, _ in state]).__fmap__(Fetch)  #752 (line in Coconut source)
        ) if state else nothing,  #753 (line in Coconut source)
        lambda input_: readIORef(ref).__fmap__(lambda d: d[concrete(input_.key)]), [  #754 (line in Coconut source)
            Require(lambda state, input_: any((var == input_.key for _, var, _ in state))),  #756 (line in Coconut source)
            Ensure(lambda before, after, input_, output: ((_coconut_op_U3d_U3d_U3d)(  #757 (line in Coconut source)
                output, next((value for _, var, value in after if var == input_.key)))))])  #758 (line in Coconut source)
    return [new, put, fetch]  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store_commands)  #714 (line in Coconut source)


def store_test(has_bug: bool) -> Property:  #765 (line in Coconut source)
    ref: IORef[T.Dict[str, int]] = IORef({})  #766 (line in Coconut source)
    commands = store_commands(ref, has_bug)  #767 (line in Coconut source)

    @property  #769 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #770 (line in Coconut source)
        actions = await forAll(Gen.sequential(Range.linear(1, 50), [], commands))  #771 (line in Coconut source)
        await evalIO(writeIORef(ref, {}))  #772 (line in Coconut source)
        return executeSequential([], actions)  #773 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #769 (line in Coconut source)


    return prop  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store_test)  #765 (line in Coconut source)


def test_sequential():  #778 (line in Coconut source)
    assert report_of(store_test(False)).reportStatus == OK()  #779 (line in Coconut source)
    assert ((re.sub)(r"Var \d+ =", "Var =", failure_of(store_test(True)).failureAnnotations[0].text())).split("\n") == ['Var = New "a"', "Var = Put (Var 0) 101", "Var = Fetch (Var 0)"]  #780 (line in Coconut source)



def meet(barrier: threading.Barrier) -> None:  #784 (line in Coconut source)
    """Wait for another thread to get here too, if there is one."""  #785 (line in Coconut source)
    try:  #786 (line in Coconut source)
        barrier.wait(0.25)  #787 (line in Coconut source)
    except threading.BrokenBarrierError:  #788 (line in Coconut source)
        barrier.reset()  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meet)  #784 (line in Coconut source)


def test_parallel():  #792 (line in Coconut source)
    ref: IORef[int] = IORef(0)  #793 (line in Coconut source)
    barrier = threading.Barrier(2)  #794 (line in Coconut source)

    @_coconut_tco  #796 (line in Coconut source)
    def count_command(tick: IO[int]) -> Command:  #796 (line in Coconut source)
        return _coconut_tail_call_of(Command)(  #796 (line in Coconut source)
            const(Just(Gen.constant("count"))),  #797 (line in Coconut source)
            const(tick), [  #798 (line in Coconut source)
                Update(lambda state, _, output: state + 1),  #800 (line in Coconut source)
                Ensure(lambda before, after, input_, output: (_coconut_op_U3d_U3d_U3d)(output, after))])  #801 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_command, None, lambda: {"IO": lambda: IO, "int": lambda: int, "Command": lambda: Command})  #796 (line in Coconut source)


    def counts(tick: IO[int]) -> Property:  #805 (line in Coconut source)
        @_coconut_partial(withTests, 20)  #806 (line in Coconut source)
        @_coconut_partial(withRetries, 5)  #807 (line in Coconut source)
        @property  #808 (line in Coconut source)
        async def prop() -> PropertyT[IO, Unit]:  #809 (line in Coconut source)
            actions = await forAll(Gen.parallel(  #810 (line in Coconut source)
                Range.linear(0, 3), Range.linear(1, 3), 0, [count_command(tick),]))  #811 (line in Coconut source)
            await evalIO(writeIORef(ref, 0))  #813 (line in Coconut source)
            return executeParallel(0, actions)  #814 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #806 (line in Coconut source)


        return prop  #816 (line in Coconut source)

# two threads that are both ticking always read the same number
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counts, None, lambda: {"IO": lambda: IO, "int": lambda: int, "Property": lambda: Property})  #805 (line in Coconut source)


    racy = readIORef(ref).__bind__(  #819 (line in Coconut source)
        lambda n: IO(lambda: meet(barrier)).__bind__(lambda _: writeIORef(ref, n + 1)).__fmap__(  #820 (line in Coconut source)
            const(n + 1)))  #821 (line in Coconut source)
    safe = atomicModifyIORef(ref, lambda n: (n + 1, n + 1))  #824 (line in Coconut source)
    assert report_of(counts(safe)).reportStatus == OK()  #825 (line in Coconut source)
    found = failure_of(counts(racy))  #826 (line in Coconut source)
    assert found.failureMessage == "no valid interleaving", _coconut_assert_msg('found.failureMessage == "no valid interleaving"', 'found.failureMessage', found.failureMessage)  #827 (line in Coconut source)
    assert found.failureAnnotations[0].text().count("count") == 2  #828 (line in Coconut source)


# Tasty:



def tasty(capsys, tree: T.Any, *args: str) -> str:  #834 (line in Coconut source)
    raised(_coconut_implicit_lambda(lambda _=None: unIO(withArgs(list(args), Tasty.defaultMain(tree)))))  #835 (line in Coconut source)
    return capsys.readouterr().out  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tasty)  #834 (line in Coconut source)


def test_tasty(capsys):  #839 (line in Coconut source)
    group = Group("some", [("good", property(success)), ("bad", report_example)])  #840 (line in Coconut source)
    out = tasty(capsys, HH.fromGroup(group), "--hedgehog-tests=30")  #841 (line in Coconut source)
    assert re.match(  #842 (line in Coconut source)
        r"some\n  good: OK.*\n    passed 30 tests\.\n  bad:  FAIL.*\n      ✗ bad failed at ",  #843 (line in Coconut source)
        out)  #844 (line in Coconut source)
    replay = re.search(r'--hedgehog-replay "(.*)"', out)  #846 (line in Coconut source)
    assert replay is not None, _coconut_assert_msg('replay is not None', 'replay', replay)  #847 (line in Coconut source)
    again = tasty(  #848 (line in Coconut source)
        capsys, HH.testProperty("bad", report_example), "--hedgehog-replay=" + replay[1])  #849 (line in Coconut source)
    assert replay[0] in again, _coconut_assert_msg('replay[0] in again', 'replay[0]', replay[0], 'again', again)  #851 (line in Coconut source)
    assert "--hedgehog-replay" not in tasty(  #852 (line in Coconut source)
        capsys, HH.testProperty("bad", report_example), "--hedgehog-show-replay=False")  #853 (line in Coconut source)
