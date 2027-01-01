#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7933304b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_hedgehog.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Hedgehog, many of them the package's own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import io  #3 (line in Coconut source)
import re  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import threading  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import EQ  #11 (line in Coconut source)
from prelude import GT  #11 (line in Coconut source)
from prelude import IO  #11 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import LT  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Ordering  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import Unit  #11 (line in Coconut source)
from prelude import liftA2  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import pure  #11 (line in Coconut source)
from prelude import seqM  #11 (line in Coconut source)
from prelude import show  #11 (line in Coconut source)
from prelude import unIO  #11 (line in Coconut source)
from prelude.Control.Monad import replicateM  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #29 (line in Coconut source)
from prelude.Data.Foldable import traverse_  #30 (line in Coconut source)
from prelude.Data.IORef import IORef  #31 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #31 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #31 (line in Coconut source)
from prelude.Data.IORef import readIORef  #31 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #31 (line in Coconut source)
from prelude.Hedgehog import eval  #38 (line in Coconut source)
from prelude.Hedgehog import property  #38 (line in Coconut source)
from prelude.Hedgehog import Command  #38 (line in Coconut source)
from prelude.Hedgehog import Ensure  #38 (line in Coconut source)
from prelude.Hedgehog import Gen  #38 (line in Coconut source)
from prelude.Hedgehog import Group  #38 (line in Coconut source)
from prelude.Hedgehog import PropertyT  #38 (line in Coconut source)
from prelude.Hedgehog import Property  #38 (line in Coconut source)
from prelude.Hedgehog import Range  #38 (line in Coconut source)
from prelude.Hedgehog import Require  #38 (line in Coconut source)
from prelude.Hedgehog import Seed  #38 (line in Coconut source)
from prelude.Hedgehog import SkipNothing  #38 (line in Coconut source)
from prelude.Hedgehog import SkipToShrink  #38 (line in Coconut source)
from prelude.Hedgehog import SkipToTest  #38 (line in Coconut source)
from prelude.Hedgehog import Update  #38 (line in Coconut source)
from prelude.Hedgehog import Var  #38 (line in Coconut source)
from prelude.Hedgehog import annotate  #38 (line in Coconut source)
from prelude.Hedgehog import annotateShow  #38 (line in Coconut source)
from prelude.Hedgehog import assert_  #38 (line in Coconut source)
from prelude.Hedgehog import check  #38 (line in Coconut source)
from prelude.Hedgehog import checkParallel  #38 (line in Coconut source)
from prelude.Hedgehog import checkSequential  #38 (line in Coconut source)
from prelude.Hedgehog import classify  #38 (line in Coconut source)
from prelude.Hedgehog import collect  #38 (line in Coconut source)
from prelude.Hedgehog import concrete  #38 (line in Coconut source)
from prelude.Hedgehog import cover  #38 (line in Coconut source)
from prelude.Hedgehog import diff  #38 (line in Coconut source)
from prelude.Hedgehog import discard  #38 (line in Coconut source)
from prelude.Hedgehog import discover  #38 (line in Coconut source)
from prelude.Hedgehog import discoverPrefix  #38 (line in Coconut source)
from prelude.Hedgehog import evalEither  #38 (line in Coconut source)
from prelude.Hedgehog import evalIO  #38 (line in Coconut source)
from prelude.Hedgehog import evalMaybe  #38 (line in Coconut source)
from prelude.Hedgehog import evalNF  #38 (line in Coconut source)
from prelude.Hedgehog import executeParallel  #38 (line in Coconut source)
from prelude.Hedgehog import executeSequential  #38 (line in Coconut source)
from prelude.Hedgehog import failure  #38 (line in Coconut source)
from prelude.Hedgehog import footnote  #38 (line in Coconut source)
from prelude.Hedgehog import forAll  #38 (line in Coconut source)
from prelude.Hedgehog import forAllWith  #38 (line in Coconut source)
from prelude.Hedgehog import label  #38 (line in Coconut source)
from prelude.Hedgehog import recheckAt  #38 (line in Coconut source)
from prelude.Hedgehog import success  #38 (line in Coconut source)
from prelude.Hedgehog import tripping  #38 (line in Coconut source)
from prelude.Hedgehog import verifiedTermination  #38 (line in Coconut source)
from prelude.Hedgehog import withConfidence  #38 (line in Coconut source)
from prelude.Hedgehog import withDiscards  #38 (line in Coconut source)
from prelude.Hedgehog import withRetries  #38 (line in Coconut source)
from prelude.Hedgehog import withShrinks  #38 (line in Coconut source)
from prelude.Hedgehog import withSkip  #38 (line in Coconut source)
from prelude.Hedgehog import withTests  #38 (line in Coconut source)
from prelude.Hedgehog import _coconut_op_U3d_U3d_U3d  #86 (line in Coconut source)
from prelude.Hedgehog import _coconut_op_U2f_U3d_U3d  #86 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as SeedM  #87 (line in Coconut source)
from prelude.Hedgehog.Internal import Shrink  #87 (line in Coconut source)
from prelude.Hedgehog.Internal import Tree  #87 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import fromTree  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import toTree  #88 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Skip  #89 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipCompress  #89 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipDecompress  #89 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Failed  #90 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import FailureReport  #90 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import GaveUp  #90 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import OK  #90 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Report  #90 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Result  #90 (line in Coconut source)
from prelude.Hedgehog.Internal.Runner import checkReport  #98 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import diffOf  #99 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import renderLineDiff  #99 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import renderValueDiff  #99 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import toLineDiff  #99 (line in Coconut source)
from prelude.Hedgehog.Main import defaultMain  #105 (line in Coconut source)
import prelude.Test.Tasty as Tasty  #106 (line in Coconut source)
from prelude.System.Environment import withArgs  #107 (line in Coconut source)
import prelude.Test.Tasty.Hedgehog as HH  #108 (line in Coconut source)
from prelude.tests.helpers import raised  #109 (line in Coconut source)


SEED = Seed(1234567, 12297829382473034411)  #112 (line in Coconut source)


# (the status is Any, to look at a failure without matching on it)
@_coconut_tco  #116 (line in Coconut source)
def report_of(prop: Property, seed: Seed=SEED) -> Report[T.Any]:  #116 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(checkReport(prop.propertyConfig, 0, seed, prop.propertyTest, const(None)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report_of)  #116 (line in Coconut source)


def failure_of(prop: Property) -> FailureReport:  #120 (line in Coconut source)
    report = report_of(prop)  #121 (line in Coconut source)
    _coconut_match_to_0 = T.cast(Result, report.reportStatus)  #122 (line in Coconut source)
    _coconut_match_check_0 = False  #122 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #122 (line in Coconut source)
        found = _coconut.unmatched  #122 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Failed if TYPE_CHECKING or _coconut_type(Failed) is _coconut_type else _coconut_checkable(Failed)):  #122 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Failed, 'Failed', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #122 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #122 (line in Coconut source)
            _coconut_match_check_0 = True  #122 (line in Coconut source)
    if _coconut_match_check_0:  #122 (line in Coconut source)
        found = _coconut_match_set_name_found  #122 (line in Coconut source)
    if _coconut_match_check_0:  #122 (line in Coconut source)
        return found  #123 (line in Coconut source)
    raise AssertionError(f"didn't fail: {report}")  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure_of)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def shown(tree: T.Any) -> str:  #127 (line in Coconut source)
    return _coconut_tail_call_of(Tree.render)(Tree.mapNode(show, tree))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #127 (line in Coconut source)


def values(node: Tree.Node[T.Any]) -> T.List[T.Any]:  #130 (line in Coconut source)
    """The values of a tree, from the root down."""  #131 (line in Coconut source)
    return [node.value,] + [x for child in Tree.forced(node) for x in values(child)]  #132 (line in Coconut source)


# Its own tests, as Hedgehog properties:


#: https://stackoverflow.com/questions/54412108
if not TYPE_CHECKING: _coconut_lazy_annotate_def(values)  #130 (line in Coconut source)


@property  #139 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
async def prop_filter_repetition() -> PropertyT[IO, Unit]:  #140 (line in Coconut source)
    tree = await forAllWith(shown, toTree(Gen.filter((_coconut_complex_partial(_coconut_in, {1: "x"}, 2, ())), Gen.element("yx"))))  #141 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)(Tree.depth(tree), 1)  #142 (line in Coconut source)



@property  #145 (line in Coconut source)
@_coconut_lazy_annotated  #146 (line in Coconut source)
async def prop_filter_even() -> PropertyT[IO, Unit]:  #146 (line in Coconut source)
    tree = await forAllWith(  #147 (line in Coconut source)
        shown, toTree(Gen.filter((lambda n: n % 2 == 0), Gen.int(Range.constant(0, 8)))))  #148 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)({n for n in range(0, tree.value + 1) if n % 2 == 0}, {*values(tree)})  #150 (line in Coconut source)



@_coconut_tco  #153 (line in Coconut source)
def mk_tree(n: int) -> Tree.Node[int]:  #153 (line in Coconut source)
    return _coconut_tail_call_of(Tree.expand)(_coconut_partial(Shrink.towards, 0), Tree.Node(n))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mk_tree)  #153 (line in Coconut source)


@_coconut_partial(withTests, 1)  #156 (line in Coconut source)
@property  #157 (line in Coconut source)
@_coconut_lazy_annotated  #158 (line in Coconut source)
async def prop_mapMaybe() -> PropertyT[IO, Unit]:  #158 (line in Coconut source)
    original = mk_tree(5)  #159 (line in Coconut source)
    mapped = Tree.mapMaybe((lambda n: Just(str(n)) if n % 2 else nothing), original)  #160 (line in Coconut source)
    if mapped is None:  #161 (line in Coconut source)
        return failure()  #162 (line in Coconut source)
    await annotate(shown(original))  #163 (line in Coconut source)
    await annotate(shown(mapped))  #164 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)(["5", "3", "1", "1", "3", "1"], values(mapped))  #165 (line in Coconut source)



@_coconut_partial(withTests, 30)  #168 (line in Coconut source)
@property  #169 (line in Coconut source)
@_coconut_lazy_annotated  #170 (line in Coconut source)
async def prop_gen_applicative() -> PropertyT[IO, Unit]:  #170 (line in Coconut source)
    n = await forAll(Gen.int(Range.constant(1, 5)))  #171 (line in Coconut source)
    m = await forAll(Gen.int(Range.constant(1, 5)))  #172 (line in Coconut source)
    pairs = Gen.renderTree(  #173 (line in Coconut source)
        0,  #174 (line in Coconut source)
        Seed(0, 0),  #175 (line in Coconut source)
        liftA2(lambda a, b: (a, b), fromTree(mk_tree(n)), fromTree(mk_tree(m))))  #176 (line in Coconut source)
    zipped = shown(Tree.zipNodes(tuple, [mk_tree(n), mk_tree(m)]))  #178 (line in Coconut source)
    bound = Gen.renderTree(0, Seed(0, 0), fromTree(mk_tree(n)).__bind__(  #179 (line in Coconut source)
        lambda a: fromTree(mk_tree(m)).__fmap__(lambda b: (a, b))))  #180 (line in Coconut source)
    await annotate(zipped)  #182 (line in Coconut source)
    await ((_coconut_op_U3d_U3d_U3d)(pairs, zipped))  #183 (line in Coconut source)
    return (_coconut_op_U2f_U3d_U3d)(pairs, bound)  #184 (line in Coconut source)



@verifiedTermination  #187 (line in Coconut source)
@_coconut_partial(withConfidence, 10**9)  #188 (line in Coconut source)
@property  #189 (line in Coconut source)
@_coconut_lazy_annotated  #190 (line in Coconut source)
async def prop_with_confidence() -> PropertyT[IO, Unit]:  #190 (line in Coconut source)
    number = await forAll(Gen.int(Range.linear(1, 10)))  #191 (line in Coconut source)
    return cover(20, "number == 1", number == 1)  #192 (line in Coconut source)



@_coconut_partial(withConfidence, 10**9)  #195 (line in Coconut source)
@_coconut_partial(withTests, 1000)  #196 (line in Coconut source)
@property  #197 (line in Coconut source)
@_coconut_lazy_annotated  #198 (line in Coconut source)
async def prop_with_confidence_and_min_tests() -> PropertyT[IO, Unit]:  #198 (line in Coconut source)
    number = await forAll(Gen.int(Range.linear(1, 10)))  #199 (line in Coconut source)
    return cover(10, "number == 2", number == 2)  #200 (line in Coconut source)



gen_path: T.Any = Gen.list(Range.linear(0, 100), Gen.int(Range.linear(0, 100))).__fmap__(  #203 (line in Coconut source)
    tuple)  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
gen_count = Gen.int(Range.linear(0, 100))  #206 (line in Coconut source)


@property  #209 (line in Coconut source)
@_coconut_lazy_annotated  #210 (line in Coconut source)
async def prop_compressSkip() -> PropertyT[IO, Unit]:  #210 (line in Coconut source)
    skip: T.Any = await forAll(Gen.choice([  #211 (line in Coconut source)
        Gen.constant(SkipNothing()),  #212 (line in Coconut source)
        liftA2(SkipToTest, gen_count, gen_count),  #213 (line in Coconut source)
        gen_count.__bind__(lambda n: liftA2(_coconut_partial(SkipToShrink, n), gen_count, gen_path))]))  #214 (line in Coconut source)
    return tripping(skip, skipCompress, skipDecompress)  #216 (line in Coconut source)


#: x :<- y, from the tests of Hedgehog.Applicative

class Assigned(_coconut.NamedTuple("Assigned", [("var", 'int'), ("command", 'str')])):  #220 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('var', 'command')  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        var: int  #220 (line in Coconut source)
        command: str  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var, command,) = _coconut.data_field_getters(2)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var', 'command'))  #220 (line in Coconut source)


@property  #223 (line in Coconut source)
@_coconut_lazy_annotated  #224 (line in Coconut source)
async def prop_state_outside() -> PropertyT[IO, Unit]:  #224 (line in Coconut source)
    commands: T.Any = Gen.int(Range.constant(0, 3)).__bind__(lambda n: evalStateT(replicateM(n, liftA2(  #225 (line in Coconut source)
        Assigned,  #226 (line in Coconut source)
        (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), get),  #227 (line in Coconut source)
        StateT.__lift__(Gen.element(["Add", "Remove"]))))  #228 (line in Coconut source)
        , 0))  #229 (line in Coconut source)
    tree = await forAllWith(shown, toTree(commands))  #230 (line in Coconut source)
    return traverse_(  #231 (line in Coconut source)
        (lambda xs: (_coconut_op_U3d_U3d_U3d)([x.var for x in xs], sorted({x.var for x in xs}))),  #232 (line in Coconut source)
        values(Tree.prune(3, tree)))  #233 (line in Coconut source)



@pytest.mark.parametrize("name, prop", discover().groupProperties)  #237 (line in Coconut source)
@_coconut_lazy_annotated  #238 (line in Coconut source)
def test_property(name: str, prop: Property):  #238 (line in Coconut source)
    assert report_of(prop).reportStatus == OK()  #239 (line in Coconut source)



def test_output_without_unicode(monkeypatch):  #242 (line in Coconut source)
    # (as when it's redirected on Windows)
    raw = io.BytesIO()  #244 (line in Coconut source)
    monkeypatch.setattr(sys, "stdout", io.TextIOWrapper(raw, encoding="cp1252"))  #245 (line in Coconut source)
    assert unIO(checkSequential(Group("été", [("good", property(success)),])))  #246 (line in Coconut source)
    sys.stdout.flush()  #247 (line in Coconut source)
    text = raw.getvalue().decode("cp1252")  #248 (line in Coconut source)
    assert text.startswith("??? été ???") and "? 1 succeeded." in text  #249 (line in Coconut source)



def test_groups(capsys):  #252 (line in Coconut source)
    group = Group("some", [  #253 (line in Coconut source)
        (name, prop)  #254 (line in Coconut source)
        for name, prop in [("good", property(success)), ("bad", property(failure()))]])  #255 (line in Coconut source)
    assert not unIO(checkSequential(group))  #257 (line in Coconut source)
    out = capsys.readouterr().out  #258 (line in Coconut source)
    assert out.startswith("━━━ some ━━━\n  ✓ good passed 100 tests.\n  ✗ bad failed")  #259 (line in Coconut source)
    assert out.endswith("  ✗ 1 failed, 1 succeeded.\n")  #260 (line in Coconut source)
    assert unIO(checkParallel(group._replace(groupProperties=group.groupProperties[:1])))  #261 (line in Coconut source)
    assert capsys.readouterr().out.endswith("  ✓ 1 succeeded.\n")  #262 (line in Coconut source)
    assert unIO(checkSequential(Group("none", [])))  #263 (line in Coconut source)
    assert capsys.readouterr().out == "━━━ none ━━━\n  ✓ no properties.\n"  #264 (line in Coconut source)
    assert [name for name, _ in discoverPrefix("prop_filter").groupProperties] == [  #265 (line in Coconut source)
        "prop_filter_repetition", "prop_filter_even"]  #266 (line in Coconut source)
    defaultMain([IO.__pure__(True),])  #268 (line in Coconut source)
    assert ((_coconut.isinstance)(  #269 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: defaultMain([IO.__pure__(True), IO.__pure__(False)]))),  #270 (line in Coconut source)
        SystemExit))  #271 (line in Coconut source)


# Seeds and skips:



def test_seeds_avoid_pathological_gammas():  #278 (line in Coconut source)
    cases = [  #279 (line in Coconut source)
        (0x61c8864680b583eb, 15210016002011668638, 12297829382473034411),  #280 (line in Coconut source)
        (0xf8364607e9c949bd, 11409286845259996466, 12297829382473034411),  #281 (line in Coconut source)
        (0x88e48f4fcc823718, 1931727433621677744, 12297829382473034411),  #282 (line in Coconut source)
        (0x7f83ab8da2e71dd1, 307741759840609752, 12297829382473034411),  #283 (line in Coconut source)
        (0x7957d809e827ff4c, 8606169619657412120, 12297829382473034413),  #284 (line in Coconut source)
        (0xf8d059aee4c53639, 13651108307767328632, 12297829382473034413),  #285 (line in Coconut source)
        (0x9cd9f015db4e58b7, 125750466559701114, 12297829382473034413),  #286 (line in Coconut source)
        (0xf4077b0dbebc73c0, 6781260234005250507, 12297829382473034413),  #287 (line in Coconut source)
        (0x305cb877109d0686, 15306535823716590088, 12297829382473034405),  #288 (line in Coconut source)
        (0x359e58eeafebd527, 7344074043290227165, 12297829382473034405),  #289 (line in Coconut source)
        (0xbeb721c511b0da6d, 9920554987610416076, 12297829382473034405),  #290 (line in Coconut source)
        (0x86466fd0fcc363a6, 3341781972484278810, 12297829382473034405),  #291 (line in Coconut source)
        (0xefee3e7b93db3075, 12360157267739240775, 12297829382473034421),  #292 (line in Coconut source)
        (0x79629ee76aa83059, 600595566262245170, 12297829382473034421),  #293 (line in Coconut source)
        (0x05d507d05e785673, 1471112649570176389, 12297829382473034421),  #294 (line in Coconut source)
        (0x76442b62dddf926c, 8100917074368564322, 12297829382473034421)]  #295 (line in Coconut source)
    assert [SeedM.from_(n) for n, _, _ in cases] == [  #297 (line in Coconut source)
        Seed(value, gamma) for _, value, gamma in cases]  #298 (line in Coconut source)



def test_compress_examples():  #302 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[Skip, str, T.List[str]])] = [  #303 (line in Coconut source)
        (SkipNothing(), "", []),  #304 (line in Coconut source)
        (SkipToTest(3, 0), "3", ["03", "003", "3/0", "03/00"]),  #305 (line in Coconut source)
        (SkipToTest(197, 1), "197/1", ["0197/1", "00197/01"]),  #306 (line in Coconut source)
        (SkipToShrink(5, 0, (2, 3, 0)), "5:cDa", ["5:CdA", "05:c1b0D1A1"]),  #307 (line in Coconut source)
        (SkipToShrink(21, 3, (5, 3, 27, 27, 26)), "21/3:fDbb2BA", ["21/3:fDbbBBba",]),  #308 (line in Coconut source)
        (SkipToShrink(3, 0, ()), "3:", [])]  #309 (line in Coconut source)
    assert [skipCompress(skip) for skip, _, _ in cases] == [text for _, text, _ in cases]  #311 (line in Coconut source)
    assert [  #312 (line in Coconut source)
        [skipDecompress(other) for other in [text, *others]] for _, text, others in cases  #313 (line in Coconut source)
        ] == [[Just(skip),] * (len(others) + 1) for skip, _, others in cases]  #314 (line in Coconut source)
    assert skipDecompress("x") == nothing == skipDecompress("3:!")  #315 (line in Coconut source)



if TYPE_CHECKING:  #318 (line in Coconut source)
    Tried = _coconut.TypeAliasType("Tried", '(_coconut.typing.Tuple[int, int, bool, bool])')  # type: _coconut.typing.TypeAlias  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    Tried = _coconut_type_alias('Tried', '(_coconut.typing.Tuple[int, int, bool, bool])', _coconut.globals())  #318 (line in Coconut source)



def skip_test(log: IORef[T.List[Tried]]) -> Property:  #321 (line in Coconut source)
    """
    Discards at size 1, and fails at size 2. Its shrinks alternate between
    passing and failing.
    """  #325 (line in Coconut source)

    @_coconut_partial(withTests, 5)  #327 (line in Coconut source)
    @property  #328 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #329 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #329 (line in Coconut source)
        size = await forAll(Gen.sized(Gen.constant))  #330 (line in Coconut source)
        should_pass, shrinks = await forAll(liftA2(  #331 (line in Coconut source)
            lambda a, b: (a, b),  #332 (line in Coconut source)
            Gen.shrink((lambda b: [] if b else [True,]), Gen.constant(size != 2)),  #333 (line in Coconut source)
            Gen.shrink((lambda n: range(n - 1, -1, -1)), Gen.constant(3))))  #334 (line in Coconut source)
        # (which isn't checked for a failure)
        await cover(100, "Not 4", size != 4)  #337 (line in Coconut source)
        await evalIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(size, shrinks, size == 1, should_pass),]}, 2, ()))))  #338 (line in Coconut source)
        if size == 1:  #339 (line in Coconut source)
            return discard  #340 (line in Coconut source)
        return assert_(should_pass)  #341 (line in Coconut source)


    return prop  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip_test)  #321 (line in Coconut source)


def skip_run(skip: str) -> (_coconut.typing.Tuple[T.Any, T.List[Tried]]):  #346 (line in Coconut source)
    log: IORef[T.List[Tried]] = IORef([])  #347 (line in Coconut source)
    status: T.Any = report_of(withSkip(skip, skip_test(log))).reportStatus  #348 (line in Coconut source)
    return (status, unIO(readIORef(log)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip_run)  #346 (line in Coconut source)


_shrinking = [(2, n, False, passes) for n in [3, 2, 1, 0] for passes in [False, True]]  #352 (line in Coconut source)


def test_skip():  #355 (line in Coconut source)
    runs = [skip_run(skip) for skip in ["", "3", "3:", "3:b2", "4", "3:bA"]]  #356 (line in Coconut source)
    assert [status.failure.failureShrinkPath for status, _ in runs[:4]] == [  #357 (line in Coconut source)
        (1, 1, 1), (1, 1, 1), (), (1, 1)]  #358 (line in Coconut source)
    assert [status for status, _ in runs[4:]] == [OK(), OK()]  #360 (line in Coconut source)
    assert [log for _, log in runs] == [  #361 (line in Coconut source)
        [(0, 3, False, True), (1, 3, True, True)] + _shrinking,  #362 (line in Coconut source)
        _shrinking,  #363 (line in Coconut source)
        [(2, 3, False, False),],  #364 (line in Coconut source)
        [(2, 3, False, False), (2, 2, False, False), (2, 1, False, False)],  #365 (line in Coconut source)
        [(3, 3, False, True), (4, 3, False, True)],  #366 (line in Coconut source)
        [(2, 3, False, False), (2, 2, False, False), (2, 2, False, True)]]  #367 (line in Coconut source)



def test_skip_to_reported():  #371 (line in Coconut source)
    log: IORef[T.List[Tried]] = IORef([])  #372 (line in Coconut source)
    report1 = report_of(skip_test(log))  #373 (line in Coconut source)
    failure1 = failure_of(skip_test(log))  #374 (line in Coconut source)
    skip = SkipToShrink(  #375 (line in Coconut source)
        report1.reportTests, report1.reportDiscards, failure1.failureShrinkPath)  #376 (line in Coconut source)
    report2 = report_of(withSkip(skip, skip_test(log)))  #378 (line in Coconut source)
    assert (  #379 (line in Coconut source)
        (report1.reportTests, report1.reportDiscards)  #380 (line in Coconut source)
        == (2, 1)  #381 (line in Coconut source)
        == (report2.reportTests, report2.reportDiscards))  #382 (line in Coconut source)
    assert report2.reportStatus.failure.failureShrinkPath == failure1.failureShrinkPath, TYPE_CHECKING or _coconut_assert_msg('report2.reportStatus.failure.failureShrinkPath == failure1.failureShrinkPath', 'report2.reportStatus.failure.failureShrinkPath', report2.reportStatus.failure.failureShrinkPath, 'failure1.failureShrinkPath', failure1.failureShrinkPath)  #384 (line in Coconut source)
    assert report2.reportStatus.failure.failureLocation == failure1.failureLocation, TYPE_CHECKING or _coconut_assert_msg('report2.reportStatus.failure.failureLocation == failure1.failureLocation', 'report2.reportStatus.failure.failureLocation', report2.reportStatus.failure.failureLocation, 'failure1.failureLocation', failure1.failureLocation)  #385 (line in Coconut source)


# Generators:



def test_shrink():  #391 (line in Coconut source)
    assert list(Shrink.towards(0, 100)) == [0, 50, 75, 88, 94, 97, 99]  #392 (line in Coconut source)
    assert list(Shrink.towards(500, 1000)) == [  #393 (line in Coconut source)
        500, 750, 875, 938, 969, 985, 993, 997, 999]  #394 (line in Coconut source)
    assert list(Shrink.towards(-50, -26)) == [-50, -38, -32, -29, -27]  #396 (line in Coconut source)
    assert list(Shrink.halves(15)) == [15, 7, 3, 1]  #397 (line in Coconut source)
    assert list(Shrink.list_("abc")) == [[], ["b", "c"], ["a", "c"], ["a", "b"]]  #398 (line in Coconut source)



def test_render_tree():  #401 (line in Coconut source)
    assert Gen.renderTree(0, SEED, fromTree(mk_tree(3))) == """
 3
 ├╼ 0
 └╼ 2
    ├╼ 0
    └╼ 1
       └╼ 0
"""[1:]  #409 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #412 (line in Coconut source)

def sampled(g: Gen.Gen[_coconut_typevar_A_0], n: int=200) -> T.List[_coconut_typevar_A_0]:  #412 (line in Coconut source)
    return [  #413 (line in Coconut source)
        found.x.value for i in range(n)  #414 (line in Coconut source)
        for found in [Gen.evalGen(i % 100, SeedM.from_(i), g),] if  #415 (line in Coconut source)
        (isinstance)(found, Just)]  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampled)  #412 (line in Coconut source)


def test_generators():  #420 (line in Coconut source)
    assert {*sampled(Gen.enumBounded(Ordering))} == {LT(), EQ(), GT()}  #421 (line in Coconut source)
    assert all((c in "0123456789abcdefABCDEF" for c in sampled(Gen.hexit)))  #422 (line in Coconut source)
    assert all((-5 <= x < 5 for x in sampled(Gen.double(Range.constant(-5.0, 5.0)))))  #423 (line in Coconut source)
    assert all(  #424 (line in Coconut source)
        (3 <= len(xs) <= 6 for xs in sampled(Gen.list(Range.constant(3, 6), Gen.bool))))  #425 (line in Coconut source)
    assert all(  #427 (line in Coconut source)
        (len(xs) == 5  #428 (line in Coconut source)
        for xs in sampled(Gen.set(Range.singleton(5), Gen.int(Range.constant(0, 9))))))  #429 (line in Coconut source)
    assert all((sorted(xs) == list("abcd") for xs in sampled(Gen.shuffle("abcd"))))  #431 (line in Coconut source)
    assert all((xs == sorted(xs) for xs in sampled(Gen.subsequence(range(10)))))  #432 (line in Coconut source)
    assert len(sampled(Gen.filter((_coconut_complex_partial(_coconut.operator.eq, {1: 7}, 2, ())), Gen.int(Range.constant(0, 9))))) == 200  #433 (line in Coconut source)
    assert sampled(Gen.discard) == []  #434 (line in Coconut source)
    assert {*sampled(Gen.maybe(Gen.constant(1)))} == {nothing, Just(1)}  #435 (line in Coconut source)
    assert {*map(type, sampled(Gen.either(Gen.bool, Gen.alpha)))} == {Left, Right}  #436 (line in Coconut source)



def test_ranges():  #439 (line in Coconut source)
    assert Range.bounds(99, Range.linear(0, 10)) == (0, 10)  #440 (line in Coconut source)
    assert Range.bounds(50, Range.linearFrom(0, -10, 10)) == (-5, 5)  #441 (line in Coconut source)
    assert Range.bounds(0, Range.exponential(1, 512)) == (1, 1)  #442 (line in Coconut source)
    assert Range.bounds(99, Range.exponential(1, 512)) == (1, 512)  #443 (line in Coconut source)
    assert Range.origin(Range.constantFrom(2000, 1970, 2100)) == 2000  #444 (line in Coconut source)



class _coconut_union_Expr(_coconut.union_base):  #447 (line in Coconut source)
    __slots__ = ()  #447 (line in Coconut source)
    if TYPE_CHECKING:  #447 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Num], _coconut.typing.Type[Add], _coconut.typing.Type[Neg]], ...]]'  #447 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #447 (line in Coconut source)
    else:  #447 (line in Coconut source)
        _coconut_union_variants = ('Num', 'Add', 'Neg')  #447 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Expr = _coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #447 (line in Coconut source)
class Num(_coconut_union_Expr, _coconut.NamedTuple("Num", [("n", 'int')]), _coconut.union_variant):  #448 (line in Coconut source)
    __slots__ = ()  #448 (line in Coconut source)
    _coconut_is_data = True  #448 (line in Coconut source)
    __match_args__ = ('n',)  #448 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #448 (line in Coconut source)
    def __eq__(self, other):  #448 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #448 (line in Coconut source)
    def __hash__(self):  #448 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #448 (line in Coconut source)
    if not TYPE_CHECKING:  #448 (line in Coconut source)
        n: int  #448 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #448 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #448 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #448 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #448 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #448 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #448 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #448 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #448 (line in Coconut source)
class Add(_coconut_union_Expr, _coconut.NamedTuple("Add", [("a", 'Expr'), ("b", 'Expr')]), _coconut.union_variant):  #449 (line in Coconut source)
    __slots__ = ()  #449 (line in Coconut source)
    _coconut_is_data = True  #449 (line in Coconut source)
    __match_args__ = ('a', 'b')  #449 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #449 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #449 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #449 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #449 (line in Coconut source)
    def __eq__(self, other):  #449 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #449 (line in Coconut source)
    def __hash__(self):  #449 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #449 (line in Coconut source)
    if not TYPE_CHECKING:  #449 (line in Coconut source)
        a: Expr  #449 (line in Coconut source)
        b: Expr  #449 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #449 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #449 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #449 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #449 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #449 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #449 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #449 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #449 (line in Coconut source)
class Neg(_coconut_union_Expr, _coconut.NamedTuple("Neg", [("e", 'Expr')]), _coconut.union_variant):  #450 (line in Coconut source)
    __slots__ = ()  #450 (line in Coconut source)
    _coconut_is_data = True  #450 (line in Coconut source)
    __match_args__ = ('e',)  #450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #450 (line in Coconut source)
    def __eq__(self, other):  #450 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #450 (line in Coconut source)
    def __hash__(self):  #450 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #450 (line in Coconut source)
    if not TYPE_CHECKING:  #450 (line in Coconut source)
        e: Expr  #450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #450 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (e,) = _coconut.data_field_getters(1)  #450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #450 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('e',))  #450 (line in Coconut source)


if TYPE_CHECKING:  #447 (line in Coconut source)
    Expr: _coconut.typing.TypeAlias = Num | Add | Neg  #447 (line in Coconut source)
else:  #447 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Num, Add, Neg)  #447 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #447 (line in Coconut source)
    Expr = _coconut_union_Expr  #447 (line in Coconut source)

if TYPE_CHECKING:  #453 (line in Coconut source)
    def size_of(e: Expr) -> int:  #453 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #453 (line in Coconut source)
            if _coconut.isinstance(e, Num) or _coconut.isinstance(e, Add) or _coconut.isinstance(e, Neg):  #453 (line in Coconut source)
                pass  #453 (line in Coconut source)
            else:  #453 (line in Coconut source)
                _coconut.match_must_be_total(e)  #453 (line in Coconut source)
        if _coconut.isinstance(e, Num):  #455 (line in Coconut source)
            return 1  #455 (line in Coconut source)
        if _coconut.isinstance(e, Add):  #456 (line in Coconut source)
            a = e.a  #456 (line in Coconut source)
            b = e.b  #456 (line in Coconut source)
            return 1 + size_of(a) + size_of(b)  #456 (line in Coconut source)
        if _coconut.isinstance(e, Neg):  #457 (line in Coconut source)
            _coconut_case_e_0 = e.e  #457 (line in Coconut source)
            return 1 + size_of(_coconut_case_e_0)  #457 (line in Coconut source)


        raise _coconut.NotImplementedError  #453 (line in Coconut source)
else:  #453 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'int'})  #453 (line in Coconut source)
    def size_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #453 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #453 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
        if not _coconut_match_check_1:  #455 (line in Coconut source)
            if _coconut_match_args_len == 1:  #455 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #455 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Num):  #455 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Num and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Num, 'Num', 1)  #455 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_1 = True  #455 (line in Coconut source)
            if _coconut_match_check_1:  #455 (line in Coconut source)

                return 1  #455 (line in Coconut source)

        if not _coconut_match_check_1:  #456 (line in Coconut source)
            if _coconut_match_args_len == 1:  #456 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #456 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Add):  #456 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Add and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Add, 'Add', 2)  #456 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #456 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4[0]  #456 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_1 = True  #456 (line in Coconut source)
            if _coconut_match_check_1:  #456 (line in Coconut source)
                a = _coconut_match_set_name_a  #456 (line in Coconut source)
                b = _coconut_match_set_name_b  #456 (line in Coconut source)

                return 1 + size_of(a) + size_of(b)  #456 (line in Coconut source)

        if not _coconut_match_check_1:  #457 (line in Coconut source)
            if _coconut_match_args_len == 1:  #457 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #457 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Neg):  #457 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Neg and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Neg, 'Neg', 1)  #457 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #457 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_6[0]  #457 (line in Coconut source)
                        if not _coconut_match_kwargs:  #457 (line in Coconut source)
                            _coconut_match_check_1 = True  #457 (line in Coconut source)
            if _coconut_match_check_1:  #457 (line in Coconut source)
                e = _coconut_match_set_name_e  #457 (line in Coconut source)

                return 1 + size_of(e)  #457 (line in Coconut source)



        if _coconut_match_check_1 is False:  #453 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def size_of', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)




gen_expr: Gen.Gen[Expr] = Gen.recursive(  #460 (line in Coconut source)
    Gen.choice,  #461 (line in Coconut source)
    [Gen.int(Range.linear(0, 100)).__fmap__(Num),], _coconut_implicit_lambda(lambda _=None:  #462 (line in Coconut source)
    [Gen.subterm2(gen_expr, gen_expr, Add), Gen.subterm(gen_expr, Neg)]))  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #460 (line in Coconut source)


def test_recursive_shrinks_to_subterms():  #467 (line in Coconut source)
    if TYPE_CHECKING:  #468 (line in Coconut source)
        @_coconut_tco  #468 (line in Coconut source)
        def has_big_neg(e: Expr) -> bool:  #468 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #468 (line in Coconut source)
                if _coconut.isinstance(e, Neg) or _coconut.isinstance(e, Num) or _coconut.isinstance(e, Add):  #468 (line in Coconut source)
                    pass  #468 (line in Coconut source)
                else:  #468 (line in Coconut source)
                    _coconut.match_must_be_total(e)  #468 (line in Coconut source)
            if _coconut.isinstance(e, Neg) and _coconut.isinstance(e.e, Num) and _coconut.bool():  #470 (line in Coconut source)
                n = e.e.n  #470 (line in Coconut source)
                return n >= 10  #470 (line in Coconut source)
            if _coconut.isinstance(e, Neg):  #471 (line in Coconut source)
                _coconut_case_e_1 = _coconut_sentinel  #471 (line in Coconut source)
                return has_big_neg(_coconut_case_e_1)  #471 (line in Coconut source)
            if _coconut.isinstance(e, Num):  #472 (line in Coconut source)
                return False  #472 (line in Coconut source)
            if _coconut.isinstance(e, Add):  #473 (line in Coconut source)
                a = e.a  #473 (line in Coconut source)
                b = e.b  #473 (line in Coconut source)
                return has_big_neg(a) or has_big_neg(b)  #473 (line in Coconut source)

            raise _coconut.NotImplementedError  #468 (line in Coconut source)
    else:  #468 (line in Coconut source)
        @_coconut_tco  #468 (line in Coconut source)
        @_coconut_match_params('1 e', {"e": 'Expr', "return": 'bool'}, closure={"Expr": lambda: Expr, "bool": lambda: bool})  #468 (line in Coconut source)
        def has_big_neg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)

            while True:  #468 (line in Coconut source)
                _coconut_match_check_2 = False  # type: _coconut.bool  #468 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
                if not _coconut_match_check_2:  #470 (line in Coconut source)
                    if not TYPE_CHECKING:  #470 (line in Coconut source)
                        _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Neg)) if _coconut_match_args_len == 1 else False  #470 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0:  #470 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #470 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_args[0]  #470 (line in Coconut source)
                            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Neg)):  #470 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Neg and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Neg, 'Neg', 1)  #470 (line in Coconut source)
                                if _coconut_match_temp_8 is not None:  #470 (line in Coconut source)
                                    _coconut_match_temp_9 = _coconut_match_temp_8[0]  #470 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_9, Num):  #470 (line in Coconut source)
                                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Num and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Num, 'Num', 1)  #470 (line in Coconut source)
                                        if _coconut_match_temp_10 is not None:  #470 (line in Coconut source)
                                            _coconut_match_set_name_n = _coconut_match_temp_10[0]  #470 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #470 (line in Coconut source)
                                                _coconut_match_check_2 = True  #470 (line in Coconut source)
                        if _coconut_match_check_2:  #470 (line in Coconut source)
                            n = _coconut_match_set_name_n  #470 (line in Coconut source)

                            return n >= 10  #470 (line in Coconut source)

                if not _coconut_match_check_2:  #471 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0:  #471 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #471 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_args[0]  #471 (line in Coconut source)
                            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Neg)):  #471 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Neg and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Neg, 'Neg', 1)  #471 (line in Coconut source)
                                if _coconut_match_temp_12 is not None:  #471 (line in Coconut source)
                                    _coconut_match_set_name_e = _coconut_match_temp_12[0]  #471 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #471 (line in Coconut source)
                                        _coconut_match_check_2 = True  #471 (line in Coconut source)
                        if _coconut_match_check_2:  #471 (line in Coconut source)
                            e = _coconut_match_set_name_e  #471 (line in Coconut source)

                            try:  #471 (line in Coconut source)
                                _coconut_tre_check_0 = has_big_neg is _coconut_recursive_func_0  #471 (line in Coconut source)
                            except _coconut.NameError:  #471 (line in Coconut source)
                                _coconut_tre_check_0 = False  #471 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #471 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (e,), {}  #471 (line in Coconut source)
                                continue  #471 (line in Coconut source)
                            else:  #471 (line in Coconut source)
                                return _coconut_tail_call_of(has_big_neg)(e)  #471 (line in Coconut source)


                if not _coconut_match_check_2:  #472 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #472 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #472 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, Num):  #472 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Num and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Num, 'Num', 1)  #472 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #472 (line in Coconut source)
                                if not _coconut_match_kwargs:  #472 (line in Coconut source)
                                    _coconut_match_check_2 = True  #472 (line in Coconut source)
                    if _coconut_match_check_2:  #472 (line in Coconut source)

                        return False  #472 (line in Coconut source)

                if not _coconut_match_check_2:  #473 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #473 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[0]  #473 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Add):  #473 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Add and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, Add, 'Add', 2)  #473 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #473 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_16[0]  #473 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_16[1]  #473 (line in Coconut source)
                                if not _coconut_match_kwargs:  #473 (line in Coconut source)
                                    _coconut_match_check_2 = True  #473 (line in Coconut source)
                    if _coconut_match_check_2:  #473 (line in Coconut source)
                        a = _coconut_match_set_name_a  #473 (line in Coconut source)
                        b = _coconut_match_set_name_b  #473 (line in Coconut source)

                        if TYPE_CHECKING:  #473 (line in Coconut source)
                            return has_big_neg(a) or has_big_neg(b)  #473 (line in Coconut source)
                        else:  #473 (line in Coconut source)
                            _coconut_tail_operand_0 = has_big_neg(a)  #473 (line in Coconut source)
                            if _coconut_tail_operand_0:  #473 (line in Coconut source)
                                return _coconut_tail_operand_0  #473 (line in Coconut source)
                            try:  #473 (line in Coconut source)
                                _coconut_tre_check_0 = has_big_neg is _coconut_recursive_func_0  #473 (line in Coconut source)
                            except _coconut.NameError:  #473 (line in Coconut source)
                                _coconut_tre_check_0 = False  #473 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #473 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #473 (line in Coconut source)
                                continue  #473 (line in Coconut source)
                            else:  #473 (line in Coconut source)
                                return _coconut_tail_call_of(has_big_neg)(b)  #473 (line in Coconut source)



                if _coconut_match_check_2 is False:  #468 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def has_big_neg', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
                return None  #468 (line in Coconut source)

        _coconut_recursive_func_0 = has_big_neg  #468 (line in Coconut source)



    @_coconut_partial(withTests, 1000)  #475 (line in Coconut source)
    @property  #476 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #477 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #477 (line in Coconut source)
        e = await forAll(gen_expr)  #478 (line in Coconut source)
        return assert_(not has_big_neg(e))  #479 (line in Coconut source)


    assert [note.text() for note in failure_of(prop).failureAnnotations] == [  #481 (line in Coconut source)
        "Neg (Num 10)",]  #482 (line in Coconut source)



def test_transformed_generators():  #486 (line in Coconut source)
    # (a generator with IO in it)
    log: IORef[int] = IORef(0)  #488 (line in Coconut source)

    @property  #490 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #491 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #491 (line in Coconut source)
        n: int = await forAll(Gen.int(Range.linear(0, 10)).__bind__(  #492 (line in Coconut source)
            lambda n: Gen.GenT.__liftIO__(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))).__fmap__(const(n))))  #493 (line in Coconut source)
        return assert_(n <= 10)  #495 (line in Coconut source)


    assert report_of(prop).reportStatus == OK()  #497 (line in Coconut source)
    assert unIO(readIORef(log)) == 100  #498 (line in Coconut source)


# Properties:



def minimal(*gens, holds) -> T.List[str]:  #504 (line in Coconut source)
    """What the values that make a property fail shrink to."""  #505 (line in Coconut source)

    @property  #507 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #508 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #508 (line in Coconut source)
        found = await traverse_list(forAll, gens)  #509 (line in Coconut source)
        return assert_(holds(*found))  #510 (line in Coconut source)


    return [note.text() for note in failure_of(prop).failureAnnotations]  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimal)  #504 (line in Coconut source)


def traverse_list(func, gens) -> PropertyT[IO, T.Any]:  #515 (line in Coconut source)
    return reduce(  #516 (line in Coconut source)
        lambda acc, g: acc.__bind__(  #517 (line in Coconut source)
            lambda xs: func(g).__fmap__(lambda x: xs + [x,])),  #518 (line in Coconut source)
        gens,  #520 (line in Coconut source)
        PropertyT.__pure__([]))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_list)  #515 (line in Coconut source)


def test_shrinks_to_minimal():  #525 (line in Coconut source)
    ints = Gen.list(Range.linear(0, 100), Gen.int(Range.linear(0, 1000)))  #526 (line in Coconut source)
    assert minimal(ints, holds=(lambda xs: sum(xs) < 50)) == ["[ 50 ]",]  #527 (line in Coconut source)
    assert minimal(ints, holds=(lambda xs: len(xs) < 3)) == ["[ 0 , 0 , 0 ]",]  #528 (line in Coconut source)
    # (as in Haskell, the search for the smallest number goes on from where it was, so it might not be 1)
    assert re.fullmatch(  #530 (line in Coconut source)
        r"\[ \d+ , 0 \]", minimal(ints, holds=(lambda xs: sorted(xs) == xs))[0])  #531 (line in Coconut source)
    assert minimal(  #533 (line in Coconut source)
        Gen.int(Range.linear(0, 100)),  #534 (line in Coconut source)
        Gen.int(Range.linear(0, 100)),  #535 (line in Coconut source)
        holds=(lambda a, b: a <= b)  #536 (line in Coconut source)
        ) == ["1", "0"]  #537 (line in Coconut source)



def test_failures():  #540 (line in Coconut source)
    def error_of(thunk: _coconut.typing.Callable[[], T.Any]) -> str:  #541 (line in Coconut source)
        return failure_of(property(thunk)).failureMessage  #541 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_of, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "str": lambda: str})  #541 (line in Coconut source)


    assert error_of(_coconut_implicit_lambda(lambda _=None: evalEither(Left("oh no")))) == '"oh no"'  #542 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalMaybe(nothing))) == "the value was Nothing"  #543 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: eval(_coconut_implicit_lambda(lambda _=None: 1 // 0)))).startswith(  #544 (line in Coconut source)
        "━━━ Exception (ZeroDivisionError) ━━━\n")  #545 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalIO(IO(_coconut_implicit_lambda(lambda _=None: 1 // 0))))).startswith(  #547 (line in Coconut source)
        "━━━ Exception (ZeroDivisionError) ━━━\n")  #548 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: evalNF(_coconut_implicit_lambda(lambda _=None: [x // 0 for x in (1, 2)])))).startswith(  #550 (line in Coconut source)
        "━━━ Value could not be evaluated to normal form ━━━\n━━━ Exception (ZeroDivisionError) ━━━\n")  #551 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: 1 // 0)).startswith("━━━ Exception (ZeroDivisionError) ━━━\n")  #553 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: PropertyT.__fail__("just because"))) == "just because"  #554 (line in Coconut source)
    assert error_of(_coconut_implicit_lambda(lambda _=None: Gen.bool)).startswith("━━━ Exception (TypeError) ━━━\n")  #555 (line in Coconut source)
    assert [report_of(property(m)).reportStatus for m in [  #556 (line in Coconut source)
        evalEither(Right(1)),  #557 (line in Coconut source)
        evalMaybe(Just(1)),  #558 (line in Coconut source)
        evalNF(_coconut_implicit_lambda(lambda _=None: [1,])),  #559 (line in Coconut source)
        evalIO(pure(1)),  #560 (line in Coconut source)
        diff(1, (_coconut.operator.lt), 2), (_coconut_op_U2f_U3d_U3d)(1,  #561 (line in Coconut source)
        2),  #562 (line in Coconut source)
        tripping(3, show, (lambda s: Just(int(s))))  #563 (line in Coconut source)
        ]] == [OK(),] * 7  #564 (line in Coconut source)



def test_tripping_failure():  #567 (line in Coconut source)
    found = failure_of(property(tripping(123, (lambda n: str(n)[:2]), (lambda s: Just(int(s))))))  #568 (line in Coconut source)
    assert found.failureMessage == '━━━ Intermediate ━━━\n"12"', TYPE_CHECKING or _coconut_assert_msg('found.failureMessage == \'\u2501\u2501\u2501 Intermediate \u2501\u2501\u2501\\n"12"\'', 'found.failureMessage', found.failureMessage)  #569 (line in Coconut source)
    assert found.failureDiff is not None, TYPE_CHECKING or _coconut_assert_msg('found.failureDiff is not None', 'found.failureDiff', found.failureDiff)  #570 (line in Coconut source)



def test_giving_up():  #573 (line in Coconut source)
    report = report_of(withDiscards(20, property(discard)))  #574 (line in Coconut source)
    assert (report.reportStatus, report.reportTests, report.reportDiscards) == (  #575 (line in Coconut source)
        GaveUp(), 0, 20)  #576 (line in Coconut source)



def test_limits():  #580 (line in Coconut source)
    big = Gen.int(Range.constant(500, 1000))  #581 (line in Coconut source)

    @property  #583 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #584 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #584 (line in Coconut source)
        n = await forAll(big)  #585 (line in Coconut source)
        return assert_(n < 500)  #586 (line in Coconut source)


    assert failure_of(withShrinks(0, prop)).failureShrinks == 0  #588 (line in Coconut source)
    assert failure_of(prop).failureShrinks == 1  #589 (line in Coconut source)
    assert report_of(withTests(7, property(success))).reportTests == 7  #590 (line in Coconut source)



def test_coverage():  #593 (line in Coconut source)
    @property  #594 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #595 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #595 (line in Coconut source)
        n = await forAll(Gen.int(Range.constant(0, 9)))  #596 (line in Coconut source)
        await classify("even", n % 2 == 0)  #597 (line in Coconut source)
        await label("any")  #598 (line in Coconut source)
        await collect(n < 5)  #599 (line in Coconut source)
        return cover(95, "small", n < 9)  #600 (line in Coconut source)


    report = report_of(withTests(500, prop))  #602 (line in Coconut source)
    counts = {name: l.labelAnnotation for name, l in report.reportCoverage.items()}  #603 (line in Coconut source)
    assert counts["any"] == 500 == counts["True"] + counts["False"]  #604 (line in Coconut source)
    assert 200 < counts["even"] < 300  #605 (line in Coconut source)
    assert report.reportStatus.failure.failureMessage == "Labels not sufficiently covered after 500 tests", TYPE_CHECKING or _coconut_assert_msg('report.reportStatus.failure.failureMessage == "Labels not sufficiently covered after 500 tests"', 'report.reportStatus.failure.failureMessage',  #606 (line in Coconut source)
        report.reportStatus.failure.failureMessage)  #607 (line in Coconut source)
    confident = report_of(verifiedTermination(withConfidence(1000, prop)))  #610 (line in Coconut source)
    assert confident.reportStatus.failure.failureMessage.startswith(  #611 (line in Coconut source)
        "Test coverage cannot be reached after ")  #612 (line in Coconut source)



def test_retries():  #616 (line in Coconut source)
    # a test that only fails the second time that it sees each value
    seen: IORef[T.Dict[int, int]] = IORef({})  #618 (line in Coconut source)

    @property  #620 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #621 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #621 (line in Coconut source)
        n = await forAll(Gen.int(Range.constant(0, 100)))  #622 (line in Coconut source)
        times = await evalIO(readIORef(seen))  #623 (line in Coconut source)
        await evalIO(writeIORef(seen, {**times, n: times.get(n, 0) + 1}))  #624 (line in Coconut source)
        return assert_(times.get(n, 0) != 1)  #625 (line in Coconut source)


    assert failure_of(withRetries(3, prop)).failureShrinks > 0  #627 (line in Coconut source)


# Reports:



@property  #633 (line in Coconut source)
@_coconut_lazy_annotated  #634 (line in Coconut source)
async def report_example() -> PropertyT[IO, Unit]:  #634 (line in Coconut source)
    n = await forAll(  #635 (line in Coconut source)
        Gen.int(Range.linear(0, 1000)))  #636 (line in Coconut source)
    await annotateShow(n + 1)  #638 (line in Coconut source)
    await footnote("a footnote")  #639 (line in Coconut source)
    return (_coconut_op_U3d_U3d_U3d)([n, 2], [min(n, 7), 2])  #640 (line in Coconut source)



def test_report(capsys):  #643 (line in Coconut source)
    unIO(recheckAt(SEED, "", report_example))  #644 (line in Coconut source)
    lines = capsys.readouterr().out.split("\n")  #645 (line in Coconut source)
    text = "\n".join([line.rstrip() for line in lines])  #646 (line in Coconut source)
    assert re.match(  #647 (line in Coconut source)
        r"  ✗ <interactive> failed at .*test_hedgehog\.\w+:\d+:5\n    after \d+ tests? and \d+ shrinks?",  #648 (line in Coconut source)
        text)  #649 (line in Coconut source)
    unnumbered = [re.sub(r"^ +\d* ┃ ?", "", line) for line in lines]  #651 (line in Coconut source)
    source = unnumbered[unnumbered.index("@property"):]  #652 (line in Coconut source)
    # (compiled Coconut can have decorators of its own after this one)
    undecorated = (  #654 (line in Coconut source)
        (list)(  #657 (line in Coconut source)
        (dropwhile)(((lambda _coconut_obj: _coconut_obj.startswith("@")) if TYPE_CHECKING else _coconut.operator.methodcaller("startswith", "@")), source)))  #656 (line in Coconut source)
    assert "async def report_example() -> PropertyT[IO, Unit]:" in undecorated[0], TYPE_CHECKING or _coconut_assert_msg('"async def report_example() -> PropertyT[IO, Unit]:" in undecorated[0]', 'undecorated[0]', undecorated[0])  #659 (line in Coconut source)
    assert "    │ 8" in source and "    │ 9" in source  #660 (line in Coconut source)
    i = source.index("    │ ━━━ Failed (- lhs) (+ rhs) ━━━")  #661 (line in Coconut source)
    assert set(source[i - 1].strip()) == {"^"}  #662 (line in Coconut source)
    assert source[i + 1:i + 3] == ["    │ - [ 8 , 2 ]", "    │ + [ 7 , 2 ]"]  #663 (line in Coconut source)
    assert "\n    a footnote\n" in text, TYPE_CHECKING or _coconut_assert_msg('"\\n    a footnote\\n" in text', 'text', text)  #664 (line in Coconut source)
    again = re.search(r'recheckAt\((Seed\(\d+, \d+\)), "(.*)", <property>\)', text)  #665 (line in Coconut source)
    assert again is not None, TYPE_CHECKING or _coconut_assert_msg('again is not None', 'again', again)  #666 (line in Coconut source)
    assert Seed(*map(int, re.findall(r"\d+", again[1]))) == SEED  #667 (line in Coconut source)
    unIO(recheckAt(SEED, again[2], report_example))  #668 (line in Coconut source)
    assert again[0] in capsys.readouterr().out  #669 (line in Coconut source)



class Settings(_coconut.NamedTuple("Settings", [("name", 'str'), ("sizes", 'T.List[int]'), ("notes", 'T.Dict[str, str]')])):  #672 (line in Coconut source)
    __slots__ = ()  #672 (line in Coconut source)
    _coconut_is_data = True  #672 (line in Coconut source)
    __match_args__ = ('name', 'sizes', 'notes')  #672 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #672 (line in Coconut source)
    def __eq__(self, other):  #672 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #672 (line in Coconut source)
    def __hash__(self):  #672 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #672 (line in Coconut source)
    if not TYPE_CHECKING:  #672 (line in Coconut source)
        name: str  #672 (line in Coconut source)
        sizes: T.List[int]  #672 (line in Coconut source)
        notes: T.Dict[str, str]  #672 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #672 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #672 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #672 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #672 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #672 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, sizes, notes,) = _coconut.data_field_getters(3)  #672 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #672 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'sizes', 'notes'))  #672 (line in Coconut source)


def test_line_diffs():  #675 (line in Coconut source)
    old = Settings("some name", list(range(1000, 1030)), {"a": "b"})  #676 (line in Coconut source)
    new = old._replace(sizes=[n if n != 1001 else 7 for n in old.sizes], notes={})  #677 (line in Coconut source)
    found = diffOf(old, new)  #678 (line in Coconut source)
    assert (isinstance)(found, Just)  #679 (line in Coconut source)
    lines = renderValueDiff(found.x).split("\n")  #680 (line in Coconut source)
    assert lines[:7] == [  #681 (line in Coconut source)
        "  Settings",  #682 (line in Coconut source)
        '    "some name" [',  #683 (line in Coconut source)
        "      1000",  #684 (line in Coconut source)
        "-   , 1001",  #685 (line in Coconut source)
        "+   , 7",  #686 (line in Coconut source)
        "    , 1002",  #687 (line in Coconut source)
        "    , 1003"]  #688 (line in Coconut source)
    assert lines[-4:] == [  #690 (line in Coconut source)
        "    ]", '-   fromList [ ( "a" , "b" ) ]', "+   fromList []", ""]  #691 (line in Coconut source)
    assert [renderLineDiff(line) for line in toLineDiff(found.x)] == lines[:-1]  #693 (line in Coconut source)



def test_report_of_exception(capsys):  #696 (line in Coconut source)
    @property  #697 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #698 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #698 (line in Coconut source)
        n = await forAll(Gen.int(Range.linear(0, 1000)))  #699 (line in Coconut source)
        [1, 2, 3][n]  #700 (line in Coconut source)
        return success  #701 (line in Coconut source)


    assert not unIO(check(prop))  #703 (line in Coconut source)
    out = capsys.readouterr().out  #704 (line in Coconut source)
    assert "│ 3\n" in out, TYPE_CHECKING or _coconut_assert_msg('"\u2502 3\\n" in out', 'out', out)  #705 (line in Coconut source)
    assert re.search(  #706 (line in Coconut source)
        r"\^+\n.*│ ━━━ Exception \(IndexError\) ━━━\n.*│ list index out of range\n", out)  #707 (line in Coconut source)



def test_report_coverage(capsys):  #711 (line in Coconut source)
    @property  #712 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #713 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #713 (line in Coconut source)
        await cover(50, "always", True)  #714 (line in Coconut source)
        return cover(50, "never", False)  #715 (line in Coconut source)


    assert not unIO(check(prop))  #717 (line in Coconut source)
    out = capsys.readouterr().out  #718 (line in Coconut source)
    assert "    always 100% ████████████████████ ✓ 50%\n  ⚠ never    0% ···················· ✗ 50%\n" in out, TYPE_CHECKING or _coconut_assert_msg('"    always 100% \u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588 \u2713 50%\\n  \u26a0 never    0% \xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7\xb7 \u2717 50%\\n" in out', 'out', out)  #719 (line in Coconut source)
    assert "Failed (0% coverage)" in out, TYPE_CHECKING or _coconut_assert_msg('"Failed (0% coverage)" in out', 'out', out)  #723 (line in Coconut source)


# State machines:



class Put(_coconut.NamedTuple("Put", [("key", 'Var[str]'), ("value", 'int')])):  #729 (line in Coconut source)
    __slots__ = ()  #729 (line in Coconut source)
    _coconut_is_data = True  #729 (line in Coconut source)
    __match_args__ = ('key', 'value')  #729 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #729 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #729 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #729 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #729 (line in Coconut source)
    def __eq__(self, other):  #729 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #729 (line in Coconut source)
    def __hash__(self):  #729 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #729 (line in Coconut source)
    if not TYPE_CHECKING:  #729 (line in Coconut source)
        key: Var[str]  #729 (line in Coconut source)
        value: int  #729 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #729 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #729 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #729 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #729 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #729 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #729 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #729 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #729 (line in Coconut source)
class Fetch(_coconut.NamedTuple("Fetch", [("key", 'Var[str]')])):  #730 (line in Coconut source)
    __slots__ = ()  #730 (line in Coconut source)
    _coconut_is_data = True  #730 (line in Coconut source)
    __match_args__ = ('key',)  #730 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #730 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #730 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #730 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #730 (line in Coconut source)
    def __eq__(self, other):  #730 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #730 (line in Coconut source)
    def __hash__(self):  #730 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #730 (line in Coconut source)
    if not TYPE_CHECKING:  #730 (line in Coconut source)
        key: Var[str]  #730 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #730 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #730 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #730 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #730 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #730 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #730 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #730 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #730 (line in Coconut source)
class New(_coconut.NamedTuple("New", [("name", 'str')])):  #731 (line in Coconut source)
    __slots__ = ()  #731 (line in Coconut source)
    _coconut_is_data = True  #731 (line in Coconut source)
    __match_args__ = ('name',)  #731 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #731 (line in Coconut source)
    def __eq__(self, other):  #731 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #731 (line in Coconut source)
    def __hash__(self):  #731 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #731 (line in Coconut source)
    if not TYPE_CHECKING:  #731 (line in Coconut source)
        name: str  #731 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #731 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #731 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #731 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #731 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #731 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #731 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #731 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #731 (line in Coconut source)


def store_commands(ref: IORef[T.Dict[str, int]], has_bug: bool) -> T.List[Command]:  #734 (line in Coconut source)
    """
    A store of ints: New gives a key, which Put and Fetch use. (The model's
    state has the keys, as Vars, with their values.)
    """  #738 (line in Coconut source)
    new = Command(  #739 (line in Coconut source)
        lambda state: Just(Gen.string(Range.linear(1, 5), Gen.lower).__fmap__(New)),  #740 (line in Coconut source)
        lambda input_: modifyIORef(ref, lambda d: {**d, input_.name: 0}).__fmap__(  #741 (line in Coconut source)
            const(input_.name)), [  #742 (line in Coconut source)
            Require(lambda state, input_: all((name != input_.name for name, _, _ in state))),  #745 (line in Coconut source)
            Update(lambda state, input_, output: state + [(input_.name, output, 0),])])  #746 (line in Coconut source)
    put = Command(  #749 (line in Coconut source)
        lambda state: Just(liftA2(  #750 (line in Coconut source)
            Put, Gen.element([var for _, var, _ in state]), Gen.int(Range.linear(0, 200))  #751 (line in Coconut source)
        )) if state else nothing,  #752 (line in Coconut source)
        lambda input_: modifyIORef(  #753 (line in Coconut source)
            ref,  #754 (line in Coconut source)
            lambda d: {  #755 (line in Coconut source)
                **d,  #756 (line in Coconut source)
                concrete(input_.key): min(  #757 (line in Coconut source)
                    input_.value, 100  #758 (line in Coconut source)
                ) if has_bug else input_.value}), [  #759 (line in Coconut source)
            Require(lambda state, input_: any((var == input_.key for _, var, _ in state))),  #763 (line in Coconut source)
            Update(lambda state, input_, output: [  #764 (line in Coconut source)
                (name, var, input_.value if var == input_.key else value)  #765 (line in Coconut source)
                for name, var, value in state])])  #766 (line in Coconut source)
    fetch = Command(  #770 (line in Coconut source)
        lambda state: Just(  #771 (line in Coconut source)
            Gen.element([var for _, var, _ in state]).__fmap__(Fetch)  #772 (line in Coconut source)
        ) if state else nothing,  #773 (line in Coconut source)
        lambda input_: readIORef(ref).__fmap__(lambda d: d[concrete(input_.key)]), [  #774 (line in Coconut source)
            Require(lambda state, input_: any((var == input_.key for _, var, _ in state))),  #776 (line in Coconut source)
            Ensure(lambda before, after, input_, output: ((_coconut_op_U3d_U3d_U3d)(  #777 (line in Coconut source)
                output, next((value for _, var, value in after if var == input_.key)))))])  #778 (line in Coconut source)
    return [new, put, fetch]  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store_commands)  #734 (line in Coconut source)


def store_test(has_bug: bool) -> Property:  #785 (line in Coconut source)
    ref: IORef[T.Dict[str, int]] = IORef({})  #786 (line in Coconut source)
    commands = store_commands(ref, has_bug)  #787 (line in Coconut source)

    @property  #789 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #790 (line in Coconut source)
    async def prop() -> PropertyT[IO, Unit]:  #790 (line in Coconut source)
        actions = await forAll(Gen.sequential(Range.linear(1, 50), [], commands))  #791 (line in Coconut source)
        await evalIO(writeIORef(ref, {}))  #792 (line in Coconut source)
        return executeSequential([], actions)  #793 (line in Coconut source)


    return prop  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store_test)  #785 (line in Coconut source)


def test_sequential():  #798 (line in Coconut source)
    assert report_of(store_test(False)).reportStatus == OK()  #799 (line in Coconut source)
    assert ((re.sub)(r"Var \d+ =", "Var =", failure_of(store_test(True)).failureAnnotations[0].text())).split("\n") == ['Var = New "a"', "Var = Put (Var 0) 101", "Var = Fetch (Var 0)"]  #800 (line in Coconut source)



def meet(barrier: threading.Barrier) -> None:  #804 (line in Coconut source)
    """Wait for another thread to get here too, if there is one."""  #805 (line in Coconut source)
    try:  #806 (line in Coconut source)
        barrier.wait(0.25)  #807 (line in Coconut source)
    except threading.BrokenBarrierError:  #808 (line in Coconut source)
        barrier.reset()  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meet)  #804 (line in Coconut source)


def test_parallel():  #812 (line in Coconut source)
    ref: IORef[int] = IORef(0)  #813 (line in Coconut source)
    barrier = threading.Barrier(2)  #814 (line in Coconut source)

    @_coconut_tco  #816 (line in Coconut source)
    def count_command(tick: IO[int]) -> Command:  #816 (line in Coconut source)
        return _coconut_tail_call_of(Command)(  #816 (line in Coconut source)
            const(Just(Gen.constant("count"))),  #817 (line in Coconut source)
            const(tick), [  #818 (line in Coconut source)
                Update(lambda state, _, output: state + 1),  #820 (line in Coconut source)
                Ensure(lambda before, after, input_, output: (_coconut_op_U3d_U3d_U3d)(output, after))])  #821 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_command, None, lambda: {"IO": lambda: IO, "int": lambda: int, "Command": lambda: Command})  #816 (line in Coconut source)


    def counts(tick: IO[int]) -> Property:  #825 (line in Coconut source)
        @_coconut_partial(withTests, 20)  #826 (line in Coconut source)
        @_coconut_partial(withRetries, 5)  #827 (line in Coconut source)
        @property  #828 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"PropertyT": lambda: not TYPE_CHECKING and PropertyT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #829 (line in Coconut source)
        async def prop() -> PropertyT[IO, Unit]:  #829 (line in Coconut source)
            actions = await forAll(Gen.parallel(  #830 (line in Coconut source)
                Range.linear(0, 3), Range.linear(1, 3), 0, [count_command(tick),]))  #831 (line in Coconut source)
            await evalIO(writeIORef(ref, 0))  #833 (line in Coconut source)
            return executeParallel(0, actions)  #834 (line in Coconut source)


        return prop  #836 (line in Coconut source)

    # two threads that are both ticking always read the same number
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counts, None, lambda: {"IO": lambda: IO, "int": lambda: int, "Property": lambda: Property})  #825 (line in Coconut source)


    racy = readIORef(ref).__bind__(  #839 (line in Coconut source)
        lambda n: IO(lambda: meet(barrier)).__bind__(lambda _: writeIORef(ref, n + 1)).__fmap__(  #840 (line in Coconut source)
            const(n + 1)))  #841 (line in Coconut source)
    safe = atomicModifyIORef(ref, lambda n: (n + 1, n + 1))  #844 (line in Coconut source)
    assert report_of(counts(safe)).reportStatus == OK()  #845 (line in Coconut source)
    found = failure_of(counts(racy))  #846 (line in Coconut source)
    assert found.failureMessage == "no valid interleaving", TYPE_CHECKING or _coconut_assert_msg('found.failureMessage == "no valid interleaving"', 'found.failureMessage', found.failureMessage)  #847 (line in Coconut source)
    assert found.failureAnnotations[0].text().count("count") == 2  #848 (line in Coconut source)


# Tasty:



def tasty(capsys, tree: T.Any, *args: str) -> str:  #854 (line in Coconut source)
    raised(_coconut_implicit_lambda(lambda _=None: unIO(withArgs(list(args), Tasty.defaultMain(tree)))))  #855 (line in Coconut source)
    return capsys.readouterr().out  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tasty)  #854 (line in Coconut source)


def test_tasty(capsys):  #859 (line in Coconut source)
    group = Group("some", [("good", property(success)), ("bad", report_example)])  #860 (line in Coconut source)
    out = tasty(capsys, HH.fromGroup(group), "--hedgehog-tests=30")  #861 (line in Coconut source)
    assert re.match(  #862 (line in Coconut source)
        r"some\n  good: OK.*\n    passed 30 tests\.\n  bad:  FAIL.*\n      ✗ bad failed at ",  #863 (line in Coconut source)
        out)  #864 (line in Coconut source)
    replay = re.search(r'--hedgehog-replay "(.*)"', out)  #866 (line in Coconut source)
    assert replay is not None, TYPE_CHECKING or _coconut_assert_msg('replay is not None', 'replay', replay)  #867 (line in Coconut source)
    again = tasty(  #868 (line in Coconut source)
        capsys, HH.testProperty("bad", report_example), "--hedgehog-replay=" + replay[1])  #869 (line in Coconut source)
    assert replay[0] in again, TYPE_CHECKING or _coconut_assert_msg('replay[0] in again', 'replay[0]', replay[0], 'again', again)  #871 (line in Coconut source)
    assert "--hedgehog-replay" not in tasty(  #872 (line in Coconut source)
        capsys, HH.testProperty("bad", report_example), "--hedgehog-show-replay=False")  #873 (line in Coconut source)
