#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x444268a0

# Compiled with Coconut version 3.4.0-post_dev27
# This file was compiled from ../../prelude-source/tests/test_hedgehog.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Hedgehog, many of them the package's own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev27', '39', True)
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
from prelude.Control.Monad import replicateM  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #11 (line in Coconut source)
from prelude.Data.Foldable import traverse_  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #13 (line in Coconut source)
from prelude.Hedgehog import eval  #14 (line in Coconut source)
from prelude.Hedgehog import property  #14 (line in Coconut source)
from prelude.Hedgehog import Command  #14 (line in Coconut source)
from prelude.Hedgehog import Ensure  #14 (line in Coconut source)
from prelude.Hedgehog import Gen  #14 (line in Coconut source)
from prelude.Hedgehog import Group  #14 (line in Coconut source)
from prelude.Hedgehog import PropertyT  #14 (line in Coconut source)
from prelude.Hedgehog import Property  #14 (line in Coconut source)
from prelude.Hedgehog import Range  #14 (line in Coconut source)
from prelude.Hedgehog import Require  #14 (line in Coconut source)
from prelude.Hedgehog import Seed  #14 (line in Coconut source)
from prelude.Hedgehog import SkipNothing  #14 (line in Coconut source)
from prelude.Hedgehog import SkipToShrink  #14 (line in Coconut source)
from prelude.Hedgehog import SkipToTest  #14 (line in Coconut source)
from prelude.Hedgehog import Update  #14 (line in Coconut source)
from prelude.Hedgehog import Var  #14 (line in Coconut source)
from prelude.Hedgehog import annotate  #14 (line in Coconut source)
from prelude.Hedgehog import annotateShow  #14 (line in Coconut source)
from prelude.Hedgehog import assert_  #14 (line in Coconut source)
from prelude.Hedgehog import check  #14 (line in Coconut source)
from prelude.Hedgehog import checkParallel  #14 (line in Coconut source)
from prelude.Hedgehog import checkSequential  #14 (line in Coconut source)
from prelude.Hedgehog import classify  #14 (line in Coconut source)
from prelude.Hedgehog import collect  #14 (line in Coconut source)
from prelude.Hedgehog import concrete  #14 (line in Coconut source)
from prelude.Hedgehog import cover  #14 (line in Coconut source)
from prelude.Hedgehog import diff  #14 (line in Coconut source)
from prelude.Hedgehog import discard  #14 (line in Coconut source)
from prelude.Hedgehog import discover  #14 (line in Coconut source)
from prelude.Hedgehog import discoverPrefix  #14 (line in Coconut source)
from prelude.Hedgehog import evalEither  #14 (line in Coconut source)
from prelude.Hedgehog import evalIO  #14 (line in Coconut source)
from prelude.Hedgehog import evalMaybe  #14 (line in Coconut source)
from prelude.Hedgehog import evalNF  #14 (line in Coconut source)
from prelude.Hedgehog import executeParallel  #14 (line in Coconut source)
from prelude.Hedgehog import executeSequential  #14 (line in Coconut source)
from prelude.Hedgehog import failure  #14 (line in Coconut source)
from prelude.Hedgehog import footnote  #14 (line in Coconut source)
from prelude.Hedgehog import forAll  #14 (line in Coconut source)
from prelude.Hedgehog import forAllWith  #14 (line in Coconut source)
from prelude.Hedgehog import label  #14 (line in Coconut source)
from prelude.Hedgehog import recheckAt  #14 (line in Coconut source)
from prelude.Hedgehog import success  #14 (line in Coconut source)
from prelude.Hedgehog import tripping  #14 (line in Coconut source)
from prelude.Hedgehog import verifiedTermination  #14 (line in Coconut source)
from prelude.Hedgehog import withConfidence  #14 (line in Coconut source)
from prelude.Hedgehog import withDiscards  #14 (line in Coconut source)
from prelude.Hedgehog import withRetries  #14 (line in Coconut source)
from prelude.Hedgehog import withShrinks  #14 (line in Coconut source)
from prelude.Hedgehog import withSkip  #14 (line in Coconut source)
from prelude.Hedgehog import withTests  #14 (line in Coconut source)
from prelude.Hedgehog import _coconut_op_U3d_U3d_U3d  #33 (line in Coconut source)
from prelude.Hedgehog import _coconut_op_U2f_U3d_U3d  #33 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as SeedM  #34 (line in Coconut source)
from prelude.Hedgehog.Internal import Shrink  #34 (line in Coconut source)
from prelude.Hedgehog.Internal import Tree  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import fromTree  #35 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import toTree  #35 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Skip  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipCompress  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipDecompress  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Failed  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import FailureReport  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import GaveUp  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import OK  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Report  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Result  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import checkReport  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import diffOf  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import renderLineDiff  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import renderValueDiff  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import toLineDiff  #39 (line in Coconut source)
from prelude.Hedgehog.Main import defaultMain  #40 (line in Coconut source)
from prelude.Test import Tasty  #41 (line in Coconut source)
from prelude.System.Environment import withArgs  #42 (line in Coconut source)
import prelude.Test.Tasty.Hedgehog as HH  #43 (line in Coconut source)
from prelude.tests.helpers import raised  #44 (line in Coconut source)


SEED = Seed(1234567, 12297829382473034411)  #47 (line in Coconut source)


# (the status is Any, to look at a failure without matching on it)
@_coconut_tco  #51 (line in Coconut source)
def report_of(prop: Property, seed: Seed=SEED) -> Report[T.Any]:  #51 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(checkReport(prop.propertyConfig, 0, seed, prop.propertyTest, const(None)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report_of)  #51 (line in Coconut source)


def failure_of(prop: Property) -> FailureReport:  #55 (line in Coconut source)
    report = report_of(prop)  #56 (line in Coconut source)
    _coconut_match_to_0 = T.cast(Result, report.reportStatus)  #57 (line in Coconut source)
    _coconut_match_check_0 = False  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #57 (line in Coconut source)
        found = _coconut_sentinel  #57 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Failed):  #57 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Failed, 'Failed', 1)  # type: _coconut.matched_fields  #57 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #57 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #57 (line in Coconut source)
            _coconut_match_check_0 = True  #57 (line in Coconut source)
    if _coconut_match_check_0:  #57 (line in Coconut source)
        found = _coconut_match_set_name_found  #57 (line in Coconut source)
    if _coconut_match_check_0:  #57 (line in Coconut source)
        return found  #58 (line in Coconut source)
    raise AssertionError(f"didn't fail: {report}")  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure_of)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def shown(tree: T.Any) -> str:  #62 (line in Coconut source)
    return _coconut_tail_call_of(Tree.render)(Tree.mapNode(show, tree))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #62 (line in Coconut source)


def values(node: Tree.Node[T.Any]) -> T.List[T.Any]:  #65 (line in Coconut source)
    """The values of a tree, from the root down."""  #66 (line in Coconut source)
    return [node.value,] + [x for child in Tree.forced(node) for x in values(child)]  #67 (line in Coconut source)


# Its own tests, as Hedgehog properties:


#: https://stackoverflow.com/questions/54412108
if not TYPE_CHECKING: _coconut_lazy_annotate_def(values)  #65 (line in Coconut source)


@property  #74 (line in Coconut source)
async def prop_filter_repetition() -> PropertyT[IO, Unit]:  #75 (line in Coconut source)
    tree = await forAllWith(shown, toTree(Gen.filter((_coconut_complex_partial(_coconut_in, {1: "x"}, 2, ())), Gen.element("yx"))))  #76 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)(Tree.depth(tree), 1)  #77 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_filter_repetition)  #74 (line in Coconut source)


@property  #80 (line in Coconut source)
async def prop_filter_even() -> PropertyT[IO, Unit]:  #81 (line in Coconut source)
    tree = await forAllWith(shown, toTree(Gen.filter((lambda n: n % 2 == 0), Gen.int(Range.constant(0, 8)))))  #82 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)({n for n in range(0, tree.value + 1) if n % 2 == 0}, {*values(tree)})  #83 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_filter_even)  #80 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def mk_tree(n: int) -> Tree.Node[int]:  #86 (line in Coconut source)
    return _coconut_tail_call_of(Tree.expand)(_coconut_partial(Shrink.towards, 0), Tree.Node(n))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mk_tree)  #86 (line in Coconut source)


@_coconut_partial(withTests, 1)  #89 (line in Coconut source)
@property  #90 (line in Coconut source)
async def prop_mapMaybe() -> PropertyT[IO, Unit]:  #91 (line in Coconut source)
    original = mk_tree(5)  #92 (line in Coconut source)
    mapped = Tree.mapMaybe((lambda n: Just(str(n)) if n % 2 else nothing), original)  #93 (line in Coconut source)
    if mapped is None:  #94 (line in Coconut source)
        return failure()  #95 (line in Coconut source)
    await annotate(shown(original))  #96 (line in Coconut source)
    await annotate(shown(mapped))  #97 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)(["5", "3", "1", "1", "3", "1"], values(mapped))  #98 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_mapMaybe)  #89 (line in Coconut source)


@_coconut_partial(withTests, 30)  #101 (line in Coconut source)
@property  #102 (line in Coconut source)
async def prop_gen_applicative() -> PropertyT[IO, Unit]:  #103 (line in Coconut source)
    n = await forAll(Gen.int(Range.constant(1, 5)))  #104 (line in Coconut source)
    m = await forAll(Gen.int(Range.constant(1, 5)))  #105 (line in Coconut source)
    pairs = Gen.renderTree(0, Seed(0, 0), liftA2(lambda a, b: (a, b), fromTree(mk_tree(n)), fromTree(mk_tree(m))))  #106 (line in Coconut source)
    zipped = shown(Tree.zipNodes(tuple, [mk_tree(n), mk_tree(m)]))  #107 (line in Coconut source)
    bound = Gen.renderTree(0, Seed(0, 0), fromTree(mk_tree(n)).__bind__(  #108 (line in Coconut source)
        lambda a: fromTree(mk_tree(m)).__fmap__(lambda b: (a, b))))  #109 (line in Coconut source)
    await annotate(zipped)  #111 (line in Coconut source)
    await ((_coconut_op_U3d_U3d_U3d)(pairs, zipped))  #112 (line in Coconut source)
    return (_coconut_op_U2f_U3d_U3d)(pairs, bound)  #113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_gen_applicative)  #101 (line in Coconut source)


@verifiedTermination  #116 (line in Coconut source)
@_coconut_partial(withConfidence, 10**9)  #117 (line in Coconut source)
@property  #118 (line in Coconut source)
async def prop_with_confidence() -> PropertyT[IO, Unit]:  #119 (line in Coconut source)
    number = await forAll(Gen.int(Range.linear(1, 10)))  #120 (line in Coconut source)
    return cover(20, "number == 1", number == 1)  #121 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_with_confidence)  #116 (line in Coconut source)


@_coconut_partial(withConfidence, 10**9)  #124 (line in Coconut source)
@_coconut_partial(withTests, 1000)  #125 (line in Coconut source)
@property  #126 (line in Coconut source)
async def prop_with_confidence_and_min_tests() -> PropertyT[IO, Unit]:  #127 (line in Coconut source)
    number = await forAll(Gen.int(Range.linear(1, 10)))  #128 (line in Coconut source)
    return cover(10, "number == 2", number == 2)  #129 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_with_confidence_and_min_tests)  #124 (line in Coconut source)


gen_path: T.Any = Gen.list(Range.linear(0, 100), Gen.int(Range.linear(0, 100))).__fmap__(tuple)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
gen_count = Gen.int(Range.linear(0, 100))  #133 (line in Coconut source)


@property  #136 (line in Coconut source)
async def prop_compressSkip() -> PropertyT[IO, Unit]:  #137 (line in Coconut source)
    skip: T.Any = await forAll(Gen.choice([  #138 (line in Coconut source)
        Gen.constant(SkipNothing()),  #139 (line in Coconut source)
        liftA2(SkipToTest, gen_count, gen_count),  #140 (line in Coconut source)
        gen_count.__bind__(lambda n: liftA2(_coconut_partial(SkipToShrink, n), gen_count, gen_path))]))  #141 (line in Coconut source)
    return tripping(skip, skipCompress, skipDecompress)  #143 (line in Coconut source)


#: x :<- y, from the tests of Hedgehog.Applicative

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_compressSkip)  #136 (line in Coconut source)


class Assigned(_coconut.typing.NamedTuple("Assigned", [("var", 'int'), ("command", 'str')])):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('var', 'command')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        var: int  #147 (line in Coconut source)
        command: str  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var, command,) = _coconut.data_field_getters(2)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var', 'command'))  #147 (line in Coconut source)


@property  #150 (line in Coconut source)
async def prop_state_outside() -> PropertyT[IO, Unit]:  #151 (line in Coconut source)
    commands: T.Any = Gen.int(Range.constant(0, 3)).__bind__(lambda n: evalStateT(replicateM(n, liftA2(  #152 (line in Coconut source)
        Assigned,  #153 (line in Coconut source)
        (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), get),  #154 (line in Coconut source)
        StateT.__lift__(Gen.element(["Add", "Remove"]))))  #155 (line in Coconut source)
        , 0))  #156 (line in Coconut source)
    tree = await forAllWith(shown, toTree(commands))  #157 (line in Coconut source)
    return traverse_(  #158 (line in Coconut source)
        (lambda xs: (_coconut_op_U3d_U3d_U3d)([x.var for x in xs], sorted({x.var for x in xs}))),  #159 (line in Coconut source)
        values(Tree.prune(3, tree)))  #160 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_state_outside)  #150 (line in Coconut source)


@pytest.mark.parametrize("name, prop", discover().groupProperties)  #164 (line in Coconut source)
def test_property(name: str, prop: Property):  #165 (line in Coconut source)
    assert report_of(prop).reportStatus == OK()  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_property)  #164 (line in Coconut source)


def test_groups(capsys):  #169 (line in Coconut source)
    group = Group("some", [  #170 (line in Coconut source)
        (name, prop) for name, prop in [("good", property(success)), ("bad", property(failure()))]])  #171 (line in Coconut source)
    assert not unIO(checkSequential(group))  #173 (line in Coconut source)
    out = capsys.readouterr().out  #174 (line in Coconut source)
    assert out.startswith("━━━ some ━━━\n  ✓ good passed 100 tests.\n  ✗ bad failed")  #175 (line in Coconut source)
    assert out.endswith("  ✗ 1 failed, 1 succeeded.\n")  #176 (line in Coconut source)
    assert unIO(checkParallel(group._replace(groupProperties=group.groupProperties[:1])))  #177 (line in Coconut source)
    assert capsys.readouterr().out.endswith("  ✓ 1 succeeded.\n")  #178 (line in Coconut source)
    assert unIO(checkSequential(Group("none", [])))  #179 (line in Coconut source)
    assert [name for name, _ in discoverPrefix("prop_filter").groupProperties] == [  #180 (line in Coconut source)
        "prop_filter_repetition", "prop_filter_even"]  #181 (line in Coconut source)
    defaultMain([IO.__pure__(True),])  #183 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: defaultMain([IO.__pure__(True), IO.__pure__(False)]))), SystemExit)  #184 (line in Coconut source)


# Seeds and skips:



def test_seeds_avoid_pathological_gammas():  #190 (line in Coconut source)
    cases = [  #191 (line in Coconut source)
        (0x61c8864680b583eb, 15210016002011668638, 12297829382473034411),  #192 (line in Coconut source)
        (0xf8364607e9c949bd, 11409286845259996466, 12297829382473034411),  #193 (line in Coconut source)
        (0x88e48f4fcc823718, 1931727433621677744, 12297829382473034411),  #194 (line in Coconut source)
        (0x7f83ab8da2e71dd1, 307741759840609752, 12297829382473034411),  #195 (line in Coconut source)
        (0x7957d809e827ff4c, 8606169619657412120, 12297829382473034413),  #196 (line in Coconut source)
        (0xf8d059aee4c53639, 13651108307767328632, 12297829382473034413),  #197 (line in Coconut source)
        (0x9cd9f015db4e58b7, 125750466559701114, 12297829382473034413),  #198 (line in Coconut source)
        (0xf4077b0dbebc73c0, 6781260234005250507, 12297829382473034413),  #199 (line in Coconut source)
        (0x305cb877109d0686, 15306535823716590088, 12297829382473034405),  #200 (line in Coconut source)
        (0x359e58eeafebd527, 7344074043290227165, 12297829382473034405),  #201 (line in Coconut source)
        (0xbeb721c511b0da6d, 9920554987610416076, 12297829382473034405),  #202 (line in Coconut source)
        (0x86466fd0fcc363a6, 3341781972484278810, 12297829382473034405),  #203 (line in Coconut source)
        (0xefee3e7b93db3075, 12360157267739240775, 12297829382473034421),  #204 (line in Coconut source)
        (0x79629ee76aa83059, 600595566262245170, 12297829382473034421),  #205 (line in Coconut source)
        (0x05d507d05e785673, 1471112649570176389, 12297829382473034421),  #206 (line in Coconut source)
        (0x76442b62dddf926c, 8100917074368564322, 12297829382473034421)]  #207 (line in Coconut source)
    assert [SeedM.from_(n) for n, _, _ in cases] == [Seed(value, gamma) for _, value, gamma in cases]  #209 (line in Coconut source)



def test_compress_examples():  #212 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[Skip, str, T.List[str]])] = [  #213 (line in Coconut source)
        (SkipNothing(), "", []),  #214 (line in Coconut source)
        (SkipToTest(3, 0), "3", ["03", "003", "3/0", "03/00"]),  #215 (line in Coconut source)
        (SkipToTest(197, 1), "197/1", ["0197/1", "00197/01"]),  #216 (line in Coconut source)
        (SkipToShrink(5, 0, (2, 3, 0)), "5:cDa", ["5:CdA", "05:c1b0D1A1"]),  #217 (line in Coconut source)
        (SkipToShrink(21, 3, (5, 3, 27, 27, 26)), "21/3:fDbb2BA", ["21/3:fDbbBBba",]),  #218 (line in Coconut source)
        (SkipToShrink(3, 0, ()), "3:", [])]  #219 (line in Coconut source)
    assert [skipCompress(skip) for skip, _, _ in cases] == [text for _, text, _ in cases]  #221 (line in Coconut source)
    assert [  #222 (line in Coconut source)
        [skipDecompress(other) for other in [text, *others]] for _, text, others in cases  #223 (line in Coconut source)
        ] == [[Just(skip),] * (len(others) + 1) for skip, _, others in cases]  #224 (line in Coconut source)
    assert skipDecompress("x") == nothing == skipDecompress("3:!")  #225 (line in Coconut source)



if TYPE_CHECKING:  #228 (line in Coconut source)
    Tried: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[int, int, bool, bool])'  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    Tried = _coconut_type_alias('Tried', '(_coconut.typing.Tuple[int, int, bool, bool])', _coconut.globals())  #228 (line in Coconut source)



def skip_test(log: IORef[T.List[Tried]]) -> Property:  #231 (line in Coconut source)
    """
    Discards at size 1, and fails at size 2. Its shrinks alternate between
    passing and failing.
    """  #235 (line in Coconut source)

    @_coconut_partial(withTests, 5)  #237 (line in Coconut source)
    @property  #238 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #239 (line in Coconut source)
        size = await forAll(Gen.sized(Gen.constant))  #240 (line in Coconut source)
        should_pass, shrinks = await forAll(liftA2(  #241 (line in Coconut source)
            lambda a, b: (a, b),  #242 (line in Coconut source)
            Gen.shrink((lambda b: [] if b else [True,]), Gen.constant(size != 2)),  #243 (line in Coconut source)
            Gen.shrink((lambda n: range(n - 1, -1, -1)), Gen.constant(3))))  #244 (line in Coconut source)
# (which isn't checked for a failure)
        await cover(100, "Not 4", size != 4)  #247 (line in Coconut source)
        await evalIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(size, shrinks, size == 1, should_pass),]}, 2, ()))))  #248 (line in Coconut source)
        if size == 1:  #249 (line in Coconut source)
            return discard  #250 (line in Coconut source)
        return assert_(should_pass)  #251 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #237 (line in Coconut source)


    return prop  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip_test)  #231 (line in Coconut source)


def skip_run(skip: str) -> (_coconut.typing.Tuple[T.Any, T.List[Tried]]):  #256 (line in Coconut source)
    log: IORef[T.List[Tried]] = IORef([])  #257 (line in Coconut source)
    status: T.Any = report_of(withSkip(skip, skip_test(log))).reportStatus  #258 (line in Coconut source)
    return (status, unIO(readIORef(log)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip_run)  #256 (line in Coconut source)


_shrinking = [(2, n, False, passes) for n in [3, 2, 1, 0] for passes in [False, True]]  #262 (line in Coconut source)


def test_skip():  #265 (line in Coconut source)
    runs = [skip_run(skip) for skip in ["", "3", "3:", "3:b2", "4", "3:bA"]]  #266 (line in Coconut source)
    assert [status.failure.failureShrinkPath for status, _ in runs[:4]] == [(1, 1, 1), (1, 1, 1), (), (1, 1)]  #267 (line in Coconut source)
    assert [status for status, _ in runs[4:]] == [OK(), OK()]  #268 (line in Coconut source)
    assert [log for _, log in runs] == [  #269 (line in Coconut source)
        [(0, 3, False, True), (1, 3, True, True)] + _shrinking,  #270 (line in Coconut source)
        _shrinking,  #271 (line in Coconut source)
        [(2, 3, False, False),],  #272 (line in Coconut source)
        [(2, 3, False, False), (2, 2, False, False), (2, 1, False, False)],  #273 (line in Coconut source)
        [(3, 3, False, True), (4, 3, False, True)],  #274 (line in Coconut source)
        [(2, 3, False, False), (2, 2, False, False), (2, 2, False, True)]]  #275 (line in Coconut source)



def test_skip_to_reported():  #279 (line in Coconut source)
    log: IORef[T.List[Tried]] = IORef([])  #280 (line in Coconut source)
    report1 = report_of(skip_test(log))  #281 (line in Coconut source)
    failure1 = failure_of(skip_test(log))  #282 (line in Coconut source)
    skip = SkipToShrink(report1.reportTests, report1.reportDiscards, failure1.failureShrinkPath)  #283 (line in Coconut source)
    report2 = report_of(withSkip(skip, skip_test(log)))  #284 (line in Coconut source)
    assert (report1.reportTests, report1.reportDiscards) == (2, 1) == (report2.reportTests, report2.reportDiscards)  #285 (line in Coconut source)
    assert report2.reportStatus.failure.failureShrinkPath == failure1.failureShrinkPath, _coconut_assert_msg('report2.reportStatus.failure.failureShrinkPath == failure1.failureShrinkPath', 'report2.reportStatus.failure.failureShrinkPath', report2.reportStatus.failure.failureShrinkPath, 'failure1.failureShrinkPath', failure1.failureShrinkPath)  #286 (line in Coconut source)
    assert report2.reportStatus.failure.failureLocation == failure1.failureLocation, _coconut_assert_msg('report2.reportStatus.failure.failureLocation == failure1.failureLocation', 'report2.reportStatus.failure.failureLocation', report2.reportStatus.failure.failureLocation, 'failure1.failureLocation', failure1.failureLocation)  #287 (line in Coconut source)


# Generators:



def test_shrink():  #293 (line in Coconut source)
    assert list(Shrink.towards(0, 100)) == [0, 50, 75, 88, 94, 97, 99]  #294 (line in Coconut source)
    assert list(Shrink.towards(500, 1000)) == [500, 750, 875, 938, 969, 985, 993, 997, 999]  #295 (line in Coconut source)
    assert list(Shrink.towards(-50, -26)) == [-50, -38, -32, -29, -27]  #296 (line in Coconut source)
    assert list(Shrink.halves(15)) == [15, 7, 3, 1]  #297 (line in Coconut source)
    assert list(Shrink.list_("abc")) == [[], ["b", "c"], ["a", "c"], ["a", "b"]]  #298 (line in Coconut source)



def test_render_tree():  #301 (line in Coconut source)
    assert Gen.renderTree(0, SEED, fromTree(mk_tree(3))) == """
 3
 ├╼ 0
 └╼ 2
    ├╼ 0
    └╼ 1
       └╼ 0
"""[1:]  #309 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #312 (line in Coconut source)

def sampled(g: Gen.Gen[_coconut_typevar_A_0], n: int=200) -> T.List[_coconut_typevar_A_0]:  #312 (line in Coconut source)
    return [  #313 (line in Coconut source)
        found.x.value for i in range(n)  #314 (line in Coconut source)
        for found in [Gen.evalGen(i % 100, SeedM.from_(i), g),] if  #315 (line in Coconut source)
        (isinstance)(found, Just)]  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampled)  #312 (line in Coconut source)


def test_generators():  #320 (line in Coconut source)
    assert {*sampled(Gen.enumBounded(Ordering))} == {LT(), EQ(), GT()}  #321 (line in Coconut source)
    assert all((c in "0123456789abcdefABCDEF" for c in sampled(Gen.hexit)))  #322 (line in Coconut source)
    assert all((-5 <= x < 5 for x in sampled(Gen.double(Range.constant(-5.0, 5.0)))))  #323 (line in Coconut source)
    assert all((3 <= len(xs) <= 6 for xs in sampled(Gen.list(Range.constant(3, 6), Gen.bool))))  #324 (line in Coconut source)
    assert all((len(xs) == 5 for xs in sampled(Gen.set(Range.singleton(5), Gen.int(Range.constant(0, 9))))))  #325 (line in Coconut source)
    assert all((sorted(xs) == list("abcd") for xs in sampled(Gen.shuffle("abcd"))))  #326 (line in Coconut source)
    assert all((xs == sorted(xs) for xs in sampled(Gen.subsequence(range(10)))))  #327 (line in Coconut source)
    assert len(sampled(Gen.filter((_coconut_complex_partial(_coconut.operator.eq, {1: 7}, 2, ())), Gen.int(Range.constant(0, 9))))) == 200  #328 (line in Coconut source)
    assert sampled(Gen.discard) == []  #329 (line in Coconut source)
    assert {*sampled(Gen.maybe(Gen.constant(1)))} == {nothing, Just(1)}  #330 (line in Coconut source)
    assert {*map(type, sampled(Gen.either(Gen.bool, Gen.alpha)))} == {Left, Right}  #331 (line in Coconut source)



def test_ranges():  #334 (line in Coconut source)
    assert Range.bounds(99, Range.linear(0, 10)) == (0, 10)  #335 (line in Coconut source)
    assert Range.bounds(50, Range.linearFrom(0, -10, 10)) == (-5, 5)  #336 (line in Coconut source)
    assert Range.bounds(0, Range.exponential(1, 512)) == (1, 1)  #337 (line in Coconut source)
    assert Range.bounds(99, Range.exponential(1, 512)) == (1, 512)  #338 (line in Coconut source)
    assert Range.origin(Range.constantFrom(2000, 1970, 2100)) == 2000  #339 (line in Coconut source)



class _coconut_union_Expr(_coconut.union_base):  #342 (line in Coconut source)
    __slots__ = ()  #342 (line in Coconut source)
    if TYPE_CHECKING:  #342 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Num], _coconut.typing.Type[Add], _coconut.typing.Type[Neg]], ...]]'  #342 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #342 (line in Coconut source)
    else:  #342 (line in Coconut source)
        _coconut_union_variants = ('Num', 'Add', 'Neg')  #342 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #342 (line in Coconut source)
class Num(_coconut_union_Expr, _coconut.typing.NamedTuple("Num", [("n", 'int')]), _coconut.union_variant):  #343 (line in Coconut source)
    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ('n',)  #343 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        n: int  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #343 (line in Coconut source)
class Add(_coconut_union_Expr, _coconut.typing.NamedTuple("Add", [("a", 'Expr'), ("b", 'Expr')]), _coconut.union_variant):  #344 (line in Coconut source)
    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ('a', 'b')  #344 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        a: Expr  #344 (line in Coconut source)
        b: Expr  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #344 (line in Coconut source)
class Neg(_coconut_union_Expr, _coconut.typing.NamedTuple("Neg", [("e", 'Expr')]), _coconut.union_variant):  #345 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ('e',)  #345 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        e: Expr  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (e,) = _coconut.data_field_getters(1)  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('e',))  #345 (line in Coconut source)


if TYPE_CHECKING:  #342 (line in Coconut source)
    Expr = Num | Add | Neg  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Num, Add, Neg)  #342 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #342 (line in Coconut source)
    Expr = _coconut_union_Expr  #342 (line in Coconut source)

if TYPE_CHECKING:  #348 (line in Coconut source)
    def size_of(e: Expr) -> int:  #348 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #348 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(e: Expr) -> None:  #348 (line in Coconut source)
        if _coconut.isinstance(e, Num) or _coconut.isinstance(e, Add) or _coconut.isinstance(e, Neg):  #348 (line in Coconut source)
            pass  #348 (line in Coconut source)
        else:  #348 (line in Coconut source)
            _coconut.match_must_be_total(e)  #348 (line in Coconut source)

else:  #348 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'int'})  #348 (line in Coconut source)
    def size_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #348 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #348 (line in Coconut source)

        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #348 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
        if not _coconut_match_check_1:  #350 (line in Coconut source)
            if _coconut_match_args_len == 1:  #350 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Num):  #350 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Num and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Num, 'Num', 1)  #350 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_1 = True  #350 (line in Coconut source)
            if _coconut_match_check_1:  #350 (line in Coconut source)

                return 1  #350 (line in Coconut source)

        if not _coconut_match_check_1:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #351 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #351 (line in Coconut source)
                a = _coconut_sentinel  #351 (line in Coconut source)
                b = _coconut_sentinel  #351 (line in Coconut source)
            if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Add):  #351 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Add and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Add, 'Add', 2)  #351 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #351 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4[0]  #351 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_1 = True  #351 (line in Coconut source)
            if _coconut_match_check_1:  #351 (line in Coconut source)
                a = _coconut_match_set_name_a  #351 (line in Coconut source)
                b = _coconut_match_set_name_b  #351 (line in Coconut source)

                return 1 + size_of(a) + size_of(b)  #351 (line in Coconut source)

        if not _coconut_match_check_1:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #352 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #352 (line in Coconut source)
                e = _coconut_sentinel  #352 (line in Coconut source)
            if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #352 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Neg):  #352 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Neg and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Neg, 'Neg', 1)  #352 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #352 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_6[0]  #352 (line in Coconut source)
                        if not _coconut_match_kwargs:  #352 (line in Coconut source)
                            _coconut_match_check_1 = True  #352 (line in Coconut source)
            if _coconut_match_check_1:  #352 (line in Coconut source)
                e = _coconut_match_set_name_e  #352 (line in Coconut source)

                return 1 + size_of(e)  #352 (line in Coconut source)



        if _coconut_match_check_1 is False:  #348 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def size_of:', _coconut_match_args)  #348 (line in Coconut source)




gen_expr: Gen.Gen[Expr] = Gen.recursive(  #355 (line in Coconut source)
    Gen.choice,  #356 (line in Coconut source)
    [Gen.int(Range.linear(0, 100)).__fmap__(Num),], _coconut_implicit_lambda(lambda _=None:  #357 (line in Coconut source)
    [Gen.subterm2(gen_expr, gen_expr, Add), Gen.subterm(gen_expr, Neg)]))  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #355 (line in Coconut source)


def test_recursive_shrinks_to_subterms():  #362 (line in Coconut source)
    if TYPE_CHECKING:  #363 (line in Coconut source)
        @_coconut_tco  #363 (line in Coconut source)
        def has_big_neg(e: Expr) -> bool:  #363 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #363 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(e: Expr) -> None:  #363 (line in Coconut source)
            if _coconut.isinstance(e, Neg) or _coconut.isinstance(e, Num) or _coconut.isinstance(e, Add):  #363 (line in Coconut source)
                pass  #363 (line in Coconut source)
            else:  #363 (line in Coconut source)
                _coconut.match_must_be_total(e)  #363 (line in Coconut source)

    else:  #363 (line in Coconut source)
        @_coconut_tco  #363 (line in Coconut source)
        @_coconut_match_params('1 e', {"e": 'Expr', "return": 'bool'}, closure={"Expr": lambda: Expr, "bool": lambda: bool})  #364 (line in Coconut source)
        def has_big_neg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)

            def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #363 (line in Coconut source)
                return (_coconut_match_args, _coconut_match_kwargs,)  #363 (line in Coconut source)
            while True:  #363 (line in Coconut source)
                _coconut_match_check_2 = False  # type: _coconut.bool  #363 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

                if TYPE_CHECKING:  #363 (line in Coconut source)
                    _coconut_match_args_orig = _coconut_match_args  #363 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
                if not _coconut_match_check_2:  #365 (line in Coconut source)
                    if TYPE_CHECKING:  #365 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #365 (line in Coconut source)
                        n = _coconut_sentinel  #365 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #365 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Neg):  #365 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Neg and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Neg and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Neg, 'Neg', 1)  #365 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #365 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_8[0]  #365 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_9, Num):  #365 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Num and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Num and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Num, 'Num', 1)  #365 (line in Coconut source)
                                    if _coconut_match_temp_10 is not None:  #365 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_10[0]  #365 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                                            _coconut_match_check_2 = True  #365 (line in Coconut source)
                    if _coconut_match_check_2:  #365 (line in Coconut source)
                        n = _coconut_match_set_name_n  #365 (line in Coconut source)

                        return n >= 10  #365 (line in Coconut source)

                if not _coconut_match_check_2:  #366 (line in Coconut source)
                    if TYPE_CHECKING:  #366 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_sentinel  #366 (line in Coconut source)
                        e = _coconut_sentinel  #366 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #366 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Neg):  #366 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Neg and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Neg and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Neg, 'Neg', 1)  #366 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #366 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_12[0]  #366 (line in Coconut source)
                                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                                    _coconut_match_check_2 = True  #366 (line in Coconut source)
                    if _coconut_match_check_2:  #366 (line in Coconut source)
                        e = _coconut_match_set_name_e  #366 (line in Coconut source)

                        try:  #366 (line in Coconut source)
                            _coconut_tre_check_0 = has_big_neg is _coconut_recursive_func_0  #366 (line in Coconut source)
                        except _coconut.NameError:  #366 (line in Coconut source)
                            _coconut_tre_check_0 = False  #366 (line in Coconut source)
                        if _coconut_tre_check_0:  #366 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(e)  #366 (line in Coconut source)
                            continue  #366 (line in Coconut source)
                        else:  #366 (line in Coconut source)
                            return _coconut_tail_call_of(has_big_neg)(e)  #366 (line in Coconut source)


                if not _coconut_match_check_2:  #367 (line in Coconut source)
                    if TYPE_CHECKING:  #367 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #367 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #367 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, Num):  #367 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Num and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Num and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Num, 'Num', 1)  #367 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #367 (line in Coconut source)
                                if not _coconut_match_kwargs:  #367 (line in Coconut source)
                                    _coconut_match_check_2 = True  #367 (line in Coconut source)
                    if _coconut_match_check_2:  #367 (line in Coconut source)

                        return False  #367 (line in Coconut source)

                if not _coconut_match_check_2:  #368 (line in Coconut source)
                    if TYPE_CHECKING:  #368 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #368 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #368 (line in Coconut source)
                        a = _coconut_sentinel  #368 (line in Coconut source)
                        b = _coconut_sentinel  #368 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[0]  #368 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Add):  #368 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Add and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Add and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, Add, 'Add', 2)  #368 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #368 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_16[0]  #368 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_16[1]  #368 (line in Coconut source)
                                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                                    _coconut_match_check_2 = True  #368 (line in Coconut source)
                    if _coconut_match_check_2:  #368 (line in Coconut source)
                        a = _coconut_match_set_name_a  #368 (line in Coconut source)
                        b = _coconut_match_set_name_b  #368 (line in Coconut source)

                        if TYPE_CHECKING:  #368 (line in Coconut source)
                            return has_big_neg(a) or has_big_neg(b)  #368 (line in Coconut source)
                        else:  #368 (line in Coconut source)
                            _coconut_tail_operand_0 = has_big_neg(a)  #368 (line in Coconut source)
                            if _coconut_tail_operand_0:  #368 (line in Coconut source)
                                return _coconut_tail_operand_0  #368 (line in Coconut source)
                            try:  #368 (line in Coconut source)
                                _coconut_tre_check_0 = has_big_neg is _coconut_recursive_func_0  #368 (line in Coconut source)
                            except _coconut.NameError:  #368 (line in Coconut source)
                                _coconut_tre_check_0 = False  #368 (line in Coconut source)
                            if _coconut_tre_check_0:  #368 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(b)  #368 (line in Coconut source)
                                continue  #368 (line in Coconut source)
                            else:  #368 (line in Coconut source)
                                return _coconut_tail_call_of(has_big_neg)(b)  #368 (line in Coconut source)



                if _coconut_match_check_2 is False:  #363 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def has_big_neg:', _coconut_match_args)  #363 (line in Coconut source)
                return None  #363 (line in Coconut source)

        _coconut_recursive_func_0 = has_big_neg  #363 (line in Coconut source)



    @_coconut_partial(withTests, 1000)  #370 (line in Coconut source)
    @property  #371 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #372 (line in Coconut source)
        e = await forAll(gen_expr)  #373 (line in Coconut source)
        return assert_(not has_big_neg(e))  #374 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #370 (line in Coconut source)


    assert [note.text() for note in failure_of(prop).failureAnnotations] == ["Neg (Num 10)",]  #376 (line in Coconut source)



def test_transformed_generators():  #379 (line in Coconut source)
# (a generator with IO in it)
    log: IORef[int] = IORef(0)  #381 (line in Coconut source)

    @property  #383 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #384 (line in Coconut source)
        n: int = await forAll(Gen.int(Range.linear(0, 10)).__bind__(  #385 (line in Coconut source)
            lambda n: Gen.GenT.__liftIO__(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))).__fmap__(const(n))))  #386 (line in Coconut source)
        return assert_(n <= 10)  #388 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #383 (line in Coconut source)


    assert report_of(prop).reportStatus == OK()  #390 (line in Coconut source)
    assert unIO(readIORef(log)) == 100  #391 (line in Coconut source)


# Properties:



def minimal(*gens, holds) -> T.List[str]:  #397 (line in Coconut source)
    """What the values that make a property fail shrink to."""  #398 (line in Coconut source)

    @property  #400 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #401 (line in Coconut source)
        found = await traverse_list(forAll, gens)  #402 (line in Coconut source)
        return assert_(holds(*found))  #403 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #400 (line in Coconut source)


    return [note.text() for note in failure_of(prop).failureAnnotations]  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimal)  #397 (line in Coconut source)


def traverse_list(func, gens) -> PropertyT[IO, T.Any]:  #408 (line in Coconut source)
    return reduce(  #409 (line in Coconut source)
        lambda acc, g: acc.__bind__(lambda xs: func(g).__fmap__(lambda x: xs + [x,])), gens, PropertyT.__pure__([]))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_list)  #408 (line in Coconut source)


def test_shrinks_to_minimal():  #414 (line in Coconut source)
    ints = Gen.list(Range.linear(0, 100), Gen.int(Range.linear(0, 1000)))  #415 (line in Coconut source)
    assert minimal(ints, holds=(lambda xs: sum(xs) < 50)) == ["[ 50 ]",]  #416 (line in Coconut source)
    assert minimal(ints, holds=(lambda xs: len(xs) < 3)) == ["[ 0 , 0 , 0 ]",]  #417 (line in Coconut source)
# (as in Haskell, the search for the smallest number goes on from where it was, so it might not be 1)
    assert re.fullmatch(r"\[ \d+ , 0 \]", minimal(ints, holds=(lambda xs: sorted(xs) == xs))[0])  #419 (line in Coconut source)
    assert minimal(  #420 (line in Coconut source)
        Gen.int(Range.linear(0, 100)), Gen.int(Range.linear(0, 100)), holds=(lambda a, b: a <= b)  #421 (line in Coconut source)
        ) == ["1", "0"]  #422 (line in Coconut source)



def test_failures():  #425 (line in Coconut source)
    def error_of(thunk: _coconut.typing.Callable[[], T.Any]) -> str:  #426 (line in Coconut source)
        return failure_of(property(thunk)).failureMessage  #426 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_of, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str})  #426 (line in Coconut source)


    assert error_of(_coconut_implicit_lambda(lambda _=None: evalEither(Left("oh no")))) == '"oh no"'  #427 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalMaybe(nothing))) == "the value was Nothing"  #428 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: eval(_coconut_implicit_lambda(lambda _=None: 1 // 0)))).startswith("━━━ Exception (ZeroDivisionError) ━━━\n")  #429 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalIO(IO(_coconut_implicit_lambda(lambda _=None: 1 // 0))))).startswith("━━━ Exception (ZeroDivisionError) ━━━\n")  #430 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalNF(_coconut_implicit_lambda(lambda _=None: [x // 0 for x in (1, 2)])))).startswith(  #431 (line in Coconut source)
        "━━━ Value could not be evaluated to normal form ━━━\n━━━ Exception (ZeroDivisionError) ━━━\n")  #432 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: 1 // 0)).startswith("━━━ Exception (ZeroDivisionError) ━━━\n")  #434 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: PropertyT.__fail__("just because"))) == "just because"  #435 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: Gen.bool)).startswith("━━━ Exception (TypeError) ━━━\n")  #436 (line in Coconut source)
    assert [report_of(property(m)).reportStatus for m in [  #437 (line in Coconut source)
        evalEither(Right(1)), evalMaybe(Just(1)), evalNF(_coconut_implicit_lambda(lambda _=None: [1,])), evalIO(pure(1)), diff(1, (_coconut.operator.lt), 2), (_coconut_op_U2f_U3d_U3d)(1, 2),  #438 (line in Coconut source)
        tripping(3, show, (lambda s: Just(int(s))))  #439 (line in Coconut source)
        ]] == [OK(),] * 7  #440 (line in Coconut source)



def test_tripping_failure():  #443 (line in Coconut source)
    found = failure_of(property(tripping(123, (lambda n: str(n)[:2]), (lambda s: Just(int(s))))))  #444 (line in Coconut source)
    assert found.failureMessage == '━━━ Intermediate ━━━\n"12"', _coconut_assert_msg('found.failureMessage == \'\u2501\u2501\u2501 Intermediate \u2501\u2501\u2501\\n"12"\'', 'found.failureMessage', found.failureMessage)  #445 (line in Coconut source)
    assert found.failureDiff is not None, _coconut_assert_msg('found.failureDiff is not None', 'found.failureDiff', found.failureDiff)  #446 (line in Coconut source)



def test_giving_up():  #449 (line in Coconut source)
    report = report_of(withDiscards(20, property(discard)))  #450 (line in Coconut source)
    assert (report.reportStatus, report.reportTests, report.reportDiscards) == (GaveUp(), 0, 20)  #451 (line in Coconut source)



def test_limits():  #454 (line in Coconut source)
    big = Gen.int(Range.constant(500, 1000))  #455 (line in Coconut source)

    @property  #457 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #458 (line in Coconut source)
        n = await forAll(big)  #459 (line in Coconut source)
        return assert_(n < 500)  #460 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #457 (line in Coconut source)


    assert failure_of(withShrinks(0, prop)).failureShrinks == 0  #462 (line in Coconut source)
    assert failure_of(prop).failureShrinks == 1  #463 (line in Coconut source)
    assert report_of(withTests(7, property(success))).reportTests == 7  #464 (line in Coconut source)



def test_coverage():  #467 (line in Coconut source)
    @property  #468 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #469 (line in Coconut source)
        n = await forAll(Gen.int(Range.constant(0, 9)))  #470 (line in Coconut source)
        await classify("even", n % 2 == 0)  #471 (line in Coconut source)
        await label("any")  #472 (line in Coconut source)
        await collect(n < 5)  #473 (line in Coconut source)
        return cover(95, "small", n < 9)  #474 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #468 (line in Coconut source)


    report = report_of(withTests(500, prop))  #476 (line in Coconut source)
    counts = {name: l.labelAnnotation for name, l in report.reportCoverage.items()}  #477 (line in Coconut source)
    assert counts["any"] == 500 == counts["True"] + counts["False"]  #478 (line in Coconut source)
    assert 200 < counts["even"] < 300  #479 (line in Coconut source)
    assert report.reportStatus.failure.failureMessage == "Labels not sufficiently covered after 500 tests", _coconut_assert_msg('report.reportStatus.failure.failureMessage == "Labels not sufficiently covered after 500 tests"', 'report.reportStatus.failure.failureMessage', report.reportStatus.failure.failureMessage)  #480 (line in Coconut source)
    confident = report_of(verifiedTermination(withConfidence(1000, prop)))  #481 (line in Coconut source)
    assert confident.reportStatus.failure.failureMessage.startswith("Test coverage cannot be reached after ")  #482 (line in Coconut source)



def test_retries():  #485 (line in Coconut source)
# a test that only fails the second time that it sees each value
    seen: IORef[T.Dict[int, int]] = IORef({})  #487 (line in Coconut source)

    @property  #489 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #490 (line in Coconut source)
        n = await forAll(Gen.int(Range.constant(0, 100)))  #491 (line in Coconut source)
        times = await evalIO(readIORef(seen))  #492 (line in Coconut source)
        await evalIO(writeIORef(seen, {**times, n: times.get(n, 0) + 1}))  #493 (line in Coconut source)
        return assert_(times.get(n, 0) != 1)  #494 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #489 (line in Coconut source)


    assert failure_of(withRetries(3, prop)).failureShrinks > 0  #496 (line in Coconut source)


# Reports:



@property  #502 (line in Coconut source)
async def report_example() -> PropertyT[IO, Unit]:  #503 (line in Coconut source)
    n = await forAll(  #504 (line in Coconut source)
        Gen.int(Range.linear(0, 1000)))  #505 (line in Coconut source)
    await annotateShow(n + 1)  #507 (line in Coconut source)
    await footnote("a footnote")  #508 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)([n, 2], [min(n, 7), 2])  #509 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(report_example)  #502 (line in Coconut source)


def test_report(capsys):  #512 (line in Coconut source)
    unIO(recheckAt(SEED, "", report_example))  #513 (line in Coconut source)
    lines = capsys.readouterr().out.split("\n")  #514 (line in Coconut source)
    text = "\n".join((line.rstrip() for line in lines))  #515 (line in Coconut source)
    assert re.match(  #516 (line in Coconut source)
        r"  ✗ <interactive> failed at .*test_hedgehog\.\w+:\d+:5\n    after \d+ tests? and \d+ shrinks?", text)  #517 (line in Coconut source)
    unnumbered = [re.sub(r"^ +\d* ┃ ?", "", line) for line in lines]  #519 (line in Coconut source)
    source = unnumbered[unnumbered.index("@property"):]  #520 (line in Coconut source)
    assert "async def report_example() -> PropertyT[IO, Unit]:" in source[1] or "report_example" in source[1]  #521 (line in Coconut source)
    assert "    │ 8" in source and "    │ 9" in source  #522 (line in Coconut source)
    i = source.index("    │ ━━━ Failed (- lhs) (+ rhs) ━━━")  #523 (line in Coconut source)
    assert set(source[i - 1].strip()) == {"^"}  #524 (line in Coconut source)
    assert source[i + 1:i + 3] == ["    │ - [ 8 , 2 ]", "    │ + [ 7 , 2 ]"]  #525 (line in Coconut source)
    assert "\n    a footnote\n" in text, _coconut_assert_msg('"\\n    a footnote\\n" in text', 'text', text)  #526 (line in Coconut source)
    again = re.search(r'recheckAt\((Seed\(\d+, \d+\)), "(.*)", <property>\)', text)  #527 (line in Coconut source)
    assert again is not None, _coconut_assert_msg('again is not None', 'again', again)  #528 (line in Coconut source)
    assert Seed(*map(int, re.findall(r"\d+", again[1]))) == SEED  #529 (line in Coconut source)
    unIO(recheckAt(SEED, again[2], report_example))  #530 (line in Coconut source)
    assert again[0] in capsys.readouterr().out  #531 (line in Coconut source)



class Settings(_coconut.typing.NamedTuple("Settings", [("name", 'str'), ("sizes", 'T.List[int]'), ("notes", 'T.Dict[str, str]')])):  #534 (line in Coconut source)
    __slots__ = ()  #534 (line in Coconut source)
    _coconut_is_data = True  #534 (line in Coconut source)
    __match_args__ = ('name', 'sizes', 'notes')  #534 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #534 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #534 (line in Coconut source)
    def __eq__(self, other):  #534 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #534 (line in Coconut source)
    def __hash__(self):  #534 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #534 (line in Coconut source)
    if not TYPE_CHECKING:  #534 (line in Coconut source)
        name: str  #534 (line in Coconut source)
        sizes: T.List[int]  #534 (line in Coconut source)
        notes: T.Dict[str, str]  #534 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #534 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #534 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #534 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #534 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #534 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, sizes, notes,) = _coconut.data_field_getters(3)  #534 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #534 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'sizes', 'notes'))  #534 (line in Coconut source)


def test_line_diffs():  #537 (line in Coconut source)
    old = Settings("some name", list(range(1000, 1030)), {"a": "b"})  #538 (line in Coconut source)
    new = old._replace(sizes=[n if n != 1001 else 7 for n in old.sizes], notes={})  #539 (line in Coconut source)
    found = diffOf(old, new)  #540 (line in Coconut source)
    assert (isinstance)(found, Just)  #541 (line in Coconut source)
    lines = renderValueDiff(found.x).split("\n")  #542 (line in Coconut source)
    assert lines[:7] == [  #543 (line in Coconut source)
        "  Settings",  #544 (line in Coconut source)
        '    "some name" [',  #545 (line in Coconut source)
        "      1000",  #546 (line in Coconut source)
        "-   , 1001",  #547 (line in Coconut source)
        "+   , 7",  #548 (line in Coconut source)
        "    , 1002",  #549 (line in Coconut source)
        "    , 1003"]  #550 (line in Coconut source)
    assert lines[-4:] == ["    ]", '-   fromList [ ( "a" , "b" ) ]', "+   fromList []", ""]  #552 (line in Coconut source)
    assert [renderLineDiff(line) for line in toLineDiff(found.x)] == lines[:-1]  #553 (line in Coconut source)



def test_report_of_exception(capsys):  #556 (line in Coconut source)
    @property  #557 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #558 (line in Coconut source)
        n = await forAll(Gen.int(Range.linear(0, 1000)))  #559 (line in Coconut source)
        [1, 2, 3][n]  #560 (line in Coconut source)
        return success  #561 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #557 (line in Coconut source)


    assert not unIO(check(prop))  #563 (line in Coconut source)
    out = capsys.readouterr().out  #564 (line in Coconut source)
    assert "│ 3\n" in out, _coconut_assert_msg('"\u2502 3\\n" in out', 'out', out)  #565 (line in Coconut source)
    assert re.search(r"\^+\n.*│ ━━━ Exception \(IndexError\) ━━━\n.*│ list index out of range\n", out)  #566 (line in Coconut source)



def test_report_coverage(capsys):  #569 (line in Coconut source)
    @property  #570 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #571 (line in Coconut source)
        await cover(50, "always", True)  #572 (line in Coconut source)
        return cover(50, "never", False)  #573 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #570 (line in Coconut source)


    assert not unIO(check(prop))  #575 (line in Coconut source)
    out = capsys.readouterr().out  #576 (line in Coconut source)
    assert "    always 100% ████████████████████ ✓ 50%\n  ⚠ never    0% ···················· ✗ 50%\n" in out, _coconut_assert_msg('"    always 100% \u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588 \u2713 50%\\n  \u26a0 never    0% \xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7 \u2717 50%\\n" in out', 'out', out)  #577 (line in Coconut source)
    assert "Failed (0% coverage)" in out, _coconut_assert_msg('"Failed (0% coverage)" in out', 'out', out)  #578 (line in Coconut source)


# State machines:



class Put(_coconut.typing.NamedTuple("Put", [("key", 'Var[str]'), ("value", 'int')])):  #584 (line in Coconut source)
    __slots__ = ()  #584 (line in Coconut source)
    _coconut_is_data = True  #584 (line in Coconut source)
    __match_args__ = ('key', 'value')  #584 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #584 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #584 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #584 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #584 (line in Coconut source)
    def __eq__(self, other):  #584 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #584 (line in Coconut source)
    def __hash__(self):  #584 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #584 (line in Coconut source)
    if not TYPE_CHECKING:  #584 (line in Coconut source)
        key: Var[str]  #584 (line in Coconut source)
        value: int  #584 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #584 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #584 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #584 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #584 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #584 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #584 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #584 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #584 (line in Coconut source)
class Fetch(_coconut.typing.NamedTuple("Fetch", [("key", 'Var[str]')])):  #585 (line in Coconut source)
    __slots__ = ()  #585 (line in Coconut source)
    _coconut_is_data = True  #585 (line in Coconut source)
    __match_args__ = ('key',)  #585 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #585 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #585 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #585 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #585 (line in Coconut source)
    def __eq__(self, other):  #585 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #585 (line in Coconut source)
    def __hash__(self):  #585 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #585 (line in Coconut source)
    if not TYPE_CHECKING:  #585 (line in Coconut source)
        key: Var[str]  #585 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #585 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #585 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #585 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #585 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #585 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #585 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #585 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #585 (line in Coconut source)
class New(_coconut.typing.NamedTuple("New", [("name", 'str')])):  #586 (line in Coconut source)
    __slots__ = ()  #586 (line in Coconut source)
    _coconut_is_data = True  #586 (line in Coconut source)
    __match_args__ = ('name',)  #586 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #586 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #586 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #586 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #586 (line in Coconut source)
    def __eq__(self, other):  #586 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #586 (line in Coconut source)
    def __hash__(self):  #586 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #586 (line in Coconut source)
    if not TYPE_CHECKING:  #586 (line in Coconut source)
        name: str  #586 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #586 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #586 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #586 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #586 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #586 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #586 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #586 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #586 (line in Coconut source)


def store_commands(ref: IORef[T.Dict[str, int]], has_bug: bool) -> T.List[Command]:  #589 (line in Coconut source)
    """
    A store of ints: New gives a key, which Put and Fetch use. (The model's
    state has the keys, as Vars, with their values.)
    """  #593 (line in Coconut source)
    new = Command(  #594 (line in Coconut source)
        lambda state: Just(Gen.string(Range.linear(1, 5), Gen.lower).__fmap__(New)),  #595 (line in Coconut source)
        lambda input_: modifyIORef(ref, lambda d: {**d, input_.name: 0}).__fmap__(const(input_.name)), [  #596 (line in Coconut source)
            Require(lambda state, input_: all((name != input_.name for name, _, _ in state))),  #598 (line in Coconut source)
            Update(lambda state, input_, output: state + [(input_.name, output, 0),])])  #599 (line in Coconut source)
    put = Command(  #602 (line in Coconut source)
        lambda state: Just(liftA2(  #603 (line in Coconut source)
            Put, Gen.element([var for _, var, _ in state]), Gen.int(Range.linear(0, 200))  #604 (line in Coconut source)
        )) if state else nothing,  #605 (line in Coconut source)
        lambda input_: modifyIORef(  #606 (line in Coconut source)
            ref, lambda d: {**d, concrete(input_.key): min(input_.value, 100) if has_bug else input_.value}), [  #607 (line in Coconut source)
            Require(lambda state, input_: any((var == input_.key for _, var, _ in state))),  #610 (line in Coconut source)
            Update(lambda state, input_, output: [  #611 (line in Coconut source)
                (name, var, input_.value if var == input_.key else value) for name, var, value in state])])  #612 (line in Coconut source)
    fetch = Command(  #616 (line in Coconut source)
        lambda state: Just(Gen.element([var for _, var, _ in state]).__fmap__(Fetch)) if state else nothing,  #617 (line in Coconut source)
        lambda input_: readIORef(ref).__fmap__(lambda d: d[concrete(input_.key)]), [  #618 (line in Coconut source)
            Require(lambda state, input_: any((var == input_.key for _, var, _ in state))),  #620 (line in Coconut source)
            Ensure(lambda before, after, input_, output: ((_coconut_op_U3d_U3d_U3d)(  #621 (line in Coconut source)
                output, next((value for _, var, value in after if var == input_.key)))))])  #622 (line in Coconut source)
    return [new, put, fetch]  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store_commands)  #589 (line in Coconut source)


def store_test(has_bug: bool) -> Property:  #629 (line in Coconut source)
    ref: IORef[T.Dict[str, int]] = IORef({})  #630 (line in Coconut source)
    commands = store_commands(ref, has_bug)  #631 (line in Coconut source)

    @property  #633 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #634 (line in Coconut source)
        actions = await forAll(Gen.sequential(Range.linear(1, 50), [], commands))  #635 (line in Coconut source)
        await evalIO(writeIORef(ref, {}))  #636 (line in Coconut source)
        return executeSequential([], actions)  #637 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #633 (line in Coconut source)


    return prop  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store_test)  #629 (line in Coconut source)


def test_sequential():  #642 (line in Coconut source)
    assert report_of(store_test(False)).reportStatus == OK()  #643 (line in Coconut source)
    assert ((re.sub)(r"Var \d+ =", "Var =", failure_of(store_test(True)).failureAnnotations[0].text())).split("\n") == ['Var = New "a"', "Var = Put (Var 0) 101", "Var = Fetch (Var 0)"]  #644 (line in Coconut source)



def meet(barrier: threading.Barrier) -> None:  #648 (line in Coconut source)
    """Wait for another thread to get here too, if there is one."""  #649 (line in Coconut source)
    try:  #650 (line in Coconut source)
        barrier.wait(0.25)  #651 (line in Coconut source)
    except threading.BrokenBarrierError:  #652 (line in Coconut source)
        barrier.reset()  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meet)  #648 (line in Coconut source)


def test_parallel():  #656 (line in Coconut source)
    ref: IORef[int] = IORef(0)  #657 (line in Coconut source)
    barrier = threading.Barrier(2)  #658 (line in Coconut source)

    @_coconut_tco  #660 (line in Coconut source)
    def count_command(tick: IO[int]) -> Command:  #660 (line in Coconut source)
        return _coconut_tail_call_of(Command)(  #660 (line in Coconut source)
            const(Just(Gen.constant("count"))),  #661 (line in Coconut source)
            const(tick),  #662 (line in Coconut source)
            [Update(lambda state, _, output: state + 1), Ensure(lambda before, after, input_, output: (_coconut_op_U3d_U3d_U3d)(output, after))])  #663 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_command, None, lambda: {"IO": lambda: IO, "int": lambda: int, "Command": lambda: Command})  #660 (line in Coconut source)


    def counts(tick: IO[int]) -> Property:  #666 (line in Coconut source)
        @_coconut_partial(withTests, 20)  #667 (line in Coconut source)
        @_coconut_partial(withRetries, 5)  #668 (line in Coconut source)
        @property  #669 (line in Coconut source)
        async def prop() -> PropertyT[IO, Unit]:  #670 (line in Coconut source)
            actions = await forAll(Gen.parallel(  #671 (line in Coconut source)
                Range.linear(0, 3), Range.linear(1, 3), 0, [count_command(tick),]))  #672 (line in Coconut source)
            await evalIO(writeIORef(ref, 0))  #674 (line in Coconut source)
            return executeParallel(0, actions)  #675 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop, None, lambda: {"PropertyT": lambda: PropertyT, "IO": lambda: IO, "Unit": lambda: Unit})  #667 (line in Coconut source)


        return prop  #677 (line in Coconut source)

# two threads that are both ticking always read the same number
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counts, None, lambda: {"IO": lambda: IO, "int": lambda: int, "Property": lambda: Property})  #666 (line in Coconut source)


    racy = readIORef(ref).__bind__(  #680 (line in Coconut source)
        lambda n: IO(lambda: meet(barrier)).__bind__(lambda _: writeIORef(ref, n + 1)).__fmap__(const(n + 1)))  #681 (line in Coconut source)
    safe = atomicModifyIORef(ref, lambda n: (n + 1, n + 1))  #683 (line in Coconut source)
    assert report_of(counts(safe)).reportStatus == OK()  #684 (line in Coconut source)
    found = failure_of(counts(racy))  #685 (line in Coconut source)
    assert found.failureMessage == "no valid interleaving", _coconut_assert_msg('found.failureMessage == "no valid interleaving"', 'found.failureMessage', found.failureMessage)  #686 (line in Coconut source)
    assert found.failureAnnotations[0].text().count("count") == 2  #687 (line in Coconut source)


# Tasty:



def tasty(capsys, tree: T.Any, *args: str) -> str:  #693 (line in Coconut source)
    raised(_coconut_implicit_lambda(lambda _=None: unIO(withArgs(list(args), Tasty.defaultMain(tree)))))  #694 (line in Coconut source)
    return capsys.readouterr().out  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tasty)  #693 (line in Coconut source)


def test_tasty(capsys):  #698 (line in Coconut source)
    group = Group("some", [("good", property(success)), ("bad", report_example)])  #699 (line in Coconut source)
    out = tasty(capsys, HH.fromGroup(group), "--hedgehog-tests=30")  #700 (line in Coconut source)
    assert re.match(r"some\n  good: OK.*\n    passed 30 tests\.\n  bad:  FAIL.*\n      ✗ bad failed at ", out)  #701 (line in Coconut source)
    replay = re.search(r'--hedgehog-replay "(.*)"', out)  #702 (line in Coconut source)
    assert replay is not None, _coconut_assert_msg('replay is not None', 'replay', replay)  #703 (line in Coconut source)
    again = tasty(capsys, HH.testProperty("bad", report_example), "--hedgehog-replay=" + replay[1])  #704 (line in Coconut source)
    assert replay[0] in again, _coconut_assert_msg('replay[0] in again', 'replay[0]', replay[0], 'again', again)  #705 (line in Coconut source)
    assert "--hedgehog-replay" not in tasty(  #706 (line in Coconut source)
        capsys, HH.testProperty("bad", report_example), "--hedgehog-show-replay=False")  #707 (line in Coconut source)
