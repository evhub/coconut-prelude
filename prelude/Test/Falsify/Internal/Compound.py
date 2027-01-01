#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe3fe18f6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Test/Falsify/Internal/Compound.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Internal.Compound: falsify's generators that are made from others:
choices, lists, permutations, and trees.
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



import builtins as _builtins  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.Control.Monad import replicateM  #13 (line in Coconut source)
from prelude.Control.Selective import ifS  #14 (line in Coconut source)
from prelude.Data.Falsify.Permutation import Permutation  #15 (line in Coconut source)
from prelude.Data.Falsify.Permutation import apply  #15 (line in Coconut source)
from prelude.Data.Falsify.Permutation import fromSwaps  #15 (line in Coconut source)
from prelude.Data.Falsify.Tree import Branch  #16 (line in Coconut source)
from prelude.Data.Falsify.Tree import Leaf  #16 (line in Coconut source)
from prelude.Data.Falsify.Tree import Tree  #16 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #17 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #18 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #19 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import _Pure  #19 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import perturb  #19 (line in Coconut source)
from prelude.Test.Falsify.Internal.Simple import bool  #20 (line in Coconut source)
from prelude.Test.Falsify.Internal.Simple import firstThen  #20 (line in Coconut source)
from prelude.Test.Falsify.Internal.Simple import inRange  #20 (line in Coconut source)
from prelude.Test.Falsify.Marked import Drop  #21 (line in Coconut source)
from prelude.Test.Falsify.Marked import Keep  #21 (line in Coconut source)
from prelude.Test.Falsify.Marked import Marked  #21 (line in Coconut source)
from prelude.Test.Falsify.Marked import countKept  #21 (line in Coconut source)
from prelude.Test.Falsify.Marked import selectAllKept  #21 (line in Coconut source)
from prelude.Test.Falsify.Range import Range  #22 (line in Coconut source)
from prelude.Test.Falsify.Range import inclusive  #22 (line in Coconut source)
from prelude.Test.Falsify.Range import origin  #22 (line in Coconut source)
from prelude.Test.Falsify.Range import withOrigin  #22 (line in Coconut source)
from prelude.Test.Falsify.ShrinkTree import ShrinkTree  #23 (line in Coconut source)


# Choices:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def choose(first: Gen[_coconut_typevar_A_0], second: Gen[_coconut_typevar_A_0]) -> Gen[_coconut_typevar_A_0]:  #29 (line in Coconut source)
    """
    choose :: Gen a -> Gen a -> Gen a
    -- a value from either generator, shrinking towards the first. Since Gen is
    --  Selective, neither depends on what the other's samples shrank to.
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(ifS)(bool(True), first, second)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #29 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def oneof(gens: _coconut.typing.Iterable[Gen[_coconut_typevar_A_1]]) -> Gen[_coconut_typevar_A_1]:  #38 (line in Coconut source)
    """
    oneof :: NonEmpty (Gen a) -> Gen a
    -- a value from any of them, shrinking towards the first
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(frequency)([(1, gen) for gen in gens])  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #38 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def frequency(gens: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_2]])]) -> Gen[_coconut_typevar_A_2]:  #46 (line in Coconut source)
    """
    frequency :: [(Word, Gen a)] -> Gen a
    -- chooses each generator as often as its weight says, shrinking towards
    --  the ones that come first:
    --  frequency([(1, genA), (2, genB)]) is from genA a third of the time
    """  #52 (line in Coconut source)
    _coconut_where_weighted_0 = [(w, perturb(i, gen)) for i, (w, gen) in enumerate(gens) if w != 0]  #58 (line in Coconut source)


    if not _coconut_where_weighted_0:  #53 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #53 (line in Coconut source)
            "frequency: no generators with non-zero frequency")  #54 (line in Coconut source)
    return _coconut_tail_call_of(inRange(  #55 (line in Coconut source)
        inclusive((0, sum((w for w, _ in _coconut_where_weighted_0)) - 1))  #56 (line in Coconut source)
        ).__bind__)(_coconut_complex_partial(_weighted, {1: _coconut_where_weighted_0}, 2, ()))  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #46 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _weighted(n: int, weighted: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Gen[T.Any]])]) -> Gen[T.Any]:  #61 (line in Coconut source)
    """The generator at n, if each took up as much room as its weight."""  #62 (line in Coconut source)
    while True:  #61 (line in Coconut source)
        (w, gen), *rest = weighted  #63 (line in Coconut source)
        if n < w:  #64 (line in Coconut source)
            return gen  #64 (line in Coconut source)
        try:  #64 (line in Coconut source)
            _coconut_tre_check_0 = _weighted is _coconut_recursive_func_0  #64 (line in Coconut source)
        except _coconut.NameError:  #64 (line in Coconut source)
            _coconut_tre_check_0 = False  #64 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #64 (line in Coconut source)
            (n, weighted,) = (n - w, rest,)  #64 (line in Coconut source)
            continue  #64 (line in Coconut source)
        else:  #64 (line in Coconut source)
            return _coconut_tail_call_of(_weighted)(n - w, rest)  #64 (line in Coconut source)
        return None  #61 (line in Coconut source)


_coconut_recursive_func_0 = _weighted  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weighted)  #61 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def mark(gen: Gen[_coconut_typevar_A_3]) -> Gen[Marked[Gen[_coconut_typevar_A_3]]]:  #67 (line in Coconut source)
    """
    mark :: Gen a -> Gen (Marked Gen a)
    -- marks it Keep(), shrinking to Drop()
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(firstThen(Keep(), Drop()).__fmap__)(_coconut_complex_partial(Marked, {1: gen}, 2, ()))  #72 (line in Coconut source)


# Lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mark)  #67 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #79 (line in Coconut source)

@do  #78 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
async def list(length: Range[int], gen: Gen[_coconut_typevar_A_4]) -> Gen[T.List[_coconut_typevar_A_4]]:  #79 (line in Coconut source)
    """
    list :: Range Word -> Gen a -> Gen [a]
    -- a list with a length in the range, shrinking towards its origin. It can
    --  drop any of the elements, and tries the last ones first.
    """  #84 (line in Coconut source)
    n = await inRange(length)  #85 (line in Coconut source)
    marks: _coconut.typing.Sequence[Marked[Gen[_coconut_typevar_A_4]]] = await replicateM(n, mark(gen))  #86 (line in Coconut source)
    kept = await selectAllKept(_keep_at_least(origin(length), marks[::-1]))  #87 (line in Coconut source)
    return pure(_builtins.list(catMaybes(kept)))  #88 (line in Coconut source)



def _keep_at_least(n: int, marks: _coconut.typing.Sequence[Marked[T.Any]]) -> T.List[Marked[T.Any]]:  #91 (line in Coconut source)
    """Keeps the first few that were to be dropped, if fewer than n are left without them."""  #92 (line in Coconut source)
    _coconut_where_missing_0 = n - countKept(marks)  #99 (line in Coconut source)


    return [  #93 (line in Coconut source)
        x._replace(getMark=Keep()) if i <= _coconut_where_missing_0 else x  #94 (line in Coconut source)
        for i, x in zip(  #95 (line in Coconut source)
            scan((_coconut.operator.add), (1 if x.getMark == Drop() else 0 for x in marks)), marks)]  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_at_least)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _positions(xs: _coconut.typing.Sequence[T.Any]) -> Range[int]:  #102 (line in Coconut source)
    """Any position in a list that isn't empty."""  #103 (line in Coconut source)
    if not xs:  #104 (line in Coconut source)
        raise ValueError("there's nothing to choose from")  #105 (line in Coconut source)
    return _coconut_tail_call_of(inclusive)((0, len(xs) - 1))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positions)  #102 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def elem(xs: _coconut.typing.Sequence[_coconut_typevar_A_5]) -> Gen[_coconut_typevar_A_5]:  #109 (line in Coconut source)
    """
    elem :: NonEmpty a -> Gen a
    -- any of the elements, shrinking towards the first
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(inRange(_positions(xs)).__fmap__)(_coconut_partial(_coconut.operator.getitem, xs))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #109 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def pick(xs: _coconut.typing.Sequence[_coconut_typevar_A_6]) -> Gen[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_6], _coconut_typevar_A_6, T.List[_coconut_typevar_A_6]])]:  #117 (line in Coconut source)
    """
    pick :: NonEmpty a -> Gen ([a], a, [a])
    -- elem, with the elements before and after it
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(inRange(_positions(xs)).__fmap__)(  #122 (line in Coconut source)
        lambda i: (_builtins.list(xs[:i]), xs[i], _builtins.list(xs[i + 1:])))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick)  #117 (line in Coconut source)


_chunk_size = 1000  #127 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def pickBiased(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> Gen[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_7], _coconut_typevar_A_7, _coconut.typing.Iterable[_coconut_typevar_A_7]])]:  #130 (line in Coconut source)
    """
    pickBiased :: NonEmpty a -> Gen ([a], a, [a])
    -- pick, for a list that can be infinite, in which the first elements are
    --  more likely
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_pick_chunk)([], reiterable(xs))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pickBiased)  #130 (line in Coconut source)


@do  #139 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
async def _pick_chunk(before: _coconut.typing.Sequence[T.Any], xs: _coconut.typing.Iterable[T.Any]) -> Gen[T.Any]:  #140 (line in Coconut source)
    chunk, rest = _builtins.list(_coconut_iter_getitem(xs, _coconut.slice(None, _chunk_size))), reiterable(_coconut_iter_getitem(xs, _coconut.slice(_chunk_size, None)))  #141 (line in Coconut source)
    if _is_empty(rest) or await bool(True):  #142 (line in Coconut source)
        earlier, x, later = await pick(chunk)  #143 (line in Coconut source)
        return pure(([*before, *earlier], x, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: later), _coconut_eager_thunk(lambda: rest))))))  #144 (line in Coconut source)
    return _pick_chunk([*before, *chunk], rest)  #145 (line in Coconut source)



def _is_empty(xs: _coconut.typing.Iterable[T.Any]) -> _builtins.bool:  #148 (line in Coconut source)
    return not _builtins.list(_coconut_iter_getitem(xs, _coconut.slice(None, 1)))  #148 (line in Coconut source)


# Permutations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_empty)  #148 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def permutation(n: int) -> Gen[Permutation]:  #154 (line in Coconut source)
    """
    permutation :: Word -> Gen Permutation
    -- of n elements, shrinking towards fewer swaps, nearer the start
    """  #158 (line in Coconut source)
    if n > 1:  #161 (line in Coconut source)
        return _coconut_tail_call_of(traverse(_coconut_base_compose(_swap, (mark, 0, False)), (_builtins.list)(range(n - 1, 0, -1))).__bind__(  #159 (line in Coconut source)
            selectAllKept  #160 (line in Coconut source)
            ).__fmap__)(_coconut_base_compose(catMaybes, (fromSwaps, 0, False)))  #161 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(Permutation(()))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutation)  #154 (line in Coconut source)


@do  #164 (line in Coconut source)
@_coconut_lazy_annotated  #165 (line in Coconut source)
async def _swap(i: int) -> Gen[(_coconut.typing.Tuple[int, int])]:  #165 (line in Coconut source)
    a = await inRange(inclusive((1, i)))  #166 (line in Coconut source)
    b = await inRange(inclusive((i, 0)))  #167 (line in Coconut source)
    return pure((a, min(a, b)))  #168 (line in Coconut source)



_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #171 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    -- shrinks towards fewer changes, nearer the start
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(permutation(len(xs)).__fmap__)(_coconut_complex_partial(apply, {1: xs}, 2, ()))  #176 (line in Coconut source)


# Trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #171 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #183 (line in Coconut source)

@do  #182 (line in Coconut source)
@_coconut_lazy_annotated  #183 (line in Coconut source)
async def tree(size: Range[int], gen: Gen[_coconut_typevar_A_9]) -> Gen[Tree[_coconut_typevar_A_9]]:  #183 (line in Coconut source)
    """
    tree :: Range Word -> Gen a -> Gen (Tree a)
    -- a binary tree with a size in the range, shrinking towards its origin,
    --  and towards a balanced tree
    """  #188 (line in Coconut source)
    n = await inRange(size)  #189 (line in Coconut source)
    marks = _propagated(await _marked_tree(gen, n), True)  #190 (line in Coconut source)
    kept, _ = _tree_with(max(0, origin(size) - countKept(marks)), marks)  #191 (line in Coconut source)
    return _kept_tree(kept)  #192 (line in Coconut source)



@do  #195 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
async def _marked_tree(gen: Gen[T.Any], n: int) -> Gen[Tree[Marked[T.Any]]]:  #196 (line in Coconut source)
    if n == 0:  #197 (line in Coconut source)
        return pure(Leaf())  #198 (line in Coconut source)
    x = await mark(gen)  #199 (line in Coconut source)
    on_left = await inRange(withOrigin((0, n - 1), (n - 1) // 2))  #200 (line in Coconut source)
    return liftA2(  #201 (line in Coconut source)
        _coconut_partial(Branch, x), _marked_tree(gen, on_left), _marked_tree(gen, n - 1 - on_left))  #202 (line in Coconut source)



if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _propagated(t: Tree[T.Any], is_kept: _builtins.bool) -> Tree[Marked[T.Any]]:  #206 (line in Coconut source)
        """Drops everything below an element that's dropped."""  #206 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #206 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(Leaf, 0)[0] or Leaf) or _coconut.isinstance(t, _coconut.unhandled_data_type(Branch, 3)[0] or Branch):  #206 (line in Coconut source)
                pass  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                _coconut.match_must_be_total(t)  #206 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Leaf, _coconut.typing.cast(Leaf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #209 (line in Coconut source)
            return Leaf()  #209 (line in Coconut source)
        if _coconut.isinstance(t, Branch):  #210 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[0]  #210 (line in Coconut source)
            l = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[1]  #210 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[2]  #210 (line in Coconut source)
            keep = is_kept and x.getMark == Keep()  #211 (line in Coconut source)
            return Branch(  #212 (line in Coconut source)
                x._replace(getMark=Keep() if keep else Drop()),  #213 (line in Coconut source)
                _propagated(l, keep),  #214 (line in Coconut source)
                _propagated(r, keep))  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('1 t, is_kept', {"t": 'Tree[T.Any]', "is_kept": '_builtins.bool', "return": 'Tree[Marked[T.Any]]'})  #206 (line in Coconut source)
    def _propagated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """Drops everything below an element that's dropped."""  #206 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_0:  #209 (line in Coconut source)
            if _coconut_match_args_len == 2:  #209 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #209 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #209 (line in Coconut source)
                        _coconut_match_check_0 = None  #209 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Leaf, 'Leaf', 0, ())  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)

                return _coconut_tail_call_of(Leaf)()  #209 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("is_kept" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("is_kept")  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Branch if TYPE_CHECKING or _coconut_type(Branch) is _coconut_type else _coconut_checkable(Branch)):  #210 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    _coconut_match_set_name_is_kept = _coconut_match_temp_3  #210 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #210 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_4[1]  #210 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_4[2]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #210 (line in Coconut source)
                        _coconut_match_check_0 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Branch, 'Branch', 3, ())  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                x = _coconut_match_set_name_x  #210 (line in Coconut source)
                l = _coconut_match_set_name_l  #210 (line in Coconut source)
                r = _coconut_match_set_name_r  #210 (line in Coconut source)
                is_kept = _coconut_match_set_name_is_kept  #210 (line in Coconut source)

                keep = is_kept and x.getMark == Keep()  #211 (line in Coconut source)
                return _coconut_tail_call_of(Branch)(  #212 (line in Coconut source)
                    x._replace(getMark=Keep() if keep else Drop()),  #213 (line in Coconut source)
                    _propagated(l, keep),  #214 (line in Coconut source)
                    _propagated(r, keep))  #215 (line in Coconut source)



        if not _coconut_match_check_0:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _propagated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #206 (line in Coconut source)




if TYPE_CHECKING:  #219 (line in Coconut source)
    def _tree_with(n: int, t: Tree[T.Any]) -> (_coconut.typing.Tuple[Tree[Marked[T.Any]], int]):  #219 (line in Coconut source)
        """Keeps n more of the elements, none of which are below a dropped one; also gives how many of the n it couldn't."""  #219 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #219 (line in Coconut source)
            if n == 0:  #219 (line in Coconut source)
                pass  #219 (line in Coconut source)
            else:  #219 (line in Coconut source)
                _coconut.match_unhandled(n)  #219 (line in Coconut source)
                if _coconut.isinstance(t, _coconut.unhandled_data_type(Leaf, 0)[0] or Leaf) or _coconut.isinstance(t, _coconut.unhandled_data_type(Branch, 3)[0] or Branch):  #219 (line in Coconut source)
                    pass  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut.match_must_be_total(t)  #219 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        if n == 0:  #222 (line in Coconut source)
            return (t, 0)  #222 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Leaf, _coconut.typing.cast(Leaf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #223 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_1):  #223 (line in Coconut source)
            return (Leaf(), n)  #223 (line in Coconut source)
        if _coconut.isinstance(t, Branch):  #224 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[0]  #224 (line in Coconut source)
            l = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[1]  #224 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[2]  #224 (line in Coconut source)
            left, after_left = _tree_with(n - (1 if x.getMark == Drop() else 0), l)  #225 (line in Coconut source)
            right, after = _tree_with(after_left, r)  #226 (line in Coconut source)
            return (Branch(x._replace(getMark=Keep()), left, right), after)  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    @_coconut_match_params('0 n, t', {"n": 'int', "t": 'Tree[T.Any]', "return": '(_coconut.typing.Tuple[Tree[Marked[T.Any]], int])'})  #219 (line in Coconut source)
    def _tree_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """Keeps n more of the elements, none of which are below a dropped one; also gives how many of the n it couldn't."""  #219 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #219 (line in Coconut source)
        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #222 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #222 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_5  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                t = _coconut_match_set_name_t  #222 (line in Coconut source)

                return (t, 0)  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #223 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #223 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_1 = True  #223 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #223 (line in Coconut source)
                        _coconut_match_check_1 = None  #223 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Leaf, 'Leaf', 0, ())  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                n = _coconut_match_set_name_n  #223 (line in Coconut source)

                return (Leaf(), n)  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Branch if TYPE_CHECKING or _coconut_type(Branch) is _coconut_type else _coconut_checkable(Branch)):  #224 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_9[1]  #224 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_9[2]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_1 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #224 (line in Coconut source)
                        _coconut_match_check_1 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Branch, 'Branch', 3, ())  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                n = _coconut_match_set_name_n  #224 (line in Coconut source)
                x = _coconut_match_set_name_x  #224 (line in Coconut source)
                l = _coconut_match_set_name_l  #224 (line in Coconut source)
                r = _coconut_match_set_name_r  #224 (line in Coconut source)

                left, after_left = _tree_with(n - (1 if x.getMark == Drop() else 0), l)  #225 (line in Coconut source)
                right, after = _tree_with(after_left, r)  #226 (line in Coconut source)
                return (Branch(x._replace(getMark=Keep()), left, right), after)  #227 (line in Coconut source)



        if not _coconut_match_check_1:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree_with', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #219 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def _kept_tree(t: Tree[T.Any]) -> T.Any:  #230 (line in Coconut source)
        """Generates the elements that are kept."""  #230 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #230 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(Leaf, 0)[0] or Leaf):  #230 (line in Coconut source)
                pass  #230 (line in Coconut source)
            elif _coconut.isinstance(t, _coconut.unhandled_data_type(Branch, 3)[0] or Branch):  #230 (line in Coconut source)
                _coconut.match_unhandled(t)  #230 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Marked, 2)[0] or Marked):  #230 (line in Coconut source)
                    pass  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #230 (line in Coconut source)
            else:  #230 (line in Coconut source)
                _coconut.match_must_be_total(t)  #230 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Marked, 'Marked', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Leaf, _coconut.typing.cast(Leaf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #233 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_2):  #233 (line in Coconut source)
            return Pure(Leaf())  #233 (line in Coconut source)
        if _coconut.isinstance(t, Branch) and _coconut.bool():  #234 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[0]  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Marked)  #234 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Marked)(_coconut_case_item_0))[0]  #234 (line in Coconut source)
            gen = _coconut.data_fields_tuple(_coconut.fields_of(Marked)(_coconut_case_item_0))[1]  #234 (line in Coconut source)
            l = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[1]  #234 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[2]  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_lambda_0 = (lambda x, _coconut_lambda_arg_1: ([(Branch(x, a, b)) for [a, b] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #237 (line in Coconut source)
            else:  #234 (line in Coconut source)
                @_coconut_tco  #234 (line in Coconut source)
                @_coconut_match_params('2 x, _coconut_match_arg_1')  #234 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
                    if TYPE_CHECKING:  #234 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #234 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut.unmatched  #234 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut.unmatched  #234 (line in Coconut source)
                        x = _coconut.unmatched  #237 (line in Coconut source)
                        a = _coconut.unmatched  #237 (line in Coconut source)
                        b = _coconut.unmatched  #237 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
                    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs)):  #234 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (x, (a, b))', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #234 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #234 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #234 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (x, (a, b))', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_10[0]  #234 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_10[1]  #234 (line in Coconut source)
                    if _coconut_match_kwargs:  #234 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (x, (a, b))', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)
                    x = _coconut_match_set_name_x  #234 (line in Coconut source)
                    a = _coconut_match_set_name_a  #234 (line in Coconut source)
                    b = _coconut_match_set_name_b  #234 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #234 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (x, (a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
                    return _coconut_tail_call_of(Branch)(x, a, b)  #237 (line in Coconut source)

            return ifS(  #234 (line in Coconut source)
                _Pure(m == Keep()),  #235 (line in Coconut source)
                liftA2(  #236 (line in Coconut source)
                    (((lambda x, _coconut_lambda_arg_1: ([(Branch(x, a, b)) for [a, b] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #237 (line in Coconut source)
                    gen,  #238 (line in Coconut source)
                    liftA2((_coconut_comma_op), _kept_tree(l), _kept_tree(r))),  #239 (line in Coconut source)
                _Pure(Leaf()))  #241 (line in Coconut source)


        raise _coconut.NotImplementedError  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Tree[T.Any]', "return": 'T.Any'})  #230 (line in Coconut source)
    def _kept_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        """Generates the elements that are kept."""  #230 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if not _coconut_match_check_2:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #233 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_2 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #233 (line in Coconut source)
                        _coconut_match_check_2 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Leaf, 'Leaf', 0, ())  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)

                return _coconut_tail_call_of(Pure)(Leaf())  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Branch if TYPE_CHECKING or _coconut_type(Branch) is _coconut_type else _coconut_checkable(Branch)):  #234 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #234 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_14[1]  #234 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_14[2]  #234 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Marked if TYPE_CHECKING or _coconut_type(Marked) is _coconut_type else _coconut_checkable(Marked)):  #234 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Marked, 'Marked', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #234 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_16[0]  #234 (line in Coconut source)
                                _coconut_match_set_name_gen = _coconut_match_temp_16[1]  #234 (line in Coconut source)
                                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                    _coconut_match_check_2 = True  #234 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #234 (line in Coconut source)
                                _coconut_match_check_2 = None  #234 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_15, Marked, 'Marked', 2, ())  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #234 (line in Coconut source)
                        _coconut_match_check_2 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Branch, 'Branch', 3, ())  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)
                m = _coconut_match_set_name_m  #234 (line in Coconut source)
                gen = _coconut_match_set_name_gen  #234 (line in Coconut source)
                l = _coconut_match_set_name_l  #234 (line in Coconut source)
                r = _coconut_match_set_name_r  #234 (line in Coconut source)

                if TYPE_CHECKING:  #234 (line in Coconut source)
                    _coconut_lambda_0 = (lambda x, _coconut_lambda_arg_1: ([(Branch(x, a, b)) for [a, b] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #237 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    @_coconut_tco  #234 (line in Coconut source)
                    @_coconut_match_params('2 x, _coconut_match_arg_1')  #234 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
                        if TYPE_CHECKING:  #234 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #234 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut.unmatched  #234 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut.unmatched  #234 (line in Coconut source)
                            x = _coconut.unmatched  #237 (line in Coconut source)
                            a = _coconut.unmatched  #237 (line in Coconut source)
                            b = _coconut.unmatched  #237 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
                        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs)):  #234 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (x, (a, b))', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #234 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1]  #234 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #234 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (x, (a, b))', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_10[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_10[1]  #234 (line in Coconut source)
                        if _coconut_match_kwargs:  #234 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (x, (a, b))', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)
                        x = _coconut_match_set_name_x  #234 (line in Coconut source)
                        a = _coconut_match_set_name_a  #234 (line in Coconut source)
                        b = _coconut_match_set_name_b  #234 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #234 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (x, (a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
                        return _coconut_tail_call_of(Branch)(x, a, b)  #237 (line in Coconut source)

                return _coconut_tail_call_of(ifS)(  #234 (line in Coconut source)
                    _Pure(m == Keep()),  #235 (line in Coconut source)
                    liftA2(  #236 (line in Coconut source)
                        (((lambda x, _coconut_lambda_arg_1: ([(Branch(x, a, b)) for [a, b] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #237 (line in Coconut source)
                        gen,  #238 (line in Coconut source)
                        liftA2((_coconut_comma_op), _kept_tree(l), _kept_tree(r))),  #239 (line in Coconut source)
                    _Pure(Leaf()))  #241 (line in Coconut source)



        if not _coconut_match_check_2:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kept_tree', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #230 (line in Coconut source)




_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def bst(gen: _coconut.typing.Callable[[int], Gen[_coconut_typevar_B_0]], bounds: (_coconut.typing.Tuple[int, int])) -> Gen[Tree[(_coconut.typing.Tuple[int, _coconut_typevar_B_0])]]:  #245 (line in Coconut source)
    """
    bst :: Integral a => (a -> Gen b) -> (a, a) -> Gen (Tree (a, b))
    -- a binary search tree with every key within the bounds, given how to
    --  generate the value of each, which shrinks by dropping parts of it
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_keys(*bounds).__bind__)(_coconut_lambda_partial(  #251 (line in Coconut source)
        traverse, lambda key: gen(key).__fmap__(_coconut_partial((_coconut_comma_op), key))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bst)  #245 (line in Coconut source)


@do  #256 (line in Coconut source)
@_coconut_lazy_annotated  #257 (line in Coconut source)
async def _keys(lo: int, hi: int) -> Gen[Tree[int]]:  #257 (line in Coconut source)
    if lo > hi:  #258 (line in Coconut source)
        return pure(Leaf())  #259 (line in Coconut source)
    if lo == hi:  #260 (line in Coconut source)
        return pure(Branch(lo, Leaf(), Leaf()))  #261 (line in Coconut source)
    if not await firstThen(True, False):  #262 (line in Coconut source)
        return pure(Leaf())  #263 (line in Coconut source)
    mid = (lo + hi) // 2  #264 (line in Coconut source)
    return liftA2(_coconut_partial(Branch, mid), _keys(lo, mid - 1), _keys(mid + 1, hi))  #265 (line in Coconut source)


# Shrink trees:



if TYPE_CHECKING:  #271 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #271 (line in Coconut source)
    _coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #271 (line in Coconut source)
    _coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def path(validShrink: _coconut.typing.Callable[[_coconut_typevar_A_10], Either[_coconut_typevar_N_0, _coconut_typevar_P_0]], tree: ShrinkTree[_coconut_typevar_A_10]) -> Gen[Either[_coconut_typevar_N_0, NonEmpty[_coconut_typevar_P_0]]]:  #271 (line in Coconut source)
        """
    path :: (a -> Either n p) -> ShrinkTree a -> Gen (Either n (NonEmpty p))
    -- some way down the tree, through values for which validShrink gives a
    --  Right; it shrinks towards short ones, through subtrees that come first
    """  #271 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #271 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(ShrinkTree, 2)[0] or ShrinkTree):  #271 (line in Coconut source)
                pass  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #271 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ShrinkTree, 'ShrinkTree', 2)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        if _coconut.isinstance(tree, ShrinkTree):  #281 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(ShrinkTree)(tree))[0]  #281 (line in Coconut source)
            shrinks = _coconut.data_fields_tuple(_coconut.fields_of(ShrinkTree)(tree))[1]  #281 (line in Coconut source)
            _coconut_case_match_to_0 = validShrink(x)  #282 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #282 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #282 (line in Coconut source)
                n = _coconut.unmatched  #282 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #282 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #282 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_17[0]  #282 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #282 (line in Coconut source)
            if _coconut_case_match_check_0:  #282 (line in Coconut source)
                n = _coconut_match_set_name_n  #282 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #282 (line in Coconut source)
                return _Pure(Left(n))  #282 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #283 (line in Coconut source)
                if TYPE_CHECKING:  #283 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #283 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #283 (line in Coconut source)
                    p = _coconut.unmatched  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #283 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_18[0]  #283 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #283 (line in Coconut source)
                if _coconut_case_match_check_0:  #283 (line in Coconut source)
                    p = _coconut_match_set_name_p  #283 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #283 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #283 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
                        if TYPE_CHECKING:  #283 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut.unmatched  #283 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut.unmatched  #283 (line in Coconut source)
                            first = _coconut.unmatched  #284 (line in Coconut source)
                            rest = _coconut.unmatched  #284 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #283 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                        if not ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))):  #283 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #283 (line in Coconut source)
                        if not (_coconut.len(_coconut_match_temp_19) >= 1):  #283 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_19[0]  #283 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19[1:]  #283 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_20  #283 (line in Coconut source)
                        if _coconut_match_kwargs:  #283 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                        first = _coconut_match_set_name_first  #283 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #283 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #283 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((first, *rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #283 (line in Coconut source)
                        return T.cast(T.Any, Right)(NonEmpty(first, rest))  #284 (line in Coconut source)

                    return _from_any(validShrink, p, shrinks()).__fmap__(_coconut_lambda_1)  #283 (line in Coconut source)


            if _coconut_case_match_check_0 is False:  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #281 (line in Coconut source)
                        _coconut.match_already_handled()  #281 (line in Coconut source)
                    else:  #281 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #281 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #281 (line in Coconut source)

            raise _coconut_MatchError('case(validShrink, ShrinkTree(x, shrinks)) = match validShrink(x):', _coconut_case_match_to_0)  #281 (line in Coconut source)

        raise _coconut.NotImplementedError  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('2 validShrink, tree')  #271 (line in Coconut source)
    def path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)
        """
    path :: (a -> Either n p) -> ShrinkTree a -> Gen (Either n (NonEmpty p))
    -- some way down the tree, through values for which validShrink gives a
    --  Right; it shrinks towards short ones, through subtrees that come first
    """  #271 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        if not _coconut_match_check_3:  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("validShrink" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                _coconut_match_set_name_validShrink = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, ShrinkTree if TYPE_CHECKING or _coconut_type(ShrinkTree) is _coconut_type else _coconut_checkable(ShrinkTree)):  #281 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ShrinkTree, 'ShrinkTree', 2)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #281 (line in Coconut source)
                        _coconut_match_set_name_shrinks = _coconut_match_temp_22[1]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_3 = True  #281 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #281 (line in Coconut source)
                        _coconut_match_check_3 = None  #281 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_21, ShrinkTree, 'ShrinkTree', 2, ())  #281 (line in Coconut source)
            if _coconut_match_check_3:  #281 (line in Coconut source)
                validShrink = _coconut_match_set_name_validShrink  #281 (line in Coconut source)
                x = _coconut_match_set_name_x  #281 (line in Coconut source)
                shrinks = _coconut_match_set_name_shrinks  #281 (line in Coconut source)

                _coconut_case_match_to_0 = validShrink(x)  #282 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #282 (line in Coconut source)
                if TYPE_CHECKING:  #282 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #282 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #282 (line in Coconut source)
                    n = _coconut.unmatched  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #282 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #282 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_17[0]  #282 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #282 (line in Coconut source)
                if _coconut_case_match_check_0:  #282 (line in Coconut source)
                    n = _coconut_match_set_name_n  #282 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #282 (line in Coconut source)
                    return _coconut_tail_call_of(_Pure)(Left(n))  #282 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #283 (line in Coconut source)
                    if TYPE_CHECKING:  #283 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #283 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut.unmatched  #283 (line in Coconut source)
                        p = _coconut.unmatched  #283 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #283 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #283 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_18[0]  #283 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #283 (line in Coconut source)
                    if _coconut_case_match_check_0:  #283 (line in Coconut source)
                        p = _coconut_match_set_name_p  #283 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #283 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #283 (line in Coconut source)
                        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
                            if TYPE_CHECKING:  #283 (line in Coconut source)
                                _coconut_match_set_name_first = _coconut.unmatched  #283 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut.unmatched  #283 (line in Coconut source)
                                first = _coconut.unmatched  #284 (line in Coconut source)
                                rest = _coconut.unmatched  #284 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #283 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                            if not ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))):  #283 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #283 (line in Coconut source)
                            if not (_coconut.len(_coconut_match_temp_19) >= 1):  #283 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_19[0]  #283 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[1:]  #283 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_20  #283 (line in Coconut source)
                            if _coconut_match_kwargs:  #283 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((first, *rest))', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
                            first = _coconut_match_set_name_first  #283 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #283 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #283 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((first, *rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #283 (line in Coconut source)
                            return T.cast(T.Any, Right)(NonEmpty(first, rest))  #284 (line in Coconut source)

                        return _coconut_tail_call_of(_from_any(validShrink, p, shrinks()).__fmap__)(_coconut_lambda_1)  #283 (line in Coconut source)


                if _coconut_case_match_check_0 is False:  #281 (line in Coconut source)
                    if TYPE_CHECKING:  #281 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #281 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #281 (line in Coconut source)
                            _coconut.match_already_handled()  #281 (line in Coconut source)
                        else:  #281 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #281 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #281 (line in Coconut source)

                raise _coconut_MatchError('case(validShrink, ShrinkTree(x, shrinks)) = match validShrink(x):', _coconut_case_match_to_0)  #281 (line in Coconut source)


        if not _coconut_match_check_3:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def path[A, N, P]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #271 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def _from_any(  #288 (line in Coconut source)
    valid: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #289 (line in Coconut source)
    p: T.Any,  #290 (line in Coconut source)
    subtrees: _coconut.typing.Iterable[ShrinkTree[T.Any]]  #291 (line in Coconut source)
    ) -> Gen[T.List[T.Any]]:  #292 (line in Coconut source)
    """
    A way down into any of the subtrees. A map, as toShrinkTree makes them, is
    chosen from before it's applied, so that only the chosen ones are made.
    """  #296 (line in Coconut source)
    if (_coconut.isinstance)(subtrees, map) and len(subtrees.iters) == 1:  #299 (line in Coconut source)
        return _coconut_tail_call_of(_way_down)(valid, p, reiterable(subtrees.iters[0]), subtrees.func)  #298 (line in Coconut source)
    return _coconut_tail_call_of(_way_down)(valid, p, reiterable(subtrees), ident)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_any)  #288 (line in Coconut source)


@do  #304 (line in Coconut source)
@_coconut_lazy_annotated  #305 (line in Coconut source)
async def _way_down(  #305 (line in Coconut source)
    valid: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #306 (line in Coconut source)
    p: T.Any,  #307 (line in Coconut source)
    choices: _coconut.typing.Iterable[T.Any],  #308 (line in Coconut source)
    subtree: _coconut.typing.Callable[[T.Any], ShrinkTree[T.Any]]  #309 (line in Coconut source)
    ) -> Gen[T.List[T.Any]]:  #310 (line in Coconut source)
    if _is_empty(choices):  #311 (line in Coconut source)
        return pure([p,])  #312 (line in Coconut source)
    before, choice, after = await pickBiased(choices)  #313 (line in Coconut source)
    chosen = subtree(choice)  #314 (line in Coconut source)
    _coconut_case_match_to_1 = valid(chosen.value)  #315 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #316 (line in Coconut source)
    if TYPE_CHECKING:  #316 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #316 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #316 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #316 (line in Coconut source)
            _coconut_case_match_check_1 = True  #316 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #316 (line in Coconut source)
        return _way_down(valid, p, reiterable(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: before), _coconut_eager_thunk(lambda: after))))), subtree)  #317 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #318 (line in Coconut source)
        if TYPE_CHECKING:  #318 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #318 (line in Coconut source)
            _coconut_match_set_name_next_p = _coconut.unmatched  #318 (line in Coconut source)
            next_p = _coconut.unmatched  #318 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #318 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #318 (line in Coconut source)
                _coconut_match_set_name_next_p = _coconut_match_temp_24[0]  #318 (line in Coconut source)
                _coconut_case_match_check_1 = True  #318 (line in Coconut source)
        if _coconut_case_match_check_1:  #318 (line in Coconut source)
            next_p = _coconut_match_set_name_next_p  #318 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #318 (line in Coconut source)
            return choose(  #319 (line in Coconut source)
                _Pure([p,]),  #320 (line in Coconut source)
                _from_any(valid, next_p, chosen.shrinks()).__fmap__(_coconut_left_section(_coconut.operator.add, [p,])))  #321 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #315 (line in Coconut source)
        if TYPE_CHECKING:  #315 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #315 (line in Coconut source)
                _coconut.match_already_handled()  #315 (line in Coconut source)
            else:  #315 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #315 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #315 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def pathAny(tree: ShrinkTree[_coconut_typevar_A_11]) -> Gen[NonEmpty[_coconut_typevar_A_11]]:  #325 (line in Coconut source)
    """
    pathAny :: ShrinkTree a -> Gen (NonEmpty a)
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(path(Right, tree).__fmap__)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathAny)  #325 (line in Coconut source)


__all__ = [  #332 (line in Coconut source)
    "choose",  #333 (line in Coconut source)
    "oneof",  #334 (line in Coconut source)
    "frequency",  #335 (line in Coconut source)
    "mark",  #336 (line in Coconut source)
    "list",  #337 (line in Coconut source)
    "elem",  #338 (line in Coconut source)
    "pick",  #339 (line in Coconut source)
    "pickBiased",  #340 (line in Coconut source)
    "permutation",  #341 (line in Coconut source)
    "shuffle",  #342 (line in Coconut source)
    "tree",  #343 (line in Coconut source)
    "bst",  #344 (line in Coconut source)
    "path",  #345 (line in Coconut source)
    "pathAny"]  #346 (line in Coconut source)
