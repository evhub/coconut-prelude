#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba0a34

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_these_align.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.These (+ Combinators), Data.Semialign, Data.Align, and Data.Crosswalk."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import itertools  #3 (line in Coconut source)

from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.classes import ap  #5 (line in Coconut source)
from prelude.base.classes import bind  #5 (line in Coconut source)
from prelude.base.classes import mappend  #5 (line in Coconut source)
from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import asTypeOf  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Nothing  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.foldable import toList  #7 (line in Coconut source)
from prelude.base.foldable import traverse  #7 (line in Coconut source)
from prelude.base.foldable import sum  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.read import read  #9 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #10 (line in Coconut source)
from prelude.Data.Bifoldable import biList  #11 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #12 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #13 (line in Coconut source)
from prelude.Data.Sequence import Seq  #14 (line in Coconut source)
from prelude.Data.Tree import Node  #15 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #16 (line in Coconut source)
from prelude.Data.These import These_  #17 (line in Coconut source)
from prelude.Data.These import This  #17 (line in Coconut source)
from prelude.Data.These import That  #17 (line in Coconut source)
from prelude.Data.These import These  #17 (line in Coconut source)
from prelude.Data.These import these  #17 (line in Coconut source)
from prelude.Data.These import fromThese  #17 (line in Coconut source)
from prelude.Data.These import mergeThese  #17 (line in Coconut source)
from prelude.Data.These import mergeTheseWith  #17 (line in Coconut source)
from prelude.Data.These import partitionThese  #17 (line in Coconut source)
from prelude.Data.These import partitionHereThere  #17 (line in Coconut source)
from prelude.Data.These import partitionEithersNE  #17 (line in Coconut source)
from prelude.Data.These import distrThesePair  #17 (line in Coconut source)
from prelude.Data.These import undistrThesePair  #17 (line in Coconut source)
from prelude.Data.These import distrPairThese  #17 (line in Coconut source)
from prelude.Data.These import undistrPairThese  #17 (line in Coconut source)
from prelude.Data.These.Combinators import swapThese  #34 (line in Coconut source)
from prelude.Data.These.Combinators import assocThese  #34 (line in Coconut source)
from prelude.Data.These.Combinators import unassocThese  #34 (line in Coconut source)
from prelude.Data.These.Combinators import justThis  #34 (line in Coconut source)
from prelude.Data.These.Combinators import justThat  #34 (line in Coconut source)
from prelude.Data.These.Combinators import justThese  #34 (line in Coconut source)
from prelude.Data.These.Combinators import justHere  #34 (line in Coconut source)
from prelude.Data.These.Combinators import justThere  #34 (line in Coconut source)
from prelude.Data.These.Combinators import catThis  #34 (line in Coconut source)
from prelude.Data.These.Combinators import catThat  #34 (line in Coconut source)
from prelude.Data.These.Combinators import catThese  #34 (line in Coconut source)
from prelude.Data.These.Combinators import catHere  #34 (line in Coconut source)
from prelude.Data.These.Combinators import catThere  #34 (line in Coconut source)
from prelude.Data.These.Combinators import isThis  #34 (line in Coconut source)
from prelude.Data.These.Combinators import isThese  #34 (line in Coconut source)
from prelude.Data.These.Combinators import hasHere  #34 (line in Coconut source)
from prelude.Data.These.Combinators import hasThere  #34 (line in Coconut source)
from prelude.Data.These.Combinators import mapThis  #34 (line in Coconut source)
from prelude.Data.These.Combinators import mapThat  #34 (line in Coconut source)
from prelude.Data.These.Combinators import mapThese  #34 (line in Coconut source)
from prelude.Data.These.Combinators import mapHere  #34 (line in Coconut source)
from prelude.Data.These.Combinators import bitraverseThese  #34 (line in Coconut source)
from prelude.Data.Align import nil  #58 (line in Coconut source)
from prelude.Data.Align import align  #58 (line in Coconut source)
from prelude.Data.Align import alignWith  #58 (line in Coconut source)
from prelude.Data.Align import salign  #58 (line in Coconut source)
from prelude.Data.Align import padZip  #58 (line in Coconut source)
from prelude.Data.Align import padZipWith  #58 (line in Coconut source)
from prelude.Data.Align import lpadZip  #58 (line in Coconut source)
from prelude.Data.Align import rpadZip  #58 (line in Coconut source)
from prelude.Data.Align import unalign  #58 (line in Coconut source)
from prelude.Data.Crosswalk import crosswalk  #69 (line in Coconut source)
from prelude.Data.Crosswalk import sequenceL  #69 (line in Coconut source)

ts: _coconut.typing.Sequence[These_[int, str]] = [This(1), That("a"), These(2, "b")]  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


def test_these_eliminators() -> None:  #74 (line in Coconut source)
    assert [these(str, str.upper, lambda x, y: f"{x}{y}", t) for t in ts] == [  #75 (line in Coconut source)
        "1", "A", "2b"]  #76 (line in Coconut source)
    assert [fromThese(0, "", t) for t in ts] == [(1, ""), (0, "a"), (2, "b")]  #78 (line in Coconut source)
    assert mergeThese((_coconut.operator.add), These(1, 2)) == 3  #79 (line in Coconut source)
    assert mergeThese((_coconut.operator.add), That(5)) == 5  #80 (line in Coconut source)
    assert mergeTheseWith(len, str.__len__, (_coconut.operator.add), These("ab", "c")) == 3  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_these_eliminators)  #74 (line in Coconut source)


def test_these_instances() -> None:  #84 (line in Coconut source)
    assert [fmap((((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))), t) for t in ts] == [This(1), That("A"), These(2, "B")]  #85 (line in Coconut source)
    assert [bimap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))), t) for t in ts] == [  #86 (line in Coconut source)
        This(2), That("A"), These(3, "B")]  #87 (line in Coconut source)
    assert [toList(t) for t in ts] == [[], ["a",], ["b",]]  #89 (line in Coconut source)
    assert sum(These(1, 2)) == 2  #90 (line in Coconut source)
    assert [biList(t) for t in ts] == [[1,], ["a",], [2, "b"]]  #91 (line in Coconut source)
    assert traverse(lambda x: [x, x * 2], These("w", 1)) == [These("w", 1), These("w", 2)]  #92 (line in Coconut source)
    assert (asTypeOf)(traverse(lambda x: [x,], This(1)), []) == [This(1),]  #93 (line in Coconut source)
    assert bitraverse(Just, Just, These(1, 2)) == Just(These(1, 2))  #94 (line in Coconut source)
    assert bitraverseThese(lambda x: nothing, Just, These(1, 2)) == Nothing()  #95 (line in Coconut source)
    assert show(These(1, Just(2))) == "These 1 (Just 2)"  #96 (line in Coconut source)
    assert read("These 1 (That 'a')") == These(1, That("a"))  #97 (line in Coconut source)
    assert sorted([These(0, 0), That(0), This(9)]) == [This(9), That(0), These(0, 0)]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_these_instances)  #84 (line in Coconut source)


def test_these_semigroup_and_monad() -> None:  #101 (line in Coconut source)
    # the heres and the theres mappend separately
    table = [  #103 (line in Coconut source)
        (This([1,]), This([2,]), This([1, 2])),  #104 (line in Coconut source)
        (This([1,]), That("b"), These([1,], "b")),  #105 (line in Coconut source)
        (That("a"), This([2,]), These([2,], "a")),  #106 (line in Coconut source)
        (That("a"), That("b"), That("ab")),  #107 (line in Coconut source)
        (These([1,], "a"), These([2,], "b"), These([1, 2], "ab")),  #108 (line in Coconut source)
        (These([1,], "a"), This([2,]), These([1, 2], "a"))]  #109 (line in Coconut source)
    assert [mappend(x, y) for x, y, _ in table] == [expected for _, _, expected in table]  #111 (line in Coconut source)
    step = lambda x: These([f"saw {x}",], x + 1)  #112 (line in Coconut source)
    assert (bind)(These(["start",], 1), step) == These(["start", "saw 1"], 2)  #113 (line in Coconut source)
    assert (bind)(This(["stop",]), step) == This(["stop",])  #114 (line in Coconut source)
    assert (bind)(That(1), step) == These(["saw 1",], 2)  #115 (line in Coconut source)
    assert (ap)(These(["a",], (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), These(["b",], 4)) == These(["a", "b"], 40)  #116 (line in Coconut source)
    assert (asTypeOf)(pure(1), That(0)) == That(1)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_these_semigroup_and_monad)  #101 (line in Coconut source)


def test_these_partitions_and_distribution() -> None:  #120 (line in Coconut source)
    assert partitionThese(ts) == ([1,], ["a",], [(2, "b"),])  #121 (line in Coconut source)
    assert partitionHereThere(iter(ts)) == ([1, 2], ["a", "b"])  #122 (line in Coconut source)
    assert partitionEithersNE([Left(1), Right("a"), Left(2)]) == These(  #123 (line in Coconut source)
        NonEmpty(1, [2,]), NonEmpty("a", []))  #124 (line in Coconut source)
    assert partitionEithersNE([Right("a"),]) == That(NonEmpty("a", []))  #126 (line in Coconut source)
    pair_heres = [This((1, 2)), That(3), These((1, 2), 3)]  #127 (line in Coconut source)
    assert [undistrThesePair(distrThesePair(t)) for t in pair_heres] == pair_heres  #128 (line in Coconut source)
    pairs = [This((1, "c")), That((2, "c")), These((1, "c"), (2, "c"))]  #129 (line in Coconut source)
    assert [distrPairThese(undistrPairThese(t)) for t in pairs] == pairs  #130 (line in Coconut source)
    assert undistrThesePair((This(1), These(2, "c"))) == These((1, 2), "c")  #131 (line in Coconut source)
    assert undistrThesePair((These(1, "a"), That("b"))) == That("a")  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_these_partitions_and_distribution)  #120 (line in Coconut source)


def test_these_combinators() -> None:  #135 (line in Coconut source)
    assert [justThis(t) for t in ts] == [Just(1), nothing, nothing]  #136 (line in Coconut source)
    assert [justThat(t) for t in ts] == [nothing, Just("a"), nothing]  #137 (line in Coconut source)
    assert [justThese(t) for t in ts] == [nothing, nothing, Just((2, "b"))]  #138 (line in Coconut source)
    assert [justHere(t) for t in ts] == [Just(1), nothing, Just(2)]  #139 (line in Coconut source)
    assert [justThere(t) for t in ts] == [nothing, Just("a"), Just("b")]  #140 (line in Coconut source)
    assert (list(catThis(ts)), list(catThat(ts)), list(catThese(ts))) == (  #141 (line in Coconut source)
        [1,], ["a",], [(2, "b"),])  #142 (line in Coconut source)
    assert (list(catHere(ts)), list(catThere(ts))) == ([1, 2], ["a", "b"])  #144 (line in Coconut source)
    assert [(isThis(t), isThese(t), hasHere(t), hasThere(t)) for t in ts] == [  #145 (line in Coconut source)
        (True, False, True, False),  #146 (line in Coconut source)
        (False, False, False, True),  #147 (line in Coconut source)
        (False, True, True, True)]  #148 (line in Coconut source)
    assert [swapThese(t) for t in ts] == [That(1), This("a"), These("b", 2)]  #150 (line in Coconut source)
    assert [mapThis((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), t) for t in ts] == [This(2), That("a"), These(2, "b")]  #151 (line in Coconut source)
    assert [mapThat((((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))), t) for t in ts] == [This(1), That("A"), These(2, "b")]  #152 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x * 2, y * 2)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #153 (line in Coconut source)
    else:  #153 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #153 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #153 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #153 (line in Coconut source)
                x = _coconut_sentinel  #153 (line in Coconut source)
                y = _coconut_sentinel  #153 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #153 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #153 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #153 (line in Coconut source)
            if _coconut_match_kwargs:  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
            x = _coconut_match_set_name_x  #153 (line in Coconut source)
            y = _coconut_match_set_name_y  #153 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #153 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)
            return (x * 2, y * 2)  #153 (line in Coconut source)

    assert mapThese((((lambda _coconut_lambda_arg_0: ([((x * 2, y * 2)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), These(2, "b")) == These(4, "bb")  #153 (line in Coconut source)
    assert mapHere(str, These(1, 2)) == These("1", 2)  #154 (line in Coconut source)
    nested = [  #155 (line in Coconut source)
        This(This(1)),  #156 (line in Coconut source)
        This(That(2)),  #157 (line in Coconut source)
        This(These(1, 2)),  #158 (line in Coconut source)
        That(3),  #159 (line in Coconut source)
        These(This(1), 3),  #160 (line in Coconut source)
        These(That(2), 3),  #161 (line in Coconut source)
        These(These(1, 2), 3)]  #162 (line in Coconut source)
    assert [unassocThese(assocThese(t)) for t in nested] == nested  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_these_combinators)  #135 (line in Coconut source)


def test_align_lists() -> None:  #167 (line in Coconut source)
    assert align([1, 2, 3], "ab") == [These(1, "a"), These(2, "b"), This(3)]  #168 (line in Coconut source)
    assert align((1,), (2, 3)) == (These(1, 2), That(3))  #169 (line in Coconut source)
    assert align("ab", "c") == [These("a", "c"), This("b")]  #170 (line in Coconut source)
    assert salign([[1,], [2,]], [[3,],]) == [[1, 3], [2,]]  #171 (line in Coconut source)
    assert padZip([1, 2], [3,]) == [(Just(1), Just(3)), (Just(2), nothing)]  #172 (line in Coconut source)
    assert padZipWith(lambda x, y: (x, y), [], [1,]) == [(nothing, Just(1)),]  #173 (line in Coconut source)
    assert list(lpadZip([1,], [3, 4])) == [(Just(1), 3), (nothing, 4)]  #174 (line in Coconut source)
    assert list(rpadZip([1, 2], [3,])) == [(1, Just(3)), (2, nothing)]  #175 (line in Coconut source)
    # iterators are aligned lazily, even infinite ones
    assert (list)(_coconut_iter_getitem(align(itertools.count(), [10, 11]), _coconut.slice(None, 3))) == [  #177 (line in Coconut source)
        These(0, 10), These(1, 11), This(2)]  #178 (line in Coconut source)
    # laws on small lists: aligning with itself is pairing, and the here and
    #  there values come back out
    lists = [  #182 (line in Coconut source)
        (list(range(n)), list(range(10, 10 + m)))  #183 (line in Coconut source)
        for n, m in itertools.product(range(4), repeat=2)]  #184 (line in Coconut source)
    assert all((align(xs, xs) == [These(x, x) for x in xs] for xs, _ in lists))  #186 (line in Coconut source)
    assert all((partitionHereThere(align(xs, ys)) == (xs, ys) for xs, ys in lists))  #187 (line in Coconut source)
    assert all(  #188 (line in Coconut source)
        (align(ys, xs) == [swapThese(t) for t in align(xs, ys)] for xs, ys in lists))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_align_lists)  #167 (line in Coconut source)


def test_align_other_instances() -> None:  #193 (line in Coconut source)
    assert align(Just(1), nothing) == Just(This(1))  #194 (line in Coconut source)
    assert align(nothing, nothing) == nothing  #195 (line in Coconut source)
    assert align(Just(1), Just(2)) == Just(These(1, 2))  #196 (line in Coconut source)
    assert align({1: "a", 2: "b"}, {2: "c", 3: "d"}) == {  #197 (line in Coconut source)
        1: This("a"), 2: These("b", "c"), 3: That("d")}  #198 (line in Coconut source)
    assert salign({1: [1,]}, {1: [2,], 2: [3,]}) == {1: [1, 2], 2: [3,]}  #200 (line in Coconut source)
    assert align(NonEmpty(1, [2,]), NonEmpty(3, [])) == NonEmpty(These(1, 3), [This(2),])  #201 (line in Coconut source)
    assert align(Seq(1), Seq(2, 3)) == Seq(These(1, 2), That(3))  #202 (line in Coconut source)
    assert align(Identity(1), Identity(2)) == Identity(These(1, 2))  #203 (line in Coconut source)
    aligned: Node[These_[int, int]] = Node(  #204 (line in Coconut source)
        These(1, 5),  #205 (line in Coconut source)
        [Node(These(2, 6), [Node(That(7), []),]), Node(This(3), [Node(This(4), []),])])  #206 (line in Coconut source)
    assert (  #208 (line in Coconut source)
        align(  #209 (line in Coconut source)
            Node(1, [Node(2, []), Node(3, [Node(4, []),])]),  #210 (line in Coconut source)
            Node(5, [Node(6, [Node(7, []),]),]))  #211 (line in Coconut source)
        == aligned)  #213 (line in Coconut source)
    assert align((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(5) == These(6, 10)  #215 (line in Coconut source)
    assert alignWith(_coconut_partial(mergeThese, (_coconut.operator.add)), [1, 2], [10,]) == [11, 2]  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_align_other_instances)  #193 (line in Coconut source)


def test_unalign_and_nil() -> None:  #219 (line in Coconut source)
    assert unalign(align({1: "a"}, {1: "b", 2: "c"})) == ({1: "a"}, {1: "b", 2: "c"})  #220 (line in Coconut source)
    assert unalign(Just(These(1, 2))) == (Just(1), Just(2))  #221 (line in Coconut source)
    assert unalign(Just(That(2))) == (nothing, Just(2))  #222 (line in Coconut source)
    assert unalign(nothing) == (nothing, nothing)  #223 (line in Coconut source)
    assert align(nil, [1, 2]) == [That(1), That(2)]  #224 (line in Coconut source)
    assert align(Just(1), nil) == Just(This(1))  #225 (line in Coconut source)
    assert align({1: 2}, nil) == {1: This(2)}  #226 (line in Coconut source)
    assert align(nil, "ab") == [That("a"), That("b")]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unalign_and_nil)  #219 (line in Coconut source)


def test_crosswalk() -> None:  #230 (line in Coconut source)
    assert crosswalk(lambda n: list(range(n)), [1, 3, 2]) == [[0, 0, 0], [1, 1], [2,]]  #231 (line in Coconut source)
    assert sequenceL([[1, 2], [3,]]) == [[1, 3], [2,]]  #232 (line in Coconut source)
    assert crosswalk(lambda c: [c, c.upper()], "ab") == ["ab", "AB"]  #233 (line in Coconut source)
    assert sequenceL((x for x in [[1,], [2, 3]])) == [[1, 2], [3,]]  #234 (line in Coconut source)
    assert crosswalk(lambda x: Just(x) if x > 0 else nothing, [1, 2]) == Just([1, 2])  #235 (line in Coconut source)
    # with a Maybe, crosswalk keeps every Just (traverse would need all of them)
    assert crosswalk(lambda x: Just(x) if x > 0 else nothing, [1, -1, 2]) == Just([1, 2])  #237 (line in Coconut source)
    assert sequenceL(These(1, [2, 3])) == [These(1, 2), These(1, 3)]  #238 (line in Coconut source)
    assert sequenceL(Just({1: "a"})) == {1: Just("a")}  #239 (line in Coconut source)
    assert (asTypeOf)(crosswalk(lambda x: [x,], []), []) == []  #240 (line in Coconut source)
    assert (asTypeOf)(sequenceL(This(1)), nothing) == nothing  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_crosswalk)  #230 (line in Coconut source)
